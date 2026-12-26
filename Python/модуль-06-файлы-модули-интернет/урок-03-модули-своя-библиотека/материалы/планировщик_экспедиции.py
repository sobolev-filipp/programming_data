"""Планировщик запасов до конца текущего месяца."""

import calendar
import datetime as dt
import expedition_tools as tools


def run():
    today = dt.date.today()
    first_weekday, last_day = calendar.monthrange(today.year, today.month)
    days = last_day - today.day + 1

    print(f"Сегодня: {today.day}.{today.month}.{today.year}")
    print(f"В этом месяце {last_day} дней; с сегодняшним осталось {days}.")
    team_text = input("Сколько человек в отряде? ").strip()
    if not team_text.isdigit() or int(team_text) == 0:
        print("Введите положительное целое число участников.")
        return

    people = int(team_text)
    bottles = tools.bottles_needed(people, days)
    crates = tools.crates_needed(bottles)
    print(tools.make_report(people, days, bottles, crates))
    print(f"Первый день месяца в календаре: {first_weekday} (понедельник = 0).")


run()
