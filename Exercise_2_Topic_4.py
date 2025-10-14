import random

def get_numbers_ticket(min, max, quantity):
    if not (1 <= min < max <= 1000):
        return []
    if not (0 < quantity <= (max - min + 1)):
        return []

    numbers = sorted(random.sample(range(min, max + 1), quantity))

    numbers_str = ", ".join(map(str, numbers))
    return f"Ваші лотерейні числа: {numbers_str}"

print(get_numbers_ticket(1, 49, 6))   # від 1 до 49, шість чисел
print(get_numbers_ticket(1, 36, 5))   # від 1 до 36, п'ять чисел
print(get_numbers_ticket(10, 20, 0))  # Помилка
print(get_numbers_ticket(1, 2000, 10))   # Помилка