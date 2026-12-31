<div align="center">

# ☀️ Моделирование гравитации

**Двумерная модель системы Солнце–Земля–Луна на C++ с использованием ньютоновского тяготения и метода Velocity Verlet.**

[![C++](https://img.shields.io/badge/C%2B%2B-17-blue?logo=cplusplus)](https://isocpp.org/)
[![Платформа](https://img.shields.io/badge/платформа-Windows%2011-0078D4?logo=windows)](https://www.microsoft.com/windows)

[English](README.md) · [Русский](README.ru.md) · [Графики](plots/) · [Эксперимент с Tesla Roadster](Find-Tesla-Roadster/)

</div>

## О проекте

В репозитории находятся две независимые программы на C++:

- **`cosmos.cpp`** моделирует систему из Солнца, Земли и Луны на протяжении десяти условных лет. Также в программе есть отдельный расчёт системы Земля–Луна для проверки поведения энергии.
- **`Find-Tesla-Roadster/`** рассчитывает примерную траекторию Tesla Roadster в упрощённой модели Солнце–Земля–Tesla.

Обе программы используют ньютоновское тяготение и метод интегрирования **Velocity Verlet**. Модели двумерные и предназначены для обучения и численных экспериментов, а не для точного астрономического прогнозирования.

## Скачать для Windows 11

Готовые исполняемые файлы доступны в релизе **v0.1**:

- [Скачать cosmos.exe](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/cosmos.exe) — моделирование системы Солнце–Земля–Луна.
- [Скачать WhereIsTesla.exe](https://github.com/damseletteX/gravitational-simulation/releases/download/v0.1/WhereIsTesla.exe) — эксперимент с Tesla Roadster.
- [Все релизы](https://github.com/damseletteX/gravitational-simulation/releases).

Скачайте нужный файл и запустите его в Windows 11.

## Сборка из исходного кода

Понадобится компилятор с поддержкой C++17, например MinGW-w64 или MSVC.

Основная модель:

```bash
g++ -std=c++17 -O2 cosmos.cpp -o cosmos.exe
```

Эксперимент с Tesla:

```bash
g++ -std=c++17 -O2 Find-Tesla-Roadster/WhereIsTesla.cpp -o WhereIsTesla.exe
```

## Графики

В [каталоге plots](plots/) находятся графики и Python-скрипт для их построения:

- [Сходимость](plots/graph1_convergence.png)
- [Сравнение методов](plots/graph2_comparison.png)
- [Стабильность энергии за 10 лет](plots/graph3_stability_10y.png)
- [Расстояние Земля–Луна](plots/graph4_distance_analysis.png)

График сравнения методов является иллюстративным и построен по заранее заданным кривым.

## Материалы проекта

- [Исходный код основной модели](cosmos.cpp)
- [Код и описание эксперимента с Tesla Roadster](Find-Tesla-Roadster/)
- [Графики и скрипты](plots/)
- [Исследовательская работа](thesis.pdf)
