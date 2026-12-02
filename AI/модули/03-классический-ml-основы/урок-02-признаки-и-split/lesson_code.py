# Полный учебный пример. Файл trips.csv положите рядом.
# Это код урока, а не решения домашних заданий.
# Подключаем Pandas: будем читать CSV и выбирать столбцы таблиц.
import pandas as pd  # Таблицы и обработка столбцов.
# Подключаем рисование; команды plt изменяют текущую картинку.
import matplotlib.pyplot as plt  # Графики результатов.
# Функция разделит признаки и ответы, сохранив соответствие строк.
from sklearn.model_selection import train_test_split
# Берём класс нужной модели; импорт пока ничего не обучает.
from sklearn.linear_model import LogisticRegression
# Функции проверят прогнозы; они не меняют обученную модель.
from sklearn.metrics import accuracy_score

# Положи trips.csv в папку ноутбука; в Colab загрузи его через панель «Файлы».
# Загружаем историю. Файл trips.csv должен лежать в текущей папке ноутбука.
trips = pd.read_csv("trips.csv")
print(trips.head().to_string(index=False))
print("Размер таблицы:", trips.shape)


# Модель будет выбирать класс: 0 — не дольше 30 минут, 1 — дольше.
# Известные минуты переводим в классы: 1 только при длительности больше 30.
y = (trips["duration_min"] > 30).astype(int)
# Для прогноза используем только сведения, известные перед отправлением.
# Выбираем известные до поездки сведения, копия сохранит исходный CSV без изменений.
X = trips[["distance_km", "weather", "rush_hour"]].copy()
print("Известные ответы:")
print(y.value_counts().sort_index())


# Список погодных категорий задан условиями учебной задачи заранее.
weather_types = ["rain", "snow", "sun"]
# Задаём заранее известные варианты погоды, чтобы набор флагов был согласован.
X["weather"] = pd.Categorical(X["weather"], categories=weather_types)
# Создаём новую таблицу: вместо weather будут три числовых флага.
# Возвращаем новую числовую таблицу: только погода заменяется флажками.
encoded = pd.get_dummies(X, columns=["weather"], dtype=int)
print(X.head().to_string(index=False))  # Что было.
print(encoded.head().to_string(index=False))  # Что стало.
print("Признаки после кодирования:")
print(encoded.head().to_string(index=False))
print("Столбцы:", list(encoded.columns))


# Используем train/val/test = 60% / 20% / 20% (90 / 30 / 30 поездок).
# Сначала test: 20% всех поездок; остаток pool будет разделён ещё раз.
# Откладываем 20% для test. Остаток pool не содержит эти строки.
X_pool, X_test, y_pool, y_test = train_test_split(
    encoded, y, test_size=0.2, random_state=42, stratify=y)
# 25% от оставшихся 120 — это 30 для val, остальные 90 для train.
# Делим только остаток: 25% от 120 дают 30 val и 90 train.
X_train, X_val, y_train, y_val = train_test_split(
    # Откладываем 20% для test. Остаток pool не содержит эти строки.
    X_pool, y_pool, test_size=0.25, random_state=42, stratify=y_pool)
print("Train:", X_train.shape, "ответов:", len(y_train))
print("Val:", X_val.shape, "ответов:", len(y_val))
print("Test:", X_test.shape, "ответов:", len(y_test))
print("Train:", X_train.shape, len(y_train))
print("Val:", X_val.shape, len(y_val))
print("Test:", X_test.shape, len(y_test))


# Сначала смотрим количества: это поможет понять происхождение долей.
print("Весь набор:")
print(y.value_counts().sort_index())
print("Тестовая часть:")
print(y_test.value_counts().sort_index())


# normalize=True делит частоту класса на размер соответствующей группы.
shares = pd.DataFrame({
    "Все поездки": y.value_counts(normalize=True),
    "Test": y_test.value_counts(normalize=True)
}).sort_index()
# После сортировки индекс идёт как 0, 1: подписи назначаем в том же порядке.
shares.index = ["Не дольше 30 мин", "Дольше 30 мин"]
print(shares)


# Каждая строка shares — класс; каждая колонка — отдельный цвет в легенде.
shares.plot.bar(figsize=(8, 4), ylim=(0, 1), rot=0)
plt.ylabel("Доля поездок")
plt.title("Состав исходного набора и test")
plt.tight_layout()  # Подбираем отступы, чтобы подписи не обрезались.
# Показываем готовый рисунок; данные и модель от этого не меняются.
plt.show()


# Задаём имена сравниваемых вариантов и их входные столбцы.
feature_sets = {
    "Только расстояние": ["distance_km"],
    "Все признаки": list(encoded.columns)
}
# Словарь сохранит обученные объекты по названиям вариантов.
models = {}  # Сохраним обученные объекты.
# Словарь сохранит доли верных ответов для выбора классификатора.
val_scores = {}  # Сохраним оценки для выбора.
# Повторяем одинаковые действия для каждого набора признаков.
for name, columns in feature_sets.items():
    # У каждого варианта собственный новый объект и собственные веса.
    candidate = LogisticRegression(max_iter=1000)  # Новый объект для варианта.
    # Подбираем параметры только по учебным строкам и соответствующим ответам.
    candidate.fit(X_train[columns], y_train)  # Подбираем веса только на train.
    # Проверяем готовые параметры на val с теми же столбцами, что при fit.
    val_pred = candidate.predict(X_val[columns])  # Готовые веса применяем к val.
    # Словарь сохранит обученные объекты по названиям вариантов.
    models[name] = candidate
    # Словарь сохранит доли верных ответов для выбора классификатора.
    val_scores[name] = accuracy_score(y_val, val_pred)
print(pd.Series(val_scores, name="Accuracy на val"))
# При равенстве заранее выбираем первый вариант: только расстояние.
# Для accuracy большая доля лучше: выбираем имя по значению из словаря.
best_name = max(val_scores, key=val_scores.get)
print("Выбрали:", best_name)


# Достаём обученный объект, а не создаём новую необученную модель.
best_model = models[best_name]  # Достаём уже обученный объект.
# Запоминаем вход выбранной модели, чтобы не поменять смысл столбцов.
best_columns = feature_sets[best_name]  # Его набор входных признаков.
# Только после выбора получаем прогнозы ранее отложенных объектов.
test_pred = best_model.predict(X_test[best_columns])
# Соединяем известные ответы и прогнозы по порядку строк.
report = pd.DataFrame({
    "Правильный ответ": y_test.to_numpy(),
    "Прогноз": test_pred
})
report["Верно"] = report["Правильный ответ"] == report["Прогноз"]
print(report.head().to_string(index=False))
print("Ошибки:")
print(report[~report["Верно"]].to_string(index=False))
print(f"Accuracy на test: {accuracy_score(y_test, test_pred):.2%}")
