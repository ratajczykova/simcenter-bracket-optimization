"""Recompute allowable stress and Margin of Safety for every design round.

Usage:
    python margin_of_safety.py            # print table
    python margin_of_safety.py --plot     # also save iterations.png (needs matplotlib)
"""
import argparse
import csv
from pathlib import Path

YIELD_MPA = 276.0          # Aluminium 6061, Simcenter 3D material library
FACTOR_OF_SAFETY = 1.25
ALLOWABLE_MPA = YIELD_MPA / FACTOR_OF_SAFETY   # 220.8 MPa

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "iterations.csv"


def margin_of_safety(max_stress_mpa: float) -> float:
    """MoS = allowable / actual - 1. Must be >= 0 to pass."""
    return ALLOWABLE_MPA / max_stress_mpa - 1


def load_rounds():
    with DATA.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["mass_g"] = float(r["mass_g"])
        r["max_von_mises_mpa"] = float(r["max_von_mises_mpa"])
        r["mos"] = margin_of_safety(r["max_von_mises_mpa"])
    return rows


def print_table(rows):
    print(f"Allowable stress = {YIELD_MPA} / {FACTOR_OF_SAFETY} = {ALLOWABLE_MPA:.1f} MPa\n")
    print(f"{'Round':<10}{'Mass (g)':>10}{'Stress (MPa)':>14}{'MoS':>8}  Result")
    for r in rows:
        status = "PASS" if r["mos"] >= 0 else "FAIL"
        print(f"{r['round']:<10}{r['mass_g']:>10.1f}{r['max_von_mises_mpa']:>14.2f}{r['mos']:>+8.2f}  {status}")


def plot(rows):
    import matplotlib.pyplot as plt

    names = [r["round"] for r in rows]
    stress = [r["max_von_mises_mpa"] for r in rows]
    mass = [r["mass_g"] for r in rows]
    colors = ["#2e7d32" if r["mos"] >= 0 else "#c62828" for r in rows]

    fig, ax1 = plt.subplots(figsize=(8, 4.5))
    ax1.bar(names, stress, color=colors)
    ax1.axhline(ALLOWABLE_MPA, ls="--", color="black", lw=1)
    ax1.text(len(names) - 0.5, ALLOWABLE_MPA + 8, f"Allowable {ALLOWABLE_MPA:.1f} MPa", ha="right")
    ax1.set_ylabel("Max von Mises stress (MPa)")
    ax2 = ax1.twinx()
    ax2.plot(names, mass, "o-", color="#1565c0")
    ax2.set_ylabel("Mass (g)", color="#1565c0")
    ax1.set_title("Bracket design iterations: stress vs. mass (LC_A +10G)")
    fig.tight_layout()
    out = ROOT / "iterations.png"
    fig.savefig(out, dpi=150)
    print(f"\nSaved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plot", action="store_true", help="save a stress/mass chart")
    args = p.parse_args()
    data = load_rounds()
    print_table(data)
    if args.plot:
        plot(data)
