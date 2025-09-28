"""
Завдання 2
Ваше друге завдання полягає в обчисленні значення інтеграла функції методом Монте-Карло.
"""

import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import random


# Визначення функції та межі інтегрування
def f(x):
    return x**2


a = 0  # Нижня межа
b = 2  # Верхня межа


def is_inside(f, x, y):
    """Перевіряє, чи знаходиться точка (x, y) всередині фігури обмеженої функцією"""
    return y <= f(x)


def monte_carlo(x_max, y_max, num_points, show_animation=False):

    # Створення діапазону значень для x
    x_curve = np.linspace(-0.5, 2.5, 400)
    y_curve = f(x_curve)

    # Створення графіка
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 6))

    ax1.plot(x_curve, y_curve, "r", linewidth=2, label=f"f(x) = x²")

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax1.fill_between(ix, iy, color="lightblue", alpha=0.3, label="Область інтегрування")

    # Генерація випадкових точок
    points_inside = []
    points_outside = []

    for i in range(num_points):
        x_random = random.uniform(0, x_max)
        y_random = random.uniform(0, y_max)

        if is_inside(f, x_random, y_random):
            points_inside.append((x_random, y_random))
        else:
            points_outside.append((x_random, y_random))

    # Розділення точок на координати для відображення
    if points_inside:
        x_inside, y_inside = zip(*points_inside)
        ax1.scatter(
            x_inside,
            y_inside,
            c="green",
            s=1,
            alpha=0.6,
            label=f"Точки всередині ({len(points_inside)})",
        )

    if points_outside:
        x_outside, y_outside = zip(*points_outside)
        ax1.scatter(
            x_outside,
            y_outside,
            c="red",
            s=1,
            alpha=0.6,
            label=f"Точки ззовні ({len(points_outside)})",
        )

    # Розрахунок площі за методом Монте-Карло
    M = len(points_inside)
    N = len(points_inside) + len(points_outside)
    area_rectangle = x_max * y_max
    estimated_area = (M / N) * area_rectangle if N > 0 else 0

    # Налаштування таблички статистики
    ax1.set_xlim([x_curve[0], x_curve[-1]])
    ax1.set_ylim([0 - 0.1, y_max + 0.1])
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.axvline(x=a, color="gray", linestyle="-", alpha=0.7)
    ax1.axvline(x=b, color="gray", linestyle="-", alpha=0.7)
    ax1.set_title(f"Метод Монте-Карло")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Обчислення площі методом інтеграла
    exact_result, error = spi.quad(f, a, b)

    # Статистика
    accuracy = (
        abs(estimated_area - exact_result) / exact_result * 100
        if exact_result != 0
        else 0
    )

    ax2.axis("off")  # Вимикаємо осі для текстового відображення

    stats_text = f"""
📊 СТАТИСТИКА МЕТОДУ МОНТЕ-КАРЛО

🎯 Параметри:
   • Функція: f(x) = x²
   • Межі інтегрування: [{a}, {b}]

📈 Результати:
   • Точок всередині: {M:,} ({M/N*100:.1f}%)
   • Точок ззовні: {N-M:,} ({(N-M)/N*100:.1f}%)
   • Загальна кількість: {N:,}

🔢 Обчислення:
   • Оцінка Монте-Карло: {estimated_area:.6f}
   • Точне значення: {exact_result:.6f}
   • Абсолютна помилка: {abs(estimated_area - exact_result):.6f}
   • Відносна помилка: {accuracy:.3f}%
    """

    ax2.text(
        0.05,
        0.95,
        stats_text,
        transform=ax2.transAxes,
        fontsize=10,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray", alpha=0.8),
    )

    plt.tight_layout()
    plt.show()

    return estimated_area, exact_result, M, N


# Обчислення точного значення інтеграла
exact_result, error = spi.quad(f, a, b)

# Параметри для Монте-Карло
x_max = 2
y_max = 4
num_points = 100000  # Кількість точок

# Виконання Монте-Карло з візуалізацією
estimated_area, exact, inside, total = monte_carlo(x_max, y_max, num_points)

print(f"📊 Результати:")
print(f"   Кількість точок:    {num_points}")
print(f"   Оцінка Монте-Карло: {estimated_area:.6f}")
print(f"   Точне значення:     {exact:.6f}")
print(f"   Абсолютна помилка:  {abs(estimated_area - exact):.6f}")
print(f"   Відносна помилка:   {abs(estimated_area - exact)/exact*100:.3f}%")
print()
print("=" * 60)
