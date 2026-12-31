<div align="center">

# 🚗 Find the Tesla Roadster

**A small orbital-mechanics experiment estimating the trajectory of the Tesla Roadster launched into space in 2018.**

[![C++](https://img.shields.io/badge/C%2B%2B-17-blue?logo=cplusplus)](https://isocpp.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2011-0078D4?logo=windows)](https://www.microsoft.com/windows)

[← Back to the main project](../README.md) · [Русская версия](README.ru.md) · [Releases / Windows downloads](https://github.com/damseletteX/gravitational-simulation/releases)

</div>

## About

`WhereIsTesla.cpp` models the Sun, Earth, and Tesla Roadster in a simplified two-dimensional gravitational system. The Roadster's initial state is derived from the orbital parameters hard-coded in the source file:

- semi-major axis: 1.3251 AU;
- eccentricity: 0.2559073;
- orbital period: 557.165 days;
- longitude of ascending node: 316.92°;
- argument of periapsis: 177.75°.

The initial position is set at periapsis. The program then advances the system with the Velocity Verlet method using a one-hour time step and prints yearly orbital coordinates and distances for a 100-year integration.

This is an educational numerical experiment, **not a live tracker**. Its output depends on the selected orbital elements, epoch assumptions, and simplified 2D model; it should not be interpreted as the Roadster's precise current location.

## Build and run

Requires a C++17-compatible compiler (for example, MinGW-w64 GCC or MSVC).

With MinGW-w64:

```bash
g++ -std=c++17 -O2 -Wall -Wextra WhereIsTesla.cpp -o where_is_tesla.exe
./where_is_tesla.exe
```

On Windows, run `where_is_tesla.exe` from Command Prompt or PowerShell.

## Prebuilt Windows 11 binaries

Check the [GitHub Releases page](https://github.com/damseletteX/gravitational-simulation/releases) for downloadable builds. No release assets are currently published; compile from source using the command above until a Windows binary is attached to a release.

## Source

- [WhereIsTesla.cpp](WhereIsTesla.cpp)
- [Main gravitational simulation](../cosmos.cpp)
- [Main project documentation](../README.md)
