import random


def f(x):
    return x**2


def monte_carlo_integral(func, a, b, experiments=100000):
    total = 0

    for _ in range(experiments):
        x = random.uniform(a, b)
        total += func(x)

    return (b - a) * total / experiments


def analytical_integral_x_squared(a, b):
    return (b**3 - a**3) / 3


if __name__ == "__main__":
    a = 0
    b = 2
    experiments = 100000

    random.seed(42)

    monte_carlo_result = monte_carlo_integral(f, a, b, experiments)
    analytical_result = analytical_integral_x_squared(a, b)
    difference = abs(analytical_result - monte_carlo_result)

    print(f"Функція: f(x) = x^2")
    print(f"Межі інтегрування: від {a} до {b}")
    print(f"Кількість випадкових точок: {experiments}")
    print(f"Метод Монте-Карло: {monte_carlo_result:.6f}")
    print(f"Аналітичний результат: {analytical_result:.6f}")
    print(f"Різниця: {difference:.6f}")

