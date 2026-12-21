"""Опыты с разбором и сборкой текста."""

raw = "  Лея | старый_мост | сигнал_найден  "
parts = raw.split("|")
print("Частей:", len(parts))
clean = []
for part in parts:
    clean.append(part.strip().replace("_", " "))
print("Разбор:", clean)
print("Сборка:", " | ".join(clean))
print("Позиция 'мост':", raw.find("мост"))
print("Есть 'маяк':", "маяк" in raw)
