import math


ELEMENTS = 'mg si cu mn zn fe cr ti zr sc ni ag li sr er la v be b bi cd co eu ga pb sn ce mo'.split()
THERMAL = 'ss age hours age2 hours2 age3 hours3 stretch build_C power scan_speed layer_um hatch_um'.split()
CATEGORIES = 'family route process state direction'.split()
FIELDS = ELEMENTS + THERMAL + CATEGORIES


def clip(value, low=0., high=1.):
    return min(high, max(low, value))


def aging(row):
    state = row['state']
    if state in ('solutionized', 'natural_aged', 'annealed', 'as_cast', 'as_built', 'extruded', 'as_extruded'):
        return 0.
    if state in ('overaged', 'rra', 'peak_aged'):
        return 1.
    if state == 'underaged':
        return .35
    if state == 'post_build_heat_treated' and (row.get('age') or 0) >= 290:
        return 0.
    reference = 120 if row['family'] == '7xxx' else 175
    dose = 0.
    for suffix in ('', '2', '3'):
        temperature, hours = row.get('age' + suffix), row.get('hours' + suffix)
        if temperature is not None and hours is not None:
            factor = 12000 * (1 / (reference + 273.15) - 1 / (temperature + 273.15))
            dose += hours / (18 if reference == 120 else 6) * math.exp(clip(factor, -20, 20))
    if dose > 0:
        return 1 - math.exp(-2.8 * dose ** .58)
    if state in ('artificial_aged', 'cyclic_aged', 'treated_unspecified', 'post_extrusion_heat_treated', 'post_build_heat_treated'):
        return .9
    return .5 if state == 'unknown' else 0.


def basis(row):
    family, route, process, state, direction = (row.get(key, 'unknown') for key in CATEGORIES)
    cast, additive = route == 'cast', route == 'am'
    bulk = not (cast or additive)
    laser = process.startswith('lpbf')
    wire = process == 'waam'
    sheet, extrusion = route == 'sheet', route == 'extrusion'
    silicon, copper, magnesium, series6, zinc = [family == label for label in ('Al-Si', '2xxx', '5xxx', '6xxx', '7xxx')]
    strong = copper or zinc
    formed = process == 'formed_sheet'
    severe = process in ('hpt', 'lpbf_ecap', 'ecap', 'arb') or state == 'severely_deformed'
    work = severe or formed or process == 'coldwork' or (state in ('coldworked', 'rolled') and process != 'fsp')
    solution = (row.get('ss') or 0) >= 380 or state in ('solutionized', 'natural_aged')
    anneal = state == 'annealed' or (state == 'post_build_heat_treated' and (row.get('age') or 0) >= 290)
    short_hold = row.get('hours') is not None and row['hours'] < .5
    relief = solution or (anneal and not short_hold)
    age = aging(row)
    soft = (1 - age) * (not work)
    unaged = state in ('solutionized', 'natural_aged')
    wrought_aged = bulk and not (anneal or state in ('rolled', 'coldworked'))
    strain = process in ('ecap', 'lpbf_ecap', 'hpt', 'coldwork', 'formed_sheet')
    hot = laser and (row.get('build_C') or 0) >= 160
    vertical = additive * (1 if direction == 'vertical' else -1 if direction == 'horizontal' else 0)
    cross = extrusion * (direction in ('transverse', '45', '90'))
    die = process in ('hpdc', 'vadc')
    tension = clip((row.get('stretch') or 0) / 3)

    def amount(field, scale, fallback=0.):
        value = row.get(field)
        return fallback if value is None else clip(value / scale, 0, 2)

    mg = amount('mg', 2, .4 * series6 + .15 * silicon + zinc + 1.6 * magnesium + .6 * copper)
    si = amount('si', 10, silicon + .08 * series6)
    cu = amount('cu', 4, copper + .35 * zinc)
    zn = amount('zn', 6, zinc)
    mn = amount('mn', .8, .25)
    fe = amount('fe', .6, .3)
    dispersoids = clip(amount('sc', .2) + amount('zr', .3) + amount('ti', .6))
    mgsi = min(mg * 2, 17.3 * si, 1.5)
    excess = clip(si * 10 - mg * 2 / 1.73, 0, 1.5)
    rich = clip((mg + si + cu + zn - 1.2) / 1.4)
    brittle = clip(fe + cu - .4, 0, 1.5)
    precipitation = clip(mgsi + 1.2 * cu + 1.5 * min(zn, mg), 0, 2)
    chem = [mg, si, cu, zn, mn * .55, fe * .65, dispersoids * .6, mgsi, excess * .55, rich,
            amount('li', 1.5), amount('cr', .3) * .3, amount('sr', .04) * .25]
    shared = [1, cast, additive, bulk, die, laser, wire, extrusion, sheet, silicon, copper, magnesium,
              series6, zinc, strong, work, formed, severe, age, solution, anneal, hot, vertical, cross,
              tension, state == 'overaged', state == 'natural_aged', state == 'unknown']
    plasticity = [bulk * soft, bulk * (1 - soft), bulk * soft * sheet, bulk * soft * series6,
                  bulk * soft * strong, bulk * work, bulk * age, bulk * extrusion * age,
                  (cast or additive) * (not relief), (cast or additive) * solution * soft,
                  (cast or additive) * solution, laser * (not relief), cast * brittle, cast * solution,
                  cast * (not die), cast * (process == 'casting'), (cast or additive) * strong,
                  additive * rich, additive * magnesium, laser * silicon, wire * strong,
                  (not work) * anneal, soft, soft * (not strong), age * precipitation]
    hardened = clip(age + .6 * strain)
    active = wrought_aged * (.48 + .52 * hardened) + .2 * (bulk and not wrought_aged)
    strength = [active * strong, active * zinc, active * copper, bulk * age, active * age * zinc,
                active * precipitation * age, bulk * unaged, anneal * bulk, strain, strain * mg,
                active * cu * 2, active * mgsi, active * zn, active * mg, bulk * state.startswith('rolled'),
                additive * dispersoids, additive * strong, laser * (not relief) * (not hot),
                laser * (not solution), laser * relief, laser * solution * silicon, laser * rich,
                cast * solution, cast * age, cast * strong, cast * (not die), mg * work, tension * soft,
                zinc * unaged, state == 'solutionized', bulk * age * precipitation * solution,
                age * solution, additive * cu, additive * mg, laser * si, wire * vertical, cast * mgsi * age,
                (not cast) * (not anneal) * strong, (not cast) * (age + .5 * strain) * strong]
    detail = [float(row.get(key) is not None) * .3 for key in ('mg', 'cu', 'si', 'fe', 'zn', 'ss', 'age')]
    detail += [clip(((row.get('ss') or 510) - 510) / 90, -1, 1),
               clip(((row.get('age') or 170) - 170) / 80, -1, 1),
               clip(math.log((row.get('hours') or 6) / 6) / 3, -1, 1), float(row.get('age2') is not None)]
    power, speed, hatch, layer = [row.get(key) for key in ('power', 'scan_speed', 'hatch_um', 'layer_um')]
    density = power * 1000 / speed / hatch if laser and power and speed and hatch else None
    detail += [clip(math.log(density / 3), -1.5, 1.5) if density else 0.,
               clip(math.log(density * 1000 / layer / 65), -1.5, 1.5) if density and layer else 0.]
    return dict(chem=chem, shared=shared, plasticity=plasticity, strength=strength, detail=detail)
