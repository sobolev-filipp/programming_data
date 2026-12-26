"""Одна запись JSON и восстановление Python-данных."""

import json

state = {"name": "Лея", "coins": 12, "inventory": ["карта", "ключ"], "ready": True}
with open("demo_save.json", "w", encoding="utf-8") as file:
    json.dump(state, file, ensure_ascii=False, indent=2)

with open("demo_save.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded["name"], loaded["coins"], loaded["inventory"])
