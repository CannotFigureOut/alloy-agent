"""Fixed, transparent interactions. No identifier, assay result or file metadata."""
names = "cast am wrought lpbf fresh_lpbf hot_platform relaxed_lpbf worked rolled extruded treated soft aged overaged severe anneal cast_raw cast_solution eutectic_transition am_solution hot_hold heat_only solution_only soft_wrought aged_wrought cu_alloy zn_alloy mg_alloy mgsi_alloy si_alloy aged_zn aged_cu aged_mgsi high_solute_laser cast7 am7 treated7 cast_lowalloy cast_fe transverse_press extrusion_T excess_si delta_mg mgzn mgcu buildC cast_si diecast si_unrelaxed solution_soft anneal_long high_si_solved thermal_relief cast_squeeze matrix_6xxx lpbf_direct bulk_aged".split()


def derive(r):
    route = r.get("route")
    p = r.get("process")
    s = r.get("state")
    f = r.get("family")
    ss = r.get("ss")
    ta = r.get("age")
    t = r.get("hours")
    b = r.get("build_C")
    mg = r.get("mg")
    si = r.get("si")
    fe = r.get("fe")
    cu = r.get("cu")
    zn = r.get("zn")
    am = route == "am"
    cast = route == "cast"
    wr = route in ("sheet", "extrusion", "forge", "wrought")
    rolled = route == "sheet"
    ext = route == "extrusion"
    lp = p in ("lpbf", "lpbf_ecap")
    a5 = f == "5xxx"
    a2 = f == "2xxx"
    a7 = f == "7xxx"
    a6 = f == "6xxx"
    asi = f == "Al-Si"
    anneal = s == "annealed" or (s == "post_build_heat_treated" and ta is not None and ta >= 300)
    over = s in ("overaged", "rra")
    aged = (
        over
        or s in ("artificial_aged", "post_extrusion_heat_treated", "treated_unspecified")
        or (s == "post_build_heat_treated" and ta is not None and ta < 300)
    )
    severe = p in ("ecap", "lpbf_ecap")
    worked = severe or s == "coldworked"
    sol = s in ("natural_aged", "solutionized")
    treated = sol or aged
    solution = ss is not None and ss >= 400
    relaxed = (anneal or solution or sol) and not worked
    hot = lp and b is not None and b >= 180
    soft = sol or (anneal and not worked)
    trans = r.get("direction") in ("45", "90", "transverse", "vertical")
    both = mg is not None and si is not None
    ys = [
        cast,
        am,
        wr,
        lp,
        lp and not relaxed,
        hot,
        lp and (relaxed or hot),
        worked,
        rolled,
        ext,
        treated,
        soft,
        aged,
        over,
        severe,
        anneal,
        cast and s == "as_cast",
        cast and solution,
        asi and (am or cast) and relaxed,
        am and solution,
        anneal and t is not None and t >= 1,
        aged and not solution,
        sol,
        soft and wr,
        aged and wr,
        a2,
        a7,
        a5,
        a6,
        asi,
        aged and a7,
        aged and a2,
        aged and a6,
        lp and (a2 or a7),
        cast and a7,
        am and a7,
        a7 and not cast and not sol,
        a6 and cast,
        cast and fe is not None and fe >= 0.4,
        trans and ext,
        ext and aged,
        max(0, si - mg / 1.73) if both else None,
        max(0, mg - 1.73 * si) if both else None,
        mg * zn if mg is not None and zn is not None else None,
        mg * cu if mg is not None and cu is not None else None,
        b,
        asi and cast,
        p in ("hpdc", "vadc"),
        asi and not relaxed,
        sol and not worked,
        anneal and t is not None and t >= 1,
        asi and solution,
        (
            sol
            or (am and solution)
            or (anneal and not worked and ta is not None and ta >= 250 and t is not None and t >= 1)
        ),
        p == "squeeze_cast",
        a6 and not am,
        lp and not relaxed and not hot,
        aged and not cast and not am,
    ]
    assert len(ys) == len(names)
    return [int(v) if isinstance(v, bool) else v for v in ys]
