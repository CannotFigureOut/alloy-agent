"""The agent's performance skill. No network calls, model training or filesystem inputs."""
import asyncio
import json
import math
import re
import threading
import unicodedata

from .features import ELEMENTS
from .inverse import TARGETS, optimize
from .predict import predict

HELP = "请提供一组确定的成分与工艺，例如“预测 6xxx 挤压 人工时效 Mg=0.8 Si=0.9 " "时效温度=175℃ 时效时长=8h”。无工艺时可写“仅成分 Mg=0.8 Si=0.9”。"
VERIFICATION_STEPS = [
    "核对模型适用范围、成分单位与热处理条件",
    "以同工艺、同标距拉伸试验复核三项预测",
]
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
    summary = (
        f"抗拉强度 {pred['UTS']:.2f} MPa，屈服强度 {pred['YS']:.2f} MPa，"
        f"伸长率 {pred['EL']:.2f}%。模型预测，未经实验验证。"
    )
    output.update(summary=" ".join([summary, *warnings]), next_steps=VERIFICATION_STEPS.copy())
    return dict(status="ok", skill_id="performance", data=output, evidence=evidence, warnings=warnings)


INVERSE_INTENT = re.compile(r"逆向|帕累托|粒子群|MOPSO|推荐.{0,10}(?:成分|配方|工艺)|(?:成分|配方).{0,10}推荐", re.I)
CANDIDATE_INTENT = re.compile(
    r"(?:给出|给我|提供|推荐|生成|设计|寻找|找出|筛选)[^。；;！？\n]{0,32}"
    r"(?:候选|成分|配方|工艺)"
)
FORWARD_INTENT = re.compile(r"预测|评估|校核|验证|仅成分")
TARGET_LABELS = {
    "tensile": r"抗拉(?:强度)?|UTS",
    "yield_strength": r"屈服(?:强度)?|YS",
    "elongation": r"伸长率|延伸率|EL",
}


def inverse_request(payload):
    message = unicodedata.normalize("NFKC", payload.get("message", ""))
    if "input" in payload or payload.get("mode") in ("full", "chem"):
        return None
    explicit = payload.get("mode") == "inverse" or "inverse" in payload
    json_start = message.find("{")
    text = message[:json_start] if json_start >= 0 else message
    intent = INVERSE_INTENT.search(text) or (
        CANDIDATE_INTENT.search(text) and not FORWARD_INTENT.search(text)
    )
    body = {}
    if json_start >= 0 and (explicit or intent or re.search(r'"mode"\s*:\s*"inverse"', message)):
        body = json.loads(message[json_start:], object_pairs_hook=unique_object)
        if not isinstance(body, dict) or set(body) - {"mode", "goals", "inverse"} or body.get("mode", "inverse") != "inverse":
            raise ValueError("逆向设计 JSON 仅接受 mode、goals 和 inverse。")
    elif not (explicit or intent):
        return None

    goals = dict(payload.get("goals") or {})
    supplied = body.get("goals", {})
    options = body.get("inverse", payload.get("inverse", {}))
    if not isinstance(supplied, dict) or not isinstance(options, dict):
        raise ValueError("goals 和 inverse 必须是对象。")
    if re.search(r"压铸|铸造|锻造|增材|焊接|自然时效|铸态|(?<!\d)[1-57-9]xxx\b|Al[- ]Si", text, re.I):
        raise ValueError("逆向设计目前支持 6xxx 挤压或板材人工时效。")
    if re.search(r"\b(?:Mg|Si|Cu|Mn|Fe|Cr|Zn|Ti)\s*[=<>≤≥]|固溶(?:温度|时长|时间)|时效(?:温度|时长|时间)", text, re.I):
        raise ValueError("成分或工艺限制请通过 inverse.bounds 的 JSON 区间明确指定。")
    profile = "6xxx-sheet" if re.search(r"板材|薄板|轧制", text) else "6xxx-extrusion"
    if re.search(r"板材|薄板|轧制", text) and "挤压" in text:
        raise ValueError("请指定一条逆向设计路线：6xxx 挤压或 6xxx 板材。")
    if "挤压" in text or profile == "6xxx-sheet":
        if options.get("profile", profile) != profile:
            raise ValueError("文本和 JSON 指定的路线不一致。")
    goals.update(supplied)
    for key, label in TARGET_LABELS.items():
        matches = re.findall(rf"(?:{label})\s*(?:目标|要求)?\s*(?:>=|≥|>|至少|不低于|大于|超过|为|=|:)?\s*(\d+(?:\.\d+)?)", text, re.I)
        thresholds = set(map(float, matches))
        if len(thresholds) > 1 or thresholds and key in supplied and supplied[key] != next(iter(thresholds)):
            raise ValueError("同一项性能目标存在多个阈值，请指定一个明确的下限。")
        if thresholds:
            goals[key] = thresholds.pop()
    return goals, {"profile": profile, **options}


async def handle(payload):
    stopped = threading.Event()
    try:
        request = inverse_request(payload)
        if request is None:
            return await asyncio.to_thread(evaluate, payload)
        result = await asyncio.to_thread(optimize, *request, stopped)
        data = result["data"]
        candidates = data["candidates"]
        met = sum(candidate["meets_targets"] for candidate in candidates)
        labels = {"UTS": "抗拉强度", "YS": "屈服强度", "EL": "伸长率"}
        targets = "、".join(f"{labels[key]} > {value:g}{data['units'][key]}"
                           for key, value in data["targets"].items())
        data["summary"] = (
            f"逆向设计返回 {len(candidates)} 个帕累托候选，"
            f"其中 {met} 个候选的预测值同时达到设定条件（{targets}）。结果未经实验验证。"
        )
        data["next_steps"] = VERIFICATION_STEPS.copy()
        return result
    except asyncio.CancelledError:
        stopped.set()
        raise
    except json.JSONDecodeError:
        warning = "请在消息末尾提供单个有效 JSON 对象。"
    except (OverflowError, RecursionError):
        warning = "输入数值或嵌套深度超出范围，请核对。"
    except ValueError as exc:
        warning = str(exc)
    return dict(status="needs_input", skill_id="performance", data={}, evidence=[], warnings=[warning])
