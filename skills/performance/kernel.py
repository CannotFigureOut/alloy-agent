"""V21 forward inference for a single row, using only Python 3.12+."""
import gzip
import json
import math
from functools import lru_cache
from pathlib import Path

from .features import ELEMENTS, basis
from .legacy.vector import f32, part, vector

BLEND = {"EL": 1.0, "UTS": 0.30, "YS": 0.50}
SCALE = [2, 8, 4, 0.8, 5, 0.6, 0.3, 0.4, 0.3, 0.2, 1, 0.4, 1.5, 0.05] + [0.1] * 14


@lru_cache(maxsize=4)
def load(name):
    path = Path(__file__).with_name("weights") / (name + ".json.gz")
    with gzip.open(path, "rt", encoding="utf8") as stream:
        return json.load(stream)


def baseline(row, target):
    pack = load("strength")
    head = pack["targets"][target]
    inputs = vector(pack, head, row)
    rounded = list(map(f32, inputs))
    fit = head["fusion"]
    return fit["intercept"] + sum(
        fit["coeff"][model["member"]] * part(model, inputs, rounded) for model in head["models"]
    )


def similarity(left, right):
    product = math.sumprod(left, right)
    squared = math.sumprod(left, left) + math.sumprod(right, right) - 2 * product
    return product, max(0.0, squared)


def chemistry(row, table):
    amounts = [row.get(key) for key in ELEMENTS]
    x = [math.asinh((v or 0) / scale) for v, scale in zip(amounts, SCALE, strict=True)]
    x.extend(0.25 * (v is not None) for v in amounts)
    total = 0.0
    for ref, alpha in zip(table["composition"], table["alpha"], strict=True):
        dot, dist = similarity(x, ref)
        total += alpha * (25 + dot + 5 * math.exp(-dist / 2))
    return max(0.0, total)


def full(row, target, table):
    # Same kernel as V21 model.covariance, evaluated without building a batch matrix.
    x = basis(row)
    section = "plasticity" if target == "EL" else "strength"
    total = 0.0
    for i, alpha in enumerate(table["alpha"]):
        shared, ds = similarity(x["shared"], table["shared"][i])
        chem, dc = similarity(x["chem"], table["chem"][i])
        detail, dd = similarity(x["detail"], table["detail"][i])
        specific = math.sumprod(x[section], table[section][i])
        family, state, process, direction = (
            row[key] == table[key][i] for key in ("family", "state", "process", "direction")
        )
        common = family + state + process + 0.3 * direction
        kernel = (
            25
            + shared
            + chem
            + specific
            + 0.25 * detail
            + 0.5 * common
            + 4 * math.exp(-(ds + dc + 0.3 * dd) / 5)
            + family * state
        )
        total += alpha * kernel
    return max(0.0, total)


def estimate(row, target, mode):
    table = load(mode)[target]
    if mode == "chem":
        return chemistry(row, table)
    value = full(row, target, table)
    fraction = BLEND[target]
    if fraction == 1:
        return value
    return fraction * value + (1 - fraction) * baseline(row, target)
