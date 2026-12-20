"""Multi-objective particle swarm over bounded V21 composition/process inputs."""
from math import inf, isfinite
from random import Random

from .kernel import estimate, load
from .predict import normalize, predict

TARGETS = {"tensile": "UTS", "yield_strength": "YS", "elongation": "EL"}
OBJECTIVES = tuple(TARGETS.values())
UNITS = {"UTS": "MPa", "YS": "MPa", "EL": "%"}
VARIABLES = ("mg", "si", "cu", "mn", "fe", "cr", "zn", "ti", "ss", "age", "hours")
PROFILES = {"6xxx-extrusion": "extrusion", "6xxx-sheet": "sheet"}


def search_space(profile, overrides):
    if profile not in PROFILES:
        raise ValueError("逆向设计目前支持 6xxx 挤压或板材人工时效。")
    route = PROFILES[profile]
    fixed = dict(family="6xxx", route=route, process=route, state="artificial_aged")
    rows = [row for row in load("support")["rows"]
            if all(row[key] == value for key, value in fixed.items())]
    bounds = {}
    for key in VARIABLES:
        values = [row[key] for row in rows if row[key] is not None]
        if len(values) >= max(3, len(rows) * 0.7):
            bounds[key] = (min(values), max(values))
    for key, pair in overrides.items():
        if key not in bounds:
            raise ValueError(f"该路线不支持约束字段 {key}。")
        lower, upper = bounds[key]
        if not isinstance(pair, list) or len(pair) != 2 or any(
            type(value) not in (int, float) or not isfinite(value) for value in pair
        ) or not lower <= pair[0] <= pair[1] <= upper:
            raise ValueError(f"{key} 的搜索区间须落在训练范围 [{lower}, {upper}] 内。")
        bounds[key] = tuple(pair)
    return fixed, bounds


def dominates(left, right):
    return all(a >= b for a, b in zip(left, right)) and left != right


def crowding(points):
    distances = {point: 0.0 for point in points}
    for dimension in range(len(OBJECTIVES)):
        ordered = sorted(points, key=lambda point: point[dimension])
        span = ordered[-1][dimension] - ordered[0][dimension]
        if not span:
            continue
        distances[ordered[0]] = distances[ordered[-1]] = inf
        for left, point, right in zip(ordered, ordered[1:], ordered[2:]):
            distances[point] += (right[dimension] - left[dimension]) / span
    return distances


def optimize(goals, options, stopped):
    if not goals or set(goals) - TARGETS.keys() or any(
        type(value) not in (int, float) or not isfinite(value) or value <= 0
        for value in goals.values()
    ):
        raise ValueError("逆向设计需要至少一个明确的正数性能目标。")
    if not isinstance(options, dict) or set(options) - {"profile", "bounds", "candidate_count", "seed"}:
        raise ValueError("逆向设计参数仅支持 profile、bounds、candidate_count 和 seed。")
    profile = options.get("profile", "6xxx-extrusion")
    overrides = options.get("bounds", {})
    count, seed = options.get("candidate_count", 6), options.get("seed", 42)
    if not isinstance(profile, str) or not isinstance(overrides, dict):
        raise ValueError("profile 须为文本，bounds 须为字段到区间的对象。")
    if type(count) is not int or not 1 <= count <= 12 or type(seed) is not int or not 0 <= seed <= 2**32 - 1:
        raise ValueError("候选数量须为 1–12，随机种子须为 0–4294967295。")
    fixed, bounds = search_space(profile, overrides)
    rng = Random(seed)
    targets = {TARGETS[key]: value for key, value in goals.items()}
    dimensions = len(bounds)
    swarm_size, iterations = 20, 12
    particles = [[rng.random() for _ in bounds] for _ in range(swarm_size)]
    velocities = [[rng.uniform(-0.15, 0.15) for _ in bounds] for _ in particles]
    best = [None] * swarm_size
    archive = {}
    evaluated = {}

    def shortfall(scores):
        return sum(max(0.0, 1 - value / targets[key])
                   for key, value in zip(OBJECTIVES, scores) if key in targets)

    def meets(scores):
        return all(value > targets[key] for key, value in zip(OBJECTIVES, scores) if key in targets)

    for iteration in range(iterations):
        for i, position in enumerate(particles):
            if stopped.is_set():
                return None
            values = tuple(max(low, min(high, round(low + x * (high - low), 6)))
                           for x, (low, high) in zip(position, bounds.values()))
            if values not in evaluated:
                row = normalize({**fixed, **dict(zip(bounds, values))}, "full")
                evaluated[values] = tuple(estimate(row, target, "full") for target in OBJECTIVES)
            scores = evaluated[values]
            uts, ys, el = scores
            if not (all(map(isfinite, scores)) and 0 < ys <= uts and 0 < el < 100):
                continue
            incumbent = best[i]
            if incumbent is None or dominates(scores, incumbent[0]) or (
                not dominates(incumbent[0], scores)
                and (shortfall(scores), rng.random()) < (shortfall(incumbent[0]), 0.5)
            ):
                best[i] = (scores, position[:])
            if scores not in archive and not any(dominates(point, scores) for point in archive):
                for point in [point for point in archive if dominates(scores, point)]:
                    del archive[point]
                archive[scores] = (position[:], values)
        if iteration == iterations - 1:
            break
        if not archive:
            particles = [[rng.random() for _ in bounds] for _ in particles]
            continue
        population = list(archive)
        distances = crowding(population)
        for i, position in enumerate(particles):
            leader = min(rng.choices(population, k=3),
                         key=lambda point: (not meets(point), shortfall(point), -distances[point]))
            guide = archive[leader][0]
            personal = best[i][1] if best[i] else position
            for j in range(dimensions):
                velocity = (0.55 * velocities[i][j] +
                            1.45 * rng.random() * (personal[j] - position[j]) +
                            1.45 * rng.random() * (guide[j] - position[j]))
                velocities[i][j] = max(-0.25, min(0.25, velocity))
                position[j] = max(0.0, min(1.0, position[j] + velocities[i][j]))
    candidates = []
    if archive:
        distances = crowding(list(archive))
        selected = sorted(archive, key=lambda point: (not meets(point), shortfall(point), -distances[point]))[:count]
        for scores in selected:
            if stopped.is_set():
                return None
            inputs = {**fixed, **dict(zip(bounds, archive[scores][1]))}
            output = predict(inputs, "full")
            comparison = {key: dict(threshold=threshold, margin=output["pred"][key] - threshold,
                                    above=output["pred"][key] > threshold)
                          for key, threshold in targets.items()}
            if "EL" in comparison and abs(comparison["EL"]["margin"]) <= output["support"]["el_mae_pp"]:
                output["warnings"].append("伸长率与目标的差距未超过参考平均绝对误差，需复测。")
            candidates.append(dict(input=inputs, pred=output["pred"], comparison=comparison,
                                   meets_targets=meets(scores), support=output["support"],
                                   warnings=output["warnings"]))
    warnings = [
        "帕累托候选基于 V21 模型和有限次搜索。各字段的边界来自同路线训练记录，组合的可制造性和实测性能仍需验证。",
        "未列出的元素或工艺参数为未知；需补齐配方与工艺规程后再安排试制。",
    ]
    if not any(candidate["meets_targets"] for candidate in candidates):
        warnings.append("本次搜索未发现预测值严格超过全部目标的方案。")
    evidence = [dict(kind="target", source=f"goals.{goal}", value=value, unit=UNITS[TARGETS[goal]])
                for goal, value in goals.items()]
    return dict(status="ok", skill_id="performance", warnings=warnings, evidence=evidence,
                data=dict(mode="inverse", algorithm="MOPSO", profile=profile, seed=seed,
                          swarm_size=swarm_size, iterations=iterations, evaluated_count=len(evaluated),
                          pareto_size=len(archive), targets=targets, bounds=bounds, units=UNITS,
                          candidates=candidates, experiment_verified=False))
