<div align="center">

# ⚡ GaAs Reach-Through Avalanche Photodiode for 850 nm
### A reproducible Silvaco ATLAS TCAD study: from layer design to avalanche gain and spectral response

[![Silvaco ATLAS](https://img.shields.io/badge/Silvaco%20ATLAS-5.28.1.R-1f4e79?style=for-the-badge)](https://silvaco.com/tcad/)
[![Python](https://img.shields.io/badge/Python-plots%20%26%20analysis-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](scripts/)
[![Status](https://img.shields.io/badge/status-v4%20validated-00b894?style=for-the-badge)](#9-version-history)
[![Wavelength](https://img.shields.io/badge/λ-800–870%20nm-f47230?style=for-the-badge)](#52-spectral-responsivity)

**Marwan Abdelwahab** · B.Eng. Electrical & Electronic Engineering, University of Hertfordshire (hosted by GAF)
Supervised by **Dr. Mohammed Awwad** & **Dr. Khaled Kirah**

<img src="figures/device_structure.png" width="90%" alt="GaAs APD cross-section and doping profile"/>

</div>

| ⚡ Breakdown | 📈 Gain @ 36 V | 🔆 Peak responsivity | 🎯 Cutoff | 🌑 Dark current @ 20 V |
|:---:|:---:|:---:|:---:|:---:|
| **37.1 V** | **17.7** | **0.63 A/W** | **≈ 875 nm** | **2 × 10⁻¹⁵ A/µm** |

> **TL;DR:** A 2.3 µm GaAs p⁺/π/p/n⁺ APD absorbs 800–870 nm light in a lightly doped π layer and multiplies the carriers in a thin high-field region set by a 2.8 × 10¹² cm⁻² charge layer. It breaks down at 37.1 V, reaches gain ≈ 18 one volt below breakdown, collects ~100 % of absorbed photons in the 750–870 nm band, and is limited mainly by the 33 % reflection of the bare GaAs surface.

This repository covers the device design, the physical models, the simulation deck, the extracted figures of merit, and how each one was obtained. It is written so that a student meeting APDs for the first time can follow it, and a researcher can check or reproduce every number.

It is one of three detectors in my photodetector TCAD portfolio:

| Device | Material | Wavelength | Application |
|---|---|---|---|
| Reach-through APD / SPAD | Si | 905 nm | LiDAR |
| **Reach-through APD (this repo)** | **GaAs** | **850 nm** | **Short-reach optical links, sensing** |
| SAGCM SPAD | InGaAs/InP | 1550 nm | Quantum key distribution |

---

## Contents

1. [Key results](#1-key-results)
2. [Background: how a reach-through APD works](#2-background-how-a-reach-through-apd-works)
3. [Device structure](#3-device-structure)
4. [Simulation setup](#4-simulation-setup)
5. [Results and discussion](#5-results-and-discussion)
6. [How the figures of merit are extracted](#6-how-the-figures-of-merit-are-extracted)
7. [Reproducing the results](#7-reproducing-the-results)
8. [Limitations and assumptions](#8-limitations-and-assumptions)
9. [Version history](#9-version-history)
10. [Next steps](#10-next-steps)
11. [References](#11-references)
12. [Glossary for students](#12-glossary-for-students)

---

## 1. Key results

| Figure of merit | Value | Conditions |
|---|---|---|
| Breakdown voltage V_br | **37.1 V** | 1 µA criterion, seeded with weak 850 nm light |
| Reach-through voltage | ~5–7 V | Absorber becomes fully depleted |
| Multiplication gain M | 1.40 / 3.03 / 9.5 / 17.7 | at −20 / −30 / −35 / −36 V, unity reference at −10 V |
| Peak responsivity | **0.63 A/W** | 820–870 nm, −20 V, no anti-reflection (AR) coating |
| Peak external QE | 0.95 | 800–820 nm, −20 V, includes M ≈ 1.4–1.5 |
| Absorbed fraction at 850 nm | 0.62 | about 33 % lost to front-surface reflection |
| Long-wavelength cutoff | **≈ 875 nm** | 50 % point; GaAs bandgap E_g = 1.42 eV ↔ 873 nm |
| Dark current | 2.0 × 10⁻¹⁵ A/µm | −20 V, 2-D (per µm of device width) |

---

## 2. Background: how a reach-through APD works

A photodiode turns photons into electron–hole pairs and collects them as current. An **avalanche** photodiode adds internal gain. Under a strong reverse bias, carriers in a high-field region gain enough energy to create new electron–hole pairs by **impact ionization**, so one absorbed photon gives *M* collected carriers.

The difficulty is that the two jobs need different conditions:

- **Absorption** needs a thick region, so that most photons are absorbed. Its field should be moderate: high enough to sweep carriers out quickly, but low enough to avoid noise and tunneling.
- **Multiplication** needs a thin region with a very high field (~5 × 10⁵ V/cm in GaAs).

The **reach-through** design separates them:

```
 light ↓
 ┌──────────────┐  p⁺   window/contact      (no field: carriers generated here are mostly lost)
 ├──────────────┤  π    absorber (1e14)     (moderate, nearly uniform field → drift collection)
 ├──────────────┤  p    charge layer (7e16) (field rises steeply → avalanche multiplication)
 ├──────────────┤  n⁺   contact
 └──────────────┘
```

At low bias the depletion region sits only around the p/n⁺ junction. As the reverse bias increases, it spreads up through the charge layer. Once the charge layer is fully depleted, the depletion **"reaches through"** into the lightly doped π absorber, and the absorber depletes almost immediately. From that point:

- extra voltage mostly raises the field across the whole stack, while the **charge layer keeps the peak field located at the p/n⁺ junction**;
- photo-generated electrons drift from the absorber into the high-field region and are multiplied there.

The **charge-layer sheet density** (N × t = 7×10¹⁶ cm⁻³ × 0.4 µm = 2.8 × 10¹² cm⁻²) is the key design parameter. It sets how large the field step is between the multiplication region and the absorber.

---

## 3. Device structure

*(The cross-section and doping profile are shown at the top of this page.)*

| # | Layer | Thickness | Doping (cm⁻³) | Function |
|---|---|---|---|---|
| 1 | p⁺ window / contact | 0.2 µm | p = 1 × 10¹⁸ | Ohmic top contact (anode) |
| 2 | π absorber | 1.2 µm | p = 1 × 10¹⁴ | Absorbs 800–870 nm photons; depleted above reach-through |
| 3 | p charge / multiplication | 0.4 µm | p = 7 × 10¹⁶ | Sets the field step; avalanche region at the p/n⁺ junction |
| 4 | n⁺ contact | 0.5 µm | n = 1 × 10¹⁸ | Bottom contact (cathode) |

- **Geometry:** 2-D, 10 µm wide × 2.3 µm deep. Currents are therefore given **per µm of device width (A/µm)**.
- **Mesh:** finer in y at the junctions: 10 nm at the window/absorber and absorber/charge interfaces, and **4 nm at the p/n⁺ multiplication junction**, where the field gradient is largest.
- **Illumination:** normal incidence from the top, through a 6 µm wide beam window centred on the device.

### Electric-field profile

![Analytic field profile](figures/efield_profile_analytic.png)

*This is an analytic depletion-approximation estimate, computed by `scripts/field_analytic.py` from the doping profile; it is not ATLAS output. It shows the reach-through behaviour: a nearly flat, moderate field across the π absorber (~0.8 × 10⁵ V/cm at −20 V) and a sharp peak at the p/n⁺ junction (~4.7 × 10⁵ V/cm at −20 V, ~5.8 × 10⁵ V/cm at breakdown). The full numerical profile is in `gaas_apd_efield_20V.str` and can be viewed in TonyPlot.*

---

## 4. Simulation setup

```mermaid
flowchart LR
    A["Deck 1<br/>Mesh · regions · doping"] --> B[("gaas_apd_structure.str")]
    B --> C["Deck 2<br/>Seeded reverse I-V<br/>to breakdown"]
    B --> D["Deck 3<br/>Dark I-V · photo I-V<br/>spectral sweep"]
    C --> E["V_br · gain M(V)<br/>E-field @ −20 V"]
    D --> F["Dark current<br/>EQE · responsivity"]
    E --> G["Python figures<br/>(scripts/)"]
    F --> G
```

The deck (`deck/gaas_apd.in`) runs three ATLAS sessions:

| Deck | Purpose | Output |
|---|---|---|
| 1 | Mesh, regions, electrodes, doping | `gaas_apd_structure.str` |
| 2 | Seeded reverse I-V to breakdown, gain extraction, field at −20 V | `gaas_apd_breakdown_iv.log`, `gaas_apd_efield_20V.str` |
| 3 | Dark I-V, photocurrent vs bias, spectral sweep at −20 V | `gaas_apd_dark_iv.log`, `gaas_apd_photo_iv_850nm.log`, `gaas_apd_spectral_qe.log` |

### Physical models

| Model | ATLAS keyword | Why it is needed |
|---|---|---|
| SRH recombination | `srh` (τₙ = τₚ = 10 ns) | Trap-assisted generation/recombination; sets dark current |
| Radiative recombination | `optr` (B = 2 × 10⁻¹⁰ cm³/s) | **The dominant bulk recombination path in a direct-gap semiconductor like GaAs** |
| Auger recombination | `auger` (Cₙ = 10⁻³⁰, Cₚ = 10⁻³¹ cm⁶/s) | Important in the heavily doped contact layers |
| Concentration-dependent mobility | `conmob` | Mobility falls in heavily doped layers |
| Field-dependent mobility | `fldmob` | Velocity saturation at high field |
| Bandgap narrowing | `bgn` | Heavy-doping effect in the p⁺ and n⁺ layers |
| Fermi–Dirac statistics | `fermi` | Required at 10¹⁸ cm⁻³ doping |
| Impact ionization | `impact selb` | Avalanche multiplication (see below) |
| Optics | `beam … front.refl back.refl` | Ray tracing with Fresnel reflection, wavelength-dependent GaAs n,k |

**Impact ionization** uses the Selberherr model, α(E) = a · exp[−(b/E)^β]. ATLAS's default coefficients are for **silicon**, so they are overridden with GaAs values:

| Carrier | a (cm⁻¹) | b (V/cm) | β |
|---|---|---|---|
| Electrons | 1.899 × 10⁵ | 5.75 × 10⁵ | 1.82 |
| Holes | 2.215 × 10⁵ | 6.57 × 10⁵ | 1.75 |

**Numerics:** Newton method with trap (step-halving) at convergence failure, `climit=1e-4` so very low currents resolve properly, and up to 25 iterations per bias point.

### Bias and illumination conditions

- **Breakdown sweep:** 1 V steps to −30 V, 0.5 V steps to −35 V, then 0.1 V steps to −40 V. It stops automatically at a 10 µA compliance. The device is lit with **weak 850 nm light (10⁻³ W/cm²)** so there is a measurable photocurrent to multiply and the gain can be extracted.
- **Spectral sweep:** −20 V, 1 W/cm², from 400 to 900 nm, with finer steps near the band edge.

---

## 5. Results and discussion

### 5.1 Breakdown and gain

Avalanche breakdown occurs at **V_br = 37.1 V**. The gain is the photocurrent divided by its value just after reach-through:

| Bias | M |
|---|---|
| −20 V | 1.40 |
| −30 V | 3.03 |
| −35 V | 9.5 |
| −36 V | 17.7 |

![Gain vs bias](figures/gain_vs_bias.png)

The four extracted points follow the empirical **Miller relation** M = 1 / [1 − (V/V_br)ⁿ] closely, with **n ≈ 1.9–2.0** (least-squares fit n = 2.00; fits through individual points give 1.88–2.02). That is typical of an abrupt-junction avalanche region. Useful gain of ~10–20 is reached 1–2 V below breakdown, which is the normal linear-mode operating window. The unity reference is taken at **−10 V on purpose**: below reach-through (~5–7 V) the absorber is not fully depleted, collection is incomplete, and using that current as the reference would **overstate the gain by ~35 %**.

### 5.2 Spectral responsivity

![Spectral responsivity](figures/spectral_responsivity.png)

| λ (nm) | 400 | 500 | 600 | 700 | 800 | 850 | 870 | 880 | 900 |
|---|---|---|---|---|---|---|---|---|---|
| Responsivity (A/W) | 0.025 | 0.149 | 0.323 | 0.487 | 0.614 | **0.632** | 0.630 | 0.157 | 0.007 |
| EQE | 0.08 | 0.37 | 0.67 | 0.86 | 0.95 | 0.92 | 0.90 | 0.22 | 0.01 |

All values are at −20 V (M ≈ 1.4–1.5). Full data: `results/gaas_apd_spectral_qe.csv`.

**The response has three regions:**

1. **400–550 nm, weak response.** GaAs absorbs short wavelengths extremely strongly (absorption depth of only tens of nm), so these photons are absorbed in the **heavily doped, field-free p⁺ window**. The minority electrons generated there mostly recombine before they reach the depletion region.
2. **750–870 nm, plateau.** Photons pass through the window and are absorbed in the depleted π layer, where every carrier is collected and multiplied.
3. **> 873 nm, sharp cutoff.** The photon energy falls below the GaAs bandgap (1.42 eV), so absorption collapses. The simulated 50 % point is ≈ 875 nm.

### 5.3 Optical budget

![Optical budget](figures/optical_budget.png)

About **one-third of the incident light is reflected** at the bare air/GaAs surface (n ≈ 3.6, so R ≈ 33 % at 850 nm). Near the band edge the absorber becomes partly transparent and transmission rises. A quarter-wave anti-reflection coating would recover most of the reflected light. That is the largest single improvement available (see Next steps).

### 5.4 Collection efficiency and gain vs wavelength

![Collected / absorbed](figures/collection_vs_wavelength.png)

Dividing the terminal current by the current from absorbed photons separates **optical losses** from **electrical losses and gain**:

- **Below 1 at short λ:** carriers generated in the p⁺ window are lost, as in 5.2.
- **Levels off at ≈ 1.49 for 750–870 nm:** every absorbed photon is collected *and* multiplied. 1.49 is close to the gain from the breakdown sweep at −20 V (1.40); the difference comes from the 1000× different light intensity between the two runs.

So at 850 nm and unity gain the device would give **EQE ≈ 0.62, responsivity ≈ 0.42 A/W**, limited almost entirely by reflection, with internal QE ≈ 100 %.

### 5.5 Dark current

The dark current at −20 V is **2 × 10⁻¹⁵ A/µm**, which is very low. This is expected from GaAs's wide bandgap and small intrinsic carrier density (nᵢ ≈ 2 × 10⁶ cm⁻³), and it is far below the photocurrent at any practical light level.

### 5.6 Raw TonyPlot output

| Anode current vs wavelength | Available vs source photocurrent |
|---|---|
| ![](figures/tonyplot_anode_current_vs_wavelength.png) | ![](figures/tonyplot_available_vs_source_photocurrent.png) |

---

## 6. How the figures of merit are extracted

For each wavelength, ATLAS writes three currents to the log:

| Quantity | Meaning |
|---|---|
| **Source photo current** I_src | q × (photon flux arriving at the device): the current if every incident photon were collected |
| **Available photo current** I_av | q × (photons actually absorbed in the device) |
| **Anode current** I | Terminal current actually measured |

From these:

- **External quantum efficiency:** EQE = I / I_src
- **Responsivity:** R = I / P_opt = EQE · λ[µm] / 1.24  (A/W)
- **Absorbed fraction:** I_av / I_src
- **Collection × gain:** I / I_av (internal QE × M)
- **Gain:** M(V) = I_ph(V) / I_ph(−10 V)
- **Breakdown voltage:** the bias at which |I| = 1 µA

The gain and breakdown extractions run automatically at the end of Deck 2 (`extract` statements). The spectral figures of merit are computed in `scripts/plot_spectral.py`.

---

## 7. Reproducing the results

**Requirements:** Silvaco TCAD (ATLAS + DeckBuild, any recent version) and Python 3 with NumPy and Matplotlib.

```bash
# 1. Run the simulation (about 7 minutes on a laptop)
deckbuild -run deck/gaas_apd.in

# 2. Export the spectral log to CSV from TonyPlot
#    (File → Export → CSV) and save it as results/gaas_apd_spectral_qe.csv

# 3. Regenerate all figures (run from the repository root)
python scripts/plot_spectral.py          # responsivity, optical budget, collection
python scripts/plot_structure_field.py   # cross-section, doping, analytic field
python scripts/plot_gain.py              # gain vs bias + Miller fit
```

### Repository layout

```
gaas-apd-850nm/
├── README.md
├── deck/
│   └── gaas_apd.in                  ATLAS input deck (3 sessions)
├── results/
│   └── gaas_apd_spectral_qe.csv     Spectral sweep at −20 V, 1 W/cm²
├── scripts/
│   ├── plot_spectral.py             EQE / responsivity / optical-budget plots
│   ├── plot_gain.py                 Gain vs bias + Miller fit
│   ├── plot_structure_field.py      Cross-section, doping and field plots
│   └── field_analytic.py            1-D depletion-approximation field solver
└── figures/                         All plots used in this README
```

---

## 8. Limitations and assumptions

- **2-D simulation:** currents are per µm of width. Real 3-D device currents also depend on the device area and on edge effects. **No guard ring** is modelled, so edge breakdown is not captured.
- **Impact-ionization coefficients** are literature values and have **not yet been calibrated** against measured GaAs APD data.
- **Local-field avalanche model:** dead-space effects, which matter in thin (< 0.5 µm) multiplication layers, are not included. The predicted gain–voltage curve may therefore differ from measured devices.
- **No excess-noise or bandwidth analysis yet.** Both are needed for a complete APD characterisation.
- **No surface recombination velocity** is set on the top surface. Short-wavelength response would fall further with realistic surface states.
- **The breakdown sweep stops at 10 µA compliance** because no series resistance is modelled. Behaviour after breakdown (snapback, quenching) is outside the scope of this study.
- The **field-profile figure is analytic**, from the depletion approximation; it is an illustration, not ATLAS output.

---

## 9. Version history

| Version | Change | Effect |
|---|---|---|
| v3 | Constant n = 3.65, k = 0.0813 for every wavelength | ✗ Unphysical response beyond the 873 nm band edge |
| v3 | No `front.refl` | ✗ ~33 % reflection loss ignored, so QE overestimated by ~1.5× |
| v3 | Unity gain taken at 5 V (before reach-through) | ✗ Gain overstated by ~35 % |
| **v4** | ATLAS wavelength-dependent GaAs n,k | ✓ Correct band-edge cutoff at ~875 nm |
| **v4** | `front.refl back.refl` | ✓ Realistic optical budget |
| **v4** | Unity gain at 10 V; compliance-limited breakdown sweep; dark I-V added | ✓ Correct gain; clean stop at breakdown |
| **v4** | `output` statement trimmed to accepted parameters | ✓ Deck runs from start to finish without errors |

---

## 10. Next steps

- [ ] Add a quarter-wave AR coating (`interface ar.thick=… ar.index=…`) and compare QE with and without it
- [ ] Thin the p⁺ window, or replace it with Al₀.₃Ga₀.₇As (transparent at 850 nm), to recover the blue response
- [x] Plot gain vs voltage and fit the Miller exponent n
- [ ] Sweep the charge-layer doping (5–9 × 10¹⁶ cm⁻³) to map the trade-off between V_br and absorber field
- [ ] Calibrate the impact-ionization coefficients against published GaAs APD measurements
- [ ] Add excess-noise factor (McIntyre) and transient / bandwidth analysis
- [ ] Add a guard ring and simulate edge breakdown

---

## 11. References

1. S. M. Sze and K. K. Ng, *Physics of Semiconductor Devices*, 3rd ed. Wiley, 2007. Ch. 13: photodetectors and avalanche photodiodes.
2. S. Selberherr, *Analysis and Simulation of Semiconductor Devices*. Springer, 1984. Impact-ionization model.
3. J. C. Campbell, "Recent advances in avalanche photodiodes," *J. Lightwave Technol.*, vol. 34, no. 2, pp. 278–285, 2016.
4. Silvaco Inc., *ATLAS User's Manual: Device Simulation Software*.

---

## 12. Glossary for students

| Term | Meaning |
|---|---|
| **APD** | Avalanche photodiode: a photodiode with internal gain from impact ionization |
| **Impact ionization** | A high-energy carrier knocks a valence electron into the conduction band, creating a new electron–hole pair |
| **Gain M** | Number of collected carriers per photo-generated carrier |
| **Breakdown voltage V_br** | Bias at which the avalanche becomes self-sustaining and the current runs away |
| **Reach-through** | The point at which the depletion region extends through the charge layer into the absorber |
| **Charge layer** | Thin, moderately doped layer that sets the field step between the absorber and the multiplication region |
| **π layer** | Very lightly doped p-type absorber (nearly intrinsic) |
| **EQE** | External quantum efficiency: collected electrons per *incident* photon |
| **IQE** | Internal quantum efficiency: collected electrons per *absorbed* photon |
| **Responsivity** | Photocurrent per unit optical power (A/W); R = EQE · λ[µm] / 1.24 |
| **Cutoff wavelength** | λ_c = 1.24 / E_g[eV]; above it the semiconductor is transparent |
| **SRH / radiative / Auger** | Recombination through traps / by emitting a photon / by giving energy to a third carrier |

---

*Questions or suggestions are welcome. Open an issue or contact me on [LinkedIn](https://www.linkedin.com/in/marwan-abdelwahab-766a17241/).*
