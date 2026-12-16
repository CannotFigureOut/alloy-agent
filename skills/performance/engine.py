"""The agent's performance skill. No network calls, model training or filesystem inputs."""
import asyncio
import json
import math
import re
import unicodedata

from .features import ELEMENTS
from .predict import predict

TARGETS = {"tensile": "UTS", "yield_strength": "YS", "elongation": "EL"}
HELP = "请提供一组确定的成分与工艺，例如“预测 6xxx 挤压 人工时效 Mg=0.8 Si=0.9 " "时效温度=175℃ 时效时长=8h”。无工艺时可写“仅成分 Mg=0.8 Si=0.9”。"
LABELS = {
    "固溶温度": "ss",
    "固溶时间": "ssmin",
    "固溶时长": "ssmin",
    "时效温度": "age",
    "时效时长": "hours",
    "时效时间": "hours",
    "预拉伸": "stretch",
}
WORDS = {
    "挤压": {"route": "extrusion", "process": "extrusion"},
    "人工时效": {"state": "artificial_aged"},
    "自然时效": {"state": "natural_aged"},
    "高压压铸": {"route": "cast", "process": "hpdc"},
    "反压铸造": {"route": "cast", "process": "cpc"},
    "铸态": {"state": "as_cast"},
    "6xxx": {"family": "6xxx"},
    "Al-Si": {"family": "Al-Si"},
}
NUMBER = re.compile(r"(\d+(?:\.\d+)?|\.\d+)(wt%|%|°C|min|h)?", re.I)
UNITS = {"ss": {"°c"}, "ssmin": {"min"}, "age": {"°c"}, "hours": {"h"}, "stretch": {"%"}}


def unique_object(items):
    obj = {}
    for key, value in items:
        if key in obj:
            raise ValueError(f"字段重复 {key}")
        obj[key] = value
    return obj


def from_message(message):
    """Use an explicit JSON row or the documented, unambiguous labelled format."""
    if "{" in message:
        body = json.loads(message[message.index("{") :], object_pairs_hook=unique_object)
        if "input" in body:
            if set(body) - {"input", "mode"}:
                raise ValueError("消息中的 JSON 仅接受 input 和 mode。")
            return body
        return {"input": body}
    text = unicodedata.normalize("NFKC", message).strip(" 。")
    text = re.sub(r"^(?:请)?(?:预测|试算|评估)(?:性能)?[: ]*", "", text)
    text = re.sub(r"\s*[:=]\s*", "=", text)
    row, mode = {}, None

    def put(key, value):
        if key in row:
            raise ValueError(f"重复输入 {key}，每次只评估一组配方。")
        row[key] = value

    for token in re.split(r"[\s,;、]+", text):
        if token == "仅成分":
            mode = "chem"
        elif token in WORDS:
            for key, value in WORDS[token].items():
                put(key, value)
        else:
            name, sep, raw = token.partition("=")
            if not sep:
                raise ValueError(HELP)
            key = LABELS.get(name, name.lower())
            if key in ("family", "route", "process", "state", "direction"):
                put(key, raw)
                continue
            match = NUMBER.fullmatch(raw)
            if not match or key not in ELEMENTS and key not in UNITS:
                raise ValueError(f"请使用确定的数值和支持的字段 {name}。{HELP}")
            number, unit = match.groups()
            if unit and unit.lower() not in UNITS.get(key, {"wt%", "%"}):
                raise ValueError(f"{name} 单位不匹配，成分用 wt%，温度用 ℃，固溶用 min，时效用 h。")
            put(key, float(number))
    return {"input": row, "mode": mode} if mode else {"input": row}


def select_input(payload):
    if "input" in payload:
        return payload, "input"
    message = payload.get("message", "")
    if "{" in message or re.search(r"[=＝:：]|仅成分|(?:Mg|Si|Cu|Mn)\s*[<>≤≥]", message, re.I):
        return from_message(message), "message"
    # Only accept an explicitly prepared, single candidate from this round.
    for step in reversed(payload.get("previous", [])):
        if not isinstance(step, dict) or step.get("round") != payload.get("round"):
            continue
        if step.get("skill_id") not in ("composition", "process", "alloy_design"):
            continue
        result = step.get("result")
        if not isinstance(result, dict) or result.get("status") != "ok":
            continue
        data = result.get("data")
        if isinstance(data, dict) and "performance_input" in data:
            return data["performance_input"], step["skill_id"]
    raise ValueError(HELP)


def evaluate(payload):
    request, source = select_input(payload)
    if not isinstance(request, dict) or not isinstance(request.get("input"), dict):
        raise ValueError(HELP)
    mode = request.get("mode", payload.get("mode", "full"))
    if "mode" in payload and mode != payload["mode"]:
        raise ValueError("指定的预测模式不一致。")
    inputs = request["input"]
    if mode == "chem" and any(key.lower() not in ELEMENTS for key in inputs):
        raise ValueError("仅成分模式只能填写元素。保留工艺时请使用 full。")
    output = predict(inputs, mode)
    warnings = output.pop("warnings")
    pred = output["pred"]
    comparison = {}
    evidence = []
    for goal, target in TARGETS.items():
        unit, value = output["units"][target], pred[target]
        if goal in payload.get("goals", {}):
            threshold = payload["goals"][goal]
            if not math.isfinite(threshold) or threshold <= 0:
                raise ValueError("目标必须为有限正数。")
            comparison[target] = dict(
                threshold=threshold, margin=value - threshold, above=value > threshold
            )
            evidence.append(dict(kind="target", source=f"goals.{goal}", value=threshold, unit=unit))
        evidence.append(
            dict(kind="prediction", source=f"AlloyPilot V21 {mode} · {target}", value=value, unit=unit)
        )
    if "EL" in comparison and abs(comparison["EL"]["margin"]) <= output["support"]["el_mae_pp"]:
        warnings.append("伸长率与目标的差距未超过参考平均绝对误差，需复测。")
    output.update(input=inputs, input_source=source, comparison=comparison)
    return dict(status="ok", skill_id="performance", data=output, evidence=evidence, warnings=warnings)


async def handle(payload):
    try:
        return await asyncio.to_thread(evaluate, payload)
    except json.JSONDecodeError:
        warning = "请在消息末尾提供单个有效 JSON 对象。"
    except (OverflowError, RecursionError):
        warning = "输入数值或嵌套深度超出范围，请核对。"
    except ValueError as exc:
        warning = str(exc)
    return dict(status="needs_input", skill_id="performance", data={}, evidence=[], warnings=[warning])
