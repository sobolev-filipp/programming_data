"""Собственная библиотека расчётов для экспедиции."""

import math


def bottles_needed(people, days, per_person=2):
    # На каждый день каждому участнику нужна своя порция воды.
    return people * days * per_person


def crates_needed(bottles, crate_size=12):
    # Даже неполный ящик нужно взять целиком.
    return math.ceil(bottles / crate_size)


def make_report(people, days, bottles, crates):
    return f"Участники: {people}; дни: {days}; бутылки: {bottles}; ящики: {crates}"
