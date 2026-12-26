"""Три формы импорта и один опыт с календарём."""

import math
import calendar as cal
from datetime import date
from expedition_tools import bottles_needed


print("Округляем вверх:", math.ceil(13 / 12))
first_weekday, days = cal.monthrange(2026, 2)
print("Месяц:", first_weekday, days)
print("Дата:", date(2026, 2, 1))
print("Бутылки:", bottles_needed(3, 2))
