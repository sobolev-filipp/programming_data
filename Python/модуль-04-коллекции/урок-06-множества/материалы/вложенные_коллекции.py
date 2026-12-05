# Примеры части 3. Запускай по блокам.

_map = [
    ["старт", "монета", "стена"],
    ["дорога", "ключ", "дверь"],
    ["стена", "дорога", "выход"]
]
print(_map[0])
print(_map[0][0])
print(_map[1][2])

print(_map[1][1])
_map[0][1] = "дорога"
print(_map[0])

players = [
    {"name": "Маг", "hp": 80, "inventory": ["посох", "зелье"]},
    {"name": "Рыцарь", "hp": 120, "inventory": ["меч", "щит"]}
]
print(players[0])
print(players[0]["name"])
print(players[0]["inventory"][1])

players[1]["hp"] -= 30
players[0]["inventory"].append("карта")
print(players[1]["hp"])
print(players[0]["inventory"])

station = {
    "Альфа": {"position": (10, 25), "fuel": 60},
    "Бета": {"position": (30, 40), "fuel": 90}
}
print(station["Бета"]["position"][0])
station["Альфа"]["fuel"] += 20
print(station["Альфа"]["fuel"])

skills = [{"прыжок", "бег"}, {"бег", "щит"}]
skills[0].add("магия")
print("магия" in skills[0])
print(sorted(skills[0] & skills[1]))

for skill in sorted(skills[0]):
    print(skill)

heroes = {"Маг": {"огонь", "щит"}, "Рыцарь": {"меч", "щит"}}
heroes["Маг"].add("лёд")
print(sorted(heroes["Маг"] ^ heroes["Рыцарь"]))

# Этот пример специально вызывает TypeError:
# teams = {{"Аня", "Боря"}, {"Вера", "Дима"}}

team1 = frozenset(["Аня", "Боря"])
team2 = frozenset(["Вера", "Дима"])
teams = {team1, team2}
teams.add(frozenset(["Боря", "Аня"]))
print(len(teams))
print(team1 in teams)

for team in teams:
    print(sorted(team))
