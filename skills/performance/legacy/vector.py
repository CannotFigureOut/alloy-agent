"""Pure Python inference. No network access and no pickle deserialization."""
import math
import struct
from .derived import derive


def f32(n):
    return struct.unpack("f", struct.pack("f", n))[0]


def raw_vector(pack, r):
    xs = []
    for f in pack["fields"]:
        v = r.get(f)
        if v is not None and f in pack["log"]:
            v = math.log1p(v)
        xs.append(v)
    mg, si, cu, mn, zn = xs[:5]

    def plus(x, y):
        return None if x is None or y is None else x + y

    aged = r["state"] in ("artificial_aged", "overaged", "rra", "post_extrusion_heat_treated") or (
        r["state"] == "post_build_heat_treated" and r.get("age") is not None and r["age"] < 300
    )
    hard = r["state"] in ("as_built", "coldworked", "post_extrusion_heat_treated") or r["process"] in (
        "ecap",
        "lpbf_ecap",
    )
    cast = r["route"] == "cast" and r["state"] != "artificial_aged"

    def act(v):
        return v if aged else 0.0

    a = r.get("age")
    t = r.get("hours")
    xs += [
        plus(mg, si),
        None if None in (mg, si) else mg - 1.73 * si,
        plus(zn, mg),
        plus(cu, mg),
        int(aged),
        int(hard),
        int(cast),
        act(mg),
        act(zn),
        act(cu),
        act(si),
        si if hard else 0.0,
        act(int(r["family"] == "7xxx")),
        mg if cast else 0.0,
        act(None if None in (mg, si) else min(mg, 1.73 * si)),
        act(None if None in (a, t) else math.log1p(t) * a / 200),
        act(r.get("ss")),
    ]
    xs.extend(derive(r))
    if pack.get("enhanced"):
        xs.extend(extra(r))
    return xs


def vector(pack, c, r):
    xs = raw_vector(pack, r)
    mask = [int(v is None) for v in xs]
    ret = [m if x is None else x for x, m in zip(xs, c["median"], strict=True)] + mask
    for k, vs in c["categories"].items():
        ret.extend(int(r.get(k) == v) for v in vs)
    return ret


# Low-order material and process interactions. These are candidate predictors, not mechanistic laws.
MORE = "peak soft_start anneal_cold hot_cycle hot_peak finish_age age_log gated_hr short_bake thermo_second precip_mgsi precip_zn mgsi_peak zn_peak cu_peak mg_worked am_energy Si_gc al_work cooling_fast die_heat press_cold locked_si nominal_si highsolute state_mgsi".split()


def extra(r):
    f = r["family"]
    p = r["process"]
    s = r["state"]
    q = r["route"]
    v = r.get
    m = v("mg")
    i = v("si")
    c = v("cu")
    z = v("zn")
    a = v("age2") if v("age2") != None else v("age")
    h = v("hours2") if v("hours2") != None else v("hours")
    peak = s in (
        "artificial_aged",
        "peak_aged",
        "overaged",
        "underaged",
        "rra",
        "post_extrusion_heat_treated",
        "treated_unspecified",
    ) or (s == "post_build_heat_treated" and a != None and a < 300)
    soft = s in ("natural_aged", "solutionized", "annealed")
    severe = p in ("ecap", "hpt", "fsp", "arb", "lpbf_ecap") or s == "coldworked"
    t = v("peak_C")
    hc = t != None and t > 260
    ms = None if i == None or m == None else min(m, i * 1.73)
    mz = None if m == None or z == None else min(z, 5.38 * m)
    gated = lambda x: x if peak else 0
    e = [v(k) for k in ["power", "scan_speed", "layer_um", "hatch_um"]]
    ed = e[0] * 1e6 / (e[1] * e[2] * e[3]) if all(b and b > 0 for b in e) and p == "lpbf" else None
    vals = [
        peak,
        soft,
        severe,
        hc,
        max(0.0, (t - 250) / 250) if t != None else 0.0,
        a,
        math.log1p(h) if h != None else None,
        gated(None if h == None or a == None else math.log1p(h) * (a / 180)),
        peak and h != None and h < 1,
        v("age2") != None,
        ms,
        mz,
        gated(ms),
        gated(mz),
        gated(c),
        m if severe else 0.0,
        ed,
        i if q == "cast" else 0.0,
        q in ("sheet", "extrusion") and (peak or severe),
        p in ("lpbf", "hpdc", "vadc", "cpc"),
        v("die_C") if p in ("hpdc", "formed_sheet") else 0.0,
        q == "extrusion" and not peak,
        None if m == None or i == None else min(i, m / 1.73),
        i if f == "6xxx" else 0.0,
        f in ("7xxx", "2xxx") and (peak or severe),
        f == "6xxx" and (peak or severe),
    ]
    assert len(vals) == len(MORE)
    return [int(o) if isinstance(o, bool) else o for o in vals]


def part(m, x, xf):
    if m["kind"] == "linear":
        return m["bias"] + sum(z * v for z, v in zip(x, m["coef"], strict=True))
    if m["kind"] in ("reg", "mlp"):
        t = [
            max(-5.0, min(5.0, (x[j] - b) / s))
            for j, b, s in zip(m["index"], m["mu"], m["sd"], strict=True)
        ]
        if m["kind"] == "reg":
            return m["bias"] + sum(z * v for z, v in zip(t, m["coef"], strict=True))
        return m["bias"] + sum(
            a * math.tanh(b + sum(w * v for w, v in zip(kn, t, strict=True)))
            for a, b, kn in zip(m["out"], m["b"], m["W"], strict=True)
        )
    boost = m["kind"] == "boost"
    v = f32(m.get("bias", 0))
    for n in m["trees"]:
        while isinstance(n, list):
            left = xf[n[0]] < f32(n[1]) if boost else xf[n[0]] <= n[1]
            n = n[2] if left else n[3]
        v = f32(v + f32(n)) if boost else v + n
    return v if boost else v / len(m["trees"])
