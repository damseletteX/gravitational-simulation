<div align="center">

# ☀️ Gravitational Simulation

**A 2D numerical simulation of the Sun–Earth–Moon system using Newtonian gravity and the Velocity Verlet integrator.**

[![C++](https://img.shields.io/badge/C%2B%2B-17-blue?logo=cplusplus)](https://isocpp.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2011-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![Numerical method](https://img.shields.io/badge/integrator-Velocity%20Verlet-6f42c1)](#numerical-method)
[![License](https://img.shields.io/badge/license-not%20specified-lightgrey)](#)

[English](README.md) · [Русский](README.ru.md) · [Plots & results](plots/) · [Tesla Roadster project](Find-Tesla-Roadster/)

</div>

---

## Overview

This project explores orbital motion in a simplified gravitational model. It contains two C++ programs:

- **`cosmos.cpp`** — simulates the Sun, Earth, and Moon as a three-body system for ten simulated years. It also runs a separate two-body Earth–Moon calculation to check the numerical integrator's energy behaviour.
- **`Find-Tesla-Roadster/`** — a separate experiment that estimates the trajectory of the Tesla Roadster launched into space in 2018, using a set of orbital elements and a Sun–Earth–Tesla gravitational model.

The simulation is intended for educational and experimental use. It is a simplified 2D model, not a precision ephemeris or an astronomy-grade prediction tool.

## Highlights

- Newtonian pairwise gravitational interactions.
- Two-dimensional positions, velocities, and accelerations.
- Velocity Verlet time integration.
- Total mechanical energy calculation.
- Collision detection based on the bodies' radii.
- Two-body Earth–Moon verification and a ten-year Sun–Earth–Moon run.
- Plotting scripts and generated figures for numerical analysis.

## Physics and numerical method

For each pair of bodies, the gravitational acceleration is calculated using Newton's law of universal gravitation:

\[
\mathbf a_i = G \sum_{j \ne i} m_j
\frac{\mathbf r_j-\mathbf r_i}{|\mathbf r_j-\mathbf r_i|^3}.
\]

The implementation updates positions and then recomputes accelerations before updating velocities with the average of the old and new accelerations. This is the **Velocity Verlet** scheme, a second-order time integrator commonly used in mechanical simulations.

The program also evaluates the total mechanical energy:

\[
E = \sum_i \frac{m_i |\mathbf v_i|^2}{2}
- \sum_{i<j}\frac{Gm_im_j}{r_{ij}}.
\]

Relative energy drift is used as a numerical diagnostic; it is not, by itself, a complete measure of physical accuracy.

## Results and plots

The repository includes four generated plots (PNG and PDF):

| Plot | What it shows |
|---|---|
| [Convergence](plots/graph1_convergence.png) | Energy drift as the integration time step changes |
| [Method comparison](plots/graph2_comparison.png) | Illustrative Euler vs. Verlet energy-drift comparison |
| [10-year stability](plots/graph3_stability_10y.png) | Energy drift during the Sun–Earth–Moon simulation |
| [Earth–Moon distance](plots/graph4_distance_analysis.png) | Comparison of modelled and reference Earth–Moon distances |

Browse all figures and source plotting code in **[the plots directory](plots/)**.

> **Note:** the figures are generated from the data and assumptions encoded in `plots/plots.py`. In particular, the method-comparison plot uses predefined curves; it should be read as an illustration, not as output from two independently executed solvers.

## Build and run

### Requirements

- Windows 11 (or another platform with a compatible C++ compiler).
- A C++17-compatible compiler, such as MSVC or MinGW-w64 GCC.

### Compile with MinGW-w64

From the repository root:

```bash
g++ -std=c++17 -O2 -Wall -Wextra cosmos.cpp -o cosmos.exe
./cosmos.exe
```

To build the Tesla Roadster experiment:

```bash
g++ -std=c++17 -O2 -Wall -Wextra Find-Tesla-Roadster/WhereIsTesla.cpp -o where_is_tesla.exe
./where_is_tesla.exe
```

On Windows Command Prompt, run the generated executable directly (for example, `cosmos.exe`).

## Download prebuilt Windows binaries

Prebuilt Windows 11 executables should be published on the GitHub Releases page:

**[⬇️ View releases and download binaries](https://github.com/damseletteX/gravitational-simulation/releases)**

There are currently no published GitHub releases or binary assets in this repository. The link will become the download location once a release is created. Until then, compile the programs using the instructions above.

## Tesla Roadster experiment

The separate **[Find-Tesla-Roadster](Find-Tesla-Roadster/)** project initializes the Roadster's orbit from the orbital parameters defined in its source code and numerically evolves a Sun–Earth–Tesla model. It is an exploratory calculation with simplifying assumptions, not a live location tracker.

See the [Tesla project README](Find-Tesla-Roadster/README.md) for its own build and usage notes.

## Repository structure

```text
.
├── cosmos.cpp                       # Sun–Earth–Moon simulation + 2-body check
├── Find-Tesla-Roadster/
│   ├── README.md                    # Tesla experiment documentation
│   └── WhereIsTesla.cpp             # Tesla trajectory experiment
├── plots/
│   ├── plots.py                     # Plot generation script
│   ├── graph1_convergence.{png,pdf}
│   ├── graph2_comparison.{png,pdf}
│   ├── graph3_stability_10y.{png,pdf}
│   └── graph4_distance_analysis.{png,pdf}
├── README.md                        # English documentation
└── README.ru.md                     # Russian documentation
```

## Limitations

- The main simulation is two-dimensional and contains exactly three bodies; it is not a general-purpose N-body framework.
- Initial conditions are idealized. The Earth and Moon are initialized with simplified circular-orbit velocities.
- The model does not include perturbations from other planets, relativistic effects, or external forces.
- Numerical stability does not guarantee that the simplified initial conditions reproduce the real Solar System.
- The Tesla experiment uses fixed orbital parameters and its own simplified model; results should not be treated as real-time coordinates.

## References

- [Newton's law of universal gravitation](https://en.wikipedia.org/wiki/Newton%27s_law_of_universal_gravitation)
- [Velocity Verlet integration](https://en.wikipedia.org/wiki/Verlet_integration)
- [Repository source code](https://github.com/damseletteX/gravitational-simulation)

---

<div align="center">

Made for learning, numerical experiments, and curiosity about orbital mechanics. 🌌

</div>
