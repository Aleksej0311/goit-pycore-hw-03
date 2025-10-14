from datetime import datetime

def get_days_from_today(date):
    try:
        input_date = datetime.strptime(date, '%Y-%m-%d').date()
        today = datetime.today().date()
        delta = today - input_date
        return delta.days
    except ValueError:
        return "Помилка: невірний формат дати. Використовуйте формат 'YYYY-MM-DD'."

print(get_days_from_today("2014-10-09")) # минула дата
print(get_days_from_today("2029-03-14")) # майбутня дата
print(get_days_from_today("2025-10-13")) # сьогодні
print(get_days_from_today("2025/10/13")) # невірний формат дати