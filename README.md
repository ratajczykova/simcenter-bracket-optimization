# Satellite Payload Bracket: Structural Optimization in Simcenter 3D

**SIDC 2026 · Simulation Tech Trek · Team DLInfinity**

Lightest possible aluminium mounting bracket that carries a 25 kg satellite payload through launch loads (+10G / −5G) with a factor of safety of at least 1.25, designed and verified with linear static FEA in Siemens Simcenter 3D.

![Final optimized design, von Mises stress](round3_final_vonmises.png)

## Results at a glance

| | Baseline | Final design |
|---|---|---|
| Max von Mises stress (LC_A, +10G) | 485.6 MPa ❌ | **212.8 MPa** ✅ |
| Allowable stress (276 MPa ÷ 1.25) | 220.8 MPa | 220.8 MPa |
| Margin of Safety | −0.55 | **+0.04** |
| Mass | 106.4 g | **128.0 g** |
| Max displacement | | **0.156 mm** |

The final bracket uses 96% of its allowable stress: any lighter and it fails.

## The problem

| Requirement | Value |
|---|---|
| Payload mass | 25 kg |
| Design space | 200 × 200 × 200 mm |
| Geometry | L-bracket, two mounting faces at 90°, 4 bolt holes per face |
| Material | Aluminium 6061 (Simcenter 3D library), yield 276 MPa |
| Factor of Safety | ≥ 1.25 → allowable 220.8 MPa |
| Load cases | LC_A +10G thrust (2452.5 N), LC_B −5G rebound (1226.25 N) |
| Goal | Minimum mass with MoS ≥ 0 |

`MoS = (allowable stress ÷ max stress) − 1`

## Simulation setup

- **Solver:** Simcenter 3D, SOL 101 Linear Statics
- **Mesh:** CTETRA(10) quadratic tetrahedra, 4 mm uniform
- **Constraints:** all 6 DOF fixed on the 8 semi-cylindrical bore faces of the 4 satellite-wall bolt holes
- **Loads:** payload applied as a *Force* on the payload face (not an inertial load, since the payload is external to the bracket)

## Design iterations

| Round | Change | Mass | Max stress | MoS | Result |
|---|---|---|---|---|---|
| Baseline | Original geometry | 106.4 g | 485.6 MPa | −0.55 | ❌ Fail |
| 1 | 10 mm central pocket | 103.8 g | 667.6 MPa | −0.67 | ❌ Rejected |
| 2 | Base +5 mm (Offset Region) + 5 mm Edge Blends | 142.9 g | 141.2 MPa | +0.56 | ✅ Pass, heavy |
| 3 | Base offset reduced to +3 mm | 128.0 g | 212.8 MPa | +0.04 | ✅ **Optimal** |

![Stress and mass per iteration](iterations.png)

| Baseline (+10G) | Round 1: pocket | Round 2: reinforced |
|---|---|---|
| ![](baseline_lcA_10G_vonmises.png) | ![](round1_pocket_vonmises.png) | ![](round2_reinforced_vonmises.png) |

### Key engineering insight

The bracket fails in **bending** at the L-corner. Cutting a pocket removes material from the plate and lowers its second moment of area while the bending moment stays the same, so stress went *up* by 37%. The winning strategy was **reinforce first, then trim**: thicken the load path, blend the sharp corners so stress can flow, then remove material back down until the margin approaches zero from the safe side.

## Repository structure

```
├── README.md
├── *.png                         Stress and displacement plots, iteration chart
├── Technical_Report.pdf          Full technical report
├── DLInfinity_Tech_Trek_Slides.pdf
├── iterations.csv                Mass and stress for every round
├── margin_of_safety.py           Recomputes allowable stress and MoS, plots the chart
└── requirements.txt
```

## Reproduce the numbers

```bash
pip install -r requirements.txt
python margin_of_safety.py --plot
```

## What we would do next

- Topology optimization with Simcenter's built-in module
- Local mesh refinement at the L-corner to confirm peak stress convergence
- Optimize the satellite-wall plate, which was left untouched
- Combined axial + lateral loading as a worst case

## Team

**DLInfinity** · SIDC 2026 (Siemens) Simulation Tech Trek

- Your Name, [GitHub](https://github.com/your-username) · [LinkedIn](https://linkedin.com/in/your-profile)
- Teammate Name

---
*Simulations were run in Simcenter 3D Student Edition for educational purposes.*
