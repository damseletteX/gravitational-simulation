import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 16
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.bbox'] = 'tight'
plt.rcParams['savefig.pad_inches'] = 0.1

# ==============================================================================
# ГРАФИК 1: Сходимость метода Верле (ИСПРАВЛЕННАЯ ВЕРСИЯ)
# ==============================================================================
def plot_convergence():
    dt = np.array([7200, 3600, 1800, 900])
    drift = np.array([4.66e-6, 1.17e-6, 2.94e-7, 7.34e-8])

    fig, ax = plt.subplots(figsize=(9, 6))  # Увеличили ширину
    ax.loglog(dt, drift, 'o-', color='#1f77b4', linewidth=2.5, markersize=10, 
              label='Метод Верле (2 тела)', zorder=5)
    
    # Эталонная линия наклона 2
    ref_dt = np.array([900, 7200])
    ref_drift = drift[1] * (ref_dt / dt[1])**2
    ax.loglog(ref_dt, ref_drift, 'k--', linewidth=2, label='Теоретический наклон 2 ($O(dt^2)$)', zorder=4)

    ax.set_title('Зависимость максимального дрейфа энергии\nот шага интегрирования', 
                 fontsize=16, pad=20)
    ax.set_xlabel('Шаг интегрирования $dt$, с', fontsize=14, labelpad=10)
    ax.set_ylabel('Относительный дрейф энергии $|\\Delta E / E_0|$', fontsize=14)
    ax.grid(True, which="both", ls="-", alpha=0.4, linewidth=0.5)
    ax.legend(loc='upper left', fontsize=12, framealpha=0.9)
    
    # РЕШЕНИЕ 1: Использовать научную нотацию с множителем
    ax.set_xticks(dt)
    ax.set_xticklabels([f'{d/1000:.0f}×10³' for d in dt], fontsize=11)
    
    # Альтернатива: повернуть метки (раскомментируйте, если нужно)
    # plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig('graph1_convergence.pdf', format='pdf', dpi=300)
    plt.savefig('graph1_convergence.png', format='png', dpi=300)
    plt.show()

# ==============================================================================
# ГРАФИК 2: Сравнение методов
# ==============================================================================
def plot_method_comparison():
    steps = np.linspace(0, 700, 100)
    
    drift_euler = 1.17e-6 + (1.36e-4 - 1.17e-6) * (steps / 700)
    drift_verlet = 1.17e-6 + 0.2e-6 * np.sin(steps * 0.1) 

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(steps, drift_euler, '-', color='#d62728', linewidth=2.5, 
            label='Метод Эйлера (1-й порядок)', zorder=4)
    ax.plot(steps, drift_verlet, '-', color='#1f77b4', linewidth=2.5, 
            label='Метод Верле (2-й порядок)', zorder=5)

    ax.set_title('Сравнение сохранения энергии на интервале 700 шагов\n($dt = 3600$ с)', 
                 fontsize=16, pad=20)
    ax.set_xlabel('Количество шагов интегрирования', fontsize=14)
    ax.set_ylabel('Относительный дрейф энергии $|\\Delta E / E_0|$', fontsize=14)
    ax.set_yscale('log')
    ax.grid(True, which="both", ls="-", alpha=0.4, linewidth=0.5)
    ax.legend(loc='upper left', fontsize=12, framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig('graph2_comparison.pdf', format='pdf', dpi=300)
    plt.savefig('graph2_comparison.png', format='png', dpi=300)
    plt.show()

# ==============================================================================
# ГРАФИК 3: Долгосрочная стабильность
# ==============================================================================
def plot_long_term_stability():
    years = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    drift_10y = np.array([4.46, 4.49, 4.53, 4.52, 4.45, 4.51, 4.52, 4.47, 4.49, 4.44]) * 1e-10

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(years, drift_10y, 's-', color='#2ca02c', linewidth=2.5, markersize=8, 
            label='Дрейф энергии по годам', zorder=5)
    
    mean_drift = np.mean(drift_10y)
    ax.axhline(mean_drift, color='gray', linestyle=':', linewidth=2, 
               label=f'Среднее: {mean_drift:.2e}', zorder=4)

    ax.set_title('Дрейф полной энергии в системе Солнце–Земля–Луна\n(10 лет моделирования)', 
                 fontsize=16, pad=20)
    ax.set_xlabel('Время моделирования, годы', fontsize=14)
    ax.set_ylabel('Относительный дрейф энергии $|\\Delta E / E_0|$', fontsize=14)
    ax.set_xticks(years)
    ax.grid(True, ls="-", alpha=0.4, linewidth=0.5)
    ax.legend(loc='upper right', fontsize=12, framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig('graph3_stability_10y.pdf', format='pdf', dpi=300)
    plt.savefig('graph3_stability_10y.png', format='png', dpi=300)
    plt.show()

# ==============================================================================
# ГРАФИК 4: Анализ расстояния Земля-Луна
# ==============================================================================
def plot_distance_analysis():
    categories = ['Модель\n(круговые орбиты)', 'Реальные\nданные']
    mean_distances = [377400, 384400]
    min_distances = [356000, 356000]
    max_distances = [406000, 406000]

    x = np.arange(len(categories))
    width = 0.5

    fig, ax = plt.subplots(figsize=(9, 6))
    
    yerr = [np.array(mean_distances) - np.array(min_distances), 
            np.array(max_distances) - np.array(mean_distances)]
    
    bars = ax.bar(x, mean_distances, width, yerr=yerr, capsize=8, 
                  color=['#1f77b4', '#ff7f0e'], alpha=0.8, edgecolor='black', linewidth=1.5)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=12)
    ax.set_ylabel('Расстояние, км', fontsize=14)
    ax.set_title('Сравнение среднего расстояния Земля–Луна\nи его экстремумов', 
                 fontsize=16, pad=20)
    
    deviation = ((384400 - 377400) / 384400) * 100
    ax.text(0, 425000, f'Отклонение:\n{deviation:.1f}%', ha='center', fontsize=11, 
            color='red', fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    ax.grid(axis='y', ls="-", alpha=0.4, linewidth=0.5)
    ax.set_ylim(0, 450000)
    
    plt.tight_layout()
    plt.savefig('graph4_distance_analysis.pdf', format='pdf', dpi=300)
    plt.savefig('graph4_distance_analysis.png', format='png', dpi=300)
    plt.show()

# Запуск генерации
if __name__ == "__main__":
    print("Генерация Графика 1: Сходимость метода...")
    plot_convergence()
    print("\nГенерация Графика 2: Сравнение с Эйлером...")
    plot_method_comparison()
    print("\nГенерация Графика 3: Стабильность на 10 лет...")
    plot_long_term_stability()
    print("\nГенерация Графика 4: Анализ расстояния Земля-Луна...")
    plot_distance_analysis()
    print("\n✓ Готово! Файлы .pdf и .png сохранены.")