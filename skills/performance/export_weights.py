"""One-time conversion from AlloyPilot V21. Only this developer tool needs NumPy."""
import argparse
import csv
import gzip
import json
from pathlib import Path

OUTPUT = Path(__file__).with_name("weights")


def write(name, data):
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    (OUTPUT / name).write_bytes(gzip.compress(raw.encode("utf-8"), mtime=0))


def export(source):
    import numpy as np

    OUTPUT.mkdir(exist_ok=True)
    for mode in ("chem", "full"):
        tables = {}
        for target in ("EL", "UTS", "YS"):
            with np.load(source / "weights" / f"{target}_{mode}.npz", allow_pickle=False) as arrays:
                tables[target] = {name: arrays[name].tolist() for name in arrays.files}
        write(mode + ".json.gz", tables)
    legacy = json.loads((source / "legacy/strength.json").read_text(encoding="utf-8"))
    write("strength.json.gz", legacy)
    # Only the feature ranges, support records and grouped errors used by the inference code.
    support = json.loads((source / "weights/support.json").read_text(encoding="utf-8"))
    with (source / "results/summary.csv").open(encoding="utf-8-sig", newline="") as handle:
        errors = {
            r["subset"]: float(r["mae"])
            for r in csv.DictReader(handle)
            if r["target"] == "EL"
            and (
                r["subset"].startswith("route_")
                and r["method"] == "v21"
                or r["subset"] == "chem_eligible"
                and r["method"] == "chem"
            )
        }
    write("support.json.gz", {"rows": support, "el_mae_pp": errors})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("v21_directory", type=Path)
    export(parser.parse_args().v21_directory)
