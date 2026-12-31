<div align="center">

# 🚗 Find the Tesla Roadster

**A small C++ orbital-mechanics experiment.**

[![C++](https://img.shields.io/badge/C%2B%2B-17-blue?logo=cplusplus)](https://isocpp.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2011-0078D4?logo=windows)](https://www.microsoft.com/windows)

[← Main project](../README.md) · [Windows download](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/WhereIsTesla.exe) · [All releases](https://github.com/damseletteX/gravitational-simulation/releases)

</div>

## About

`WhereIsTesla.cpp` models the Sun, Earth, and Tesla Roadster in a simplified 2D gravitational system. It uses orbital parameters defined in the source code and the **Velocity Verlet** method with a one-hour time step. The program prints yearly positions and distances over a 100-year simulation.

This is an educational experiment, **not a live tracker**. Its results are not the Roadster's precise current coordinates.

## Download for Windows 11

[Download WhereIsTesla.exe](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/WhereIsTesla.exe) from release **v0.1**.

## Build from source

Requires a C++17 compiler:

```bash
g++ -std=c++17 -O2 WhereIsTesla.cpp -o WhereIsTesla.exe
```

Run `WhereIsTesla.exe` from Command Prompt or PowerShell.

## Source

- [WhereIsTesla.cpp](WhereIsTesla.cpp)
- [Main simulation](../cosmos.cpp)
