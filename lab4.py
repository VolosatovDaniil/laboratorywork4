import math
import matplotlib.pyplot as plt
import random

# Функція для обчислення середнього значення
def calculate_mean(data):
    return sum(data) / len(data)

# Функція для розрахунку коефіцієнта кореляції Пірсона
def calculate_correlation(x, y):
    n = len(x)
    if n != len(y):
        print("Помилка: довжина масивів X та Y має бути однаковою!")
        return 0

    mx = calculate_mean(x)
    my = calculate_mean(y)

    numerator = 0
    denom_x = 0
    denom_y = 0

    for i in range(n):
        diff_x = x[i] - mx
        diff_y = y[i] - my
        
        numerator += diff_x * diff_y
        denom_x += diff_x ** 2
        denom_y += diff_y ** 2

    denominator = math.sqrt(denom_x * denom_y)

    if denominator == 0:
        return 0
        
    r = numerator / denominator
    return r

# Функція для перевірки значущості (t-критерій Стьюдента)
def check_significance(r, n):
    if abs(r) >= 1: 
        return 0
    
    t_value = (abs(r) * math.sqrt(n - 2)) / math.sqrt(1 - r**2)
    return t_value

# Функція для визначення сили зв'язку
def interpret_strength(r):
    abs_r = abs(r)
    if abs_r <= 0.3:
        return "Слабкий"
    elif 0.3 < abs_r <= 0.5:
        return "Помірний"
    elif 0.5 < abs_r <= 0.7:
        return "Помітний"
    elif 0.7 < abs_r <= 0.9:
        return "Досить тісний"
    else:
        return "Дуже тісний"
    
# Функція лінійної регресії
def linear_regression(x, y):
    n = len(x)
    mx = calculate_mean(x)
    my = calculate_mean(y)
    
    numerator = 0
    denom = 0
    for i in range(n):
        numerator += (x[i] - mx) * (y[i] - my)
        denom += (x[i] - mx) ** 2
        
    k = numerator / denom
    b = my - k * mx
    return k, b


n_points = 50
X = [i for i in range(n_points)] 
Y = [2 * x + 5 + random.uniform(-10, 10) for x in X]

# Розрахунок коефіцієнта кореляції
r = calculate_correlation(X, Y)

# Оцінка сили зв'язку
strength = interpret_strength(r)
direction = "Прямий" if r > 0 else "Обернений"

# Перевірка значущості
t_calc = check_significance(r, n_points)
df = n_points - 2
t_table_approx = 2.01 
is_significant = t_calc > t_table_approx


# Вивід результатів
print(f"--- Результати Кореляційного Аналізу ---")
print(f"Кількість спостережень (n): {n_points}")
print(f"Коефіцієнт кореляції (r): {r:.4f}")
print(f"Характеристика зв'язку: {strength}, {direction}")
print(f"Критерій Стьюдента (t розрах): {t_calc:.4f}")
print(f"Значимість (при t_crit ≈ {t_table_approx}): {'Зв\'язок значущий' if is_significant else 'Зв\'язок випадковий'}")

# Розрахунок лінії регресії для відображення тенденції
k, b = linear_regression(X, Y)
Y_pred = [k * x + b for x in X]

plt.figure(figsize=(10, 6))

# Кореляційне поле
plt.scatter(X, Y, color='blue', label='Дані спостережень', alpha=0.6)

# Лінія регресії
plt.plot(X, Y_pred, color='red', linewidth=2, label=f'Лінія тренду: y = {k:.2f}x + {b:.2f}')

plt.title(f"Кореляційне поле (r = {r:.3f})")
plt.xlabel("Змінна X (Фактор)")
plt.ylabel("Змінна Y (Результат)")
plt.legend()
plt.grid(True)
plt.show()