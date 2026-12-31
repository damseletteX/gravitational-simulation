<div align="center">

# Gravitational Simulation of the N-body problem

**A 2D C++ simulation of the Sun–Earth–Moon system using Newtonian gravity and Velocity Verlet.**

[![C++](https://img.shields.io/badge/C%2B%2B-17-blue?logo=cplusplus)](https://isocpp.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2011-0078D4?logo=windows)](https://www.microsoft.com/windows)

[English](README.md) · [Русский](README.ru.md) · [Plots](plots/) · [Tesla Roadster experiment](Find-Tesla-Roadster/)

</div>

## About

This repository contains two independent C++ programs:

- **`cosmos.cpp`** simulates the Sun, Earth, and Moon as a three-body system over ten simulated years. It also includes a separate Earth–Moon calculation for checking energy behavior.
- **`Find-Tesla-Roadster/`** estimates the trajectory of the Tesla Roadster in a simplified Sun–Earth–Tesla model.

Both programs use Newtonian gravity and the **Velocity Verlet** integration method. The models are two-dimensional and intended for educational and numerical experiments, not precise astronomical predictions.

## Download for Windows 11

Prebuilt executables are available in release **v0.1**:

- [Download cosmos.exe](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/cosmos.exe) — Sun–Earth–Moon simulation.
- [Download WhereIsTesla.exe](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/WhereIsTesla.exe) — Tesla Roadster experiment.
- [View all releases](https://github.com/damseletteX/gravitational-simulation/releases).

Download an executable and run it on Windows 11.

## Build from source

Requires a C++17 compiler, such as MinGW-w64 or MSVC.

Main simulation:

```bash
g++ -std=c++17 -O2 cosmos.cpp -o cosmos.exe
```

Tesla experiment:

```bash
g++ -std=c++17 -O2 Find-Tesla-Roadster/WhereIsTesla.cpp -o WhereIsTesla.exe
```

## Plots

The [plots directory](plots/) contains figures and the Python script used to generate them:
- [Convergence](plots/graph1_convergence.png)
- [Method comparison](plots/graph2_comparison.png)
- [10-year energy stability](plots/graph3_stability_10y.png)
- [Earth–Moon distance](plots/graph4_distance_analysis.png)

The method-comparison plot is illustrative and uses predefined curves.

## Repository

- [Main simulation source](cosmos.cpp)
- [Tesla Roadster source and documentation](Find-Tesla-Roadster/)
- [Plotting scripts and figures](plots/)
- [Research paper](thesis.pdf)
