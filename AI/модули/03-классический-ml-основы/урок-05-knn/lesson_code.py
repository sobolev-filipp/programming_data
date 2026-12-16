import numpy as np  # Массивы координат и постоянный ответ для ориентира.
import pandas as pd  # Данные и отчёты.
import matplotlib.pyplot as plt  # Графики с подписями.
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

routes = pd.read_csv("routes.csv")  # Все 150 искусственных карточек с учебными советами.
print(routes.head().to_string(index=False))
print("Строк и столбцов:", routes.shape)


y = routes["choose_bus"].copy()  # 1 — автобус, 0 — велосипед; метки уже заданы в карточках.
X = routes[["distance_km", "weather", "heavy_bag"]].copy()
# Список возможной погоды задан заранее; статистики по test не изучаем.
X["weather"] = pd.Categorical(X["weather"], categories=["rain", "snow", "sun"])
encoded = pd.get_dummies(X, columns=["weather"], dtype=int)
print("Числовые признаки:")
print(encoded.head().to_string(index=False))
print("Известные классы:", y.value_counts().sort_index().to_dict())


# Первая X, вторая X, первая y, вторая y — порядок возврата split.
X_pool, X_test, y_pool, y_test = train_test_split(
    encoded, y, test_size=0.2, random_state=42, stratify=y)
print("Pool:", X_pool.shape, "Test:", X_test.shape)
# Во второй вызов test не передаём. 30/120=0.25, не 0.2.
X_train, X_val, y_train, y_val = train_test_split(
    X_pool, y_pool, test_size=0.25, random_state=42, stratify=y_pool)
for name, features, labels in [("Train", X_train, y_train),
                                ("Val", X_val, y_val), ("Test", X_test, y_test)]:
    print(name, features.shape, "ответов:", len(labels))


# Два scalеr-действия: сначала изучить масштабы TRAIN, затем преобразовать данные.
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)  # Те же средние и масштабы, без нового fit.
scaling_info = pd.DataFrame({"Признак": X_train.columns,
                             "Среднее train": scaler.mean_, "Масштаб train": scaler.scale_})
print(scaling_info.to_string(index=False))
print("До:")
print(X_train.head(3).to_string(index=False))
print("После:")
print(pd.DataFrame(X_train_scaled, columns=X_train.columns).head(3).to_string(index=False))


# Настройки одинаковы: каждый сосед даёт один голос, расстояние — евклидово.
raw_model = KNeighborsClassifier(n_neighbors=5, weights="uniform", metric="euclidean")
raw_model.fit(X_train, y_train)
scaled_model = KNeighborsClassifier(n_neighbors=5, weights="uniform", metric="euclidean")
scaled_model.fit(X_train_scaled, y_train)
raw_val_pred = raw_model.predict(X_val)
scaled_val_pred = scaled_model.predict(X_val_scaled)
scale_comparison = pd.DataFrame({"Вход": ["Исходные числа", "StandardScaler"],
    "F1 на val": [f1_score(y_val, raw_val_pred, zero_division=0),
                   f1_score(y_val, scaled_val_pred, zero_division=0)]})
print(scale_comparison.to_string(index=False))
# Это иллюстрация влияния масштаба, а не выбор подготовки по test.
# В основном опыте масштабирование задано заранее, далее подбираем только k.


# Заранее задаём только те числа соседей, которые будем сравнивать.
k_values = [1, 3, 5, 9, 15]  # Заранее заданные кандидаты; при ничьей первый в списке.
# По ключу k потом найдём соответствующий обученный объект.
models = {}  # Модели храним отдельно от таблицы их оценок.
# Здесь будут словари строк оценок, не сами модели.
rows = []


# Все строки с отступом повторятся для каждого значения k.
for k in k_values:
    # Создаём новый объект для текущего числа соседей с общими правилами расстояния и голосов.
    candidate = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean")
    # Сохраняем только train-карточки и их известные выборы.
    candidate.fit(X_train_scaled, y_train)  # Сохраняет учебные признаки и метки.
    # Получаем метки знакомых примеров; эта оценка не выбирает победителя.
    train_pred = candidate.predict(X_train_scaled)  # Вопросы по собственным примерам.
    # Для выбора просим ответы на других карточках, не подсказывая y_val.
    val_pred = candidate.predict(X_val_scaled)      # Другие объекты для выбора k.
    # Сохраняем объект: следующий круг не должен его потерять.
    models[k] = candidate
    # Одна строка будущей таблицы: текущий k и результаты двух проверок.
    rows.append({"k": k,
                 "F1 train": f1_score(y_train, train_pred, zero_division=0),
                 "F1 val": f1_score(y_val, val_pred, zero_division=0)})


# Превращаем накопленные словари в таблицу одинаковых столбцов.
k_results = pd.DataFrame(rows)
print(k_results.to_string(index=False))


# Ищем индекс первой строки максимальной F1 val, а не само k.
best_row = k_results["F1 val"].idxmax()  # Индекс первой строки с максимальной F1 val.
# По строке и имени столбца читаем целую настройку k.
best_k = int(k_results.loc[best_row, "k"])  # Читаем k, не саму F1 и не индекс строки.
# Берём готовый обученный объект из словаря.
best_model = models[best_k]  # Уже обученная модель; не создаём новый пустой объект.
print("Выбрали k:", best_k)


plt.figure(figsize=(8, 4))
plt.plot(k_results["k"], k_results["F1 train"], marker="o", label="Train: знакомые примеры")
plt.plot(k_results["k"], k_results["F1 val"], marker="o", label="Val: выбор числа соседей")


plt.xticks(k_values)
plt.ylim(0, 1.05)
plt.xlabel("Число соседей k")
plt.ylabel("F1 класса «автобус»")
plt.title("Одна подготовка и разные k")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# Для разбора берём ПЕРВУЮ val-поездку; истинный класс не подсказываем поиску.
# Срез сохраняет форму таблицы одного запроса: (1,5).
query_scaled = X_val_scaled[:1]  # Форма (1,5), не одиночная строка формы (5,).


# Метод вернёт сначала расстояния, затем позиции соседей в train.
distances, positions = best_model.kneighbors(query_scaled, return_distance=True)
print("Запрос в исходных единицах:")
print(X_val.iloc[[0]].to_string(index=False))
print("Позиции соседей внутри train:", positions[0])


# kneighbors возвращает позиции, а не исходные индексы Pandas.
# Берём найденные позиции, а не исходные метки индекса; копия защищает X_train.
neighbor_rows = X_train.iloc[positions[0]].copy()
# Теми же позициями выбираем ответы и добавляем их по порядку строк.
neighbor_rows["Известный класс"] = y_train.iloc[positions[0]].to_numpy()
# Расстояния относятся к тем же девяти соседям в той же последовательности.
neighbor_rows["Расстояние"] = distances[0]  # После StandardScaler, не километры.
print(neighbor_rows.to_string())


print("Голоса:", neighbor_rows["Известный класс"].value_counts().sort_index().to_dict())
print("Ответ KNN:", best_model.predict(query_scaled))
print("Известный класс запроса для проверки:", int(y_val.iloc[0]))


plt.figure(figsize=(8, 4))
plt.bar(np.arange(1, best_k + 1), distances[0], color="#4f46e5")
plt.xticks(np.arange(1, best_k + 1))
plt.xlabel("Место соседа по близости")
plt.ylabel("Расстояние в преобразованных признаках")
plt.title("Соседи первой val-поездки")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


# Порог вероятности сегодня не подбираем: predict использует голоса соседей.
# Только теперь применяем ту же подготовку и выбранный k к test.
# Применяем сохранённые средние/масштабы train без нового fit.
X_test_scaled = scaler.transform(X_test)
# Готовая модель возвращает 30 классов, не вероятности.
test_pred = best_model.predict(X_test_scaled)


# Ставим истину рядом с прогнозом по позиции, без прежних индексов Pandas.
report = pd.DataFrame({"Истина": y_test.to_numpy(), "Ответ KNN": test_pred})
# Попарное сравнение даёт логическую галочку для каждой карточки.
report["Верно"] = report["Истина"] == report["Ответ KNN"]
print(report.head().to_string(index=False))
print("Ошибки:")
print(report[~report["Верно"]].to_string(index=False))


# Функции сразу вычислят числа, а словарь сохранит их под названиями.
test_metrics = {
    "Accuracy": accuracy_score(y_test, test_pred),
    "Precision": precision_score(y_test, test_pred, pos_label=1, zero_division=0),
    "Recall": recall_score(y_test, test_pred, pos_label=1, zero_division=0),
    "F1": f1_score(y_test, test_pred, pos_label=1, zero_division=0)
}
print(pd.Series(test_metrics, name="Test"))


# Строки матрицы — истина, столбцы — прогноз; классы идут 0,1.
cm = confusion_matrix(y_test, test_pred, labels=[0, 1])
print("Матрица test:")
print(cm)


# Два результата: общий рисунок и область одного графика.
fig, ax = plt.subplots(figsize=(6, 5))
# Готовые количества рисуем в своей области; классы подпишем словами.
ConfusionMatrixDisplay(cm, display_labels=["Велосипед", "Автобус"]).plot(
    ax=ax, cmap="Blues", colorbar=False)
ax.set_xlabel("Ответ KNN")
ax.set_ylabel("Истинный класс")
ax.set_title("Итоговая проверка выбранного k")
plt.tight_layout()
plt.show()


# Класс-ориентир определён по train, затем повторяется на все test-строки.
# Только по train выбираем наиболее частый класс для простого правила.
majority_class = int(y_train.mode().iloc[0])
# Создаём столько одинаковых меток, сколько карточек проверяем.
baseline_pred = np.full(len(y_test), majority_class)
print("F1 постоянного учебного класса:", f1_score(y_test, baseline_pred, zero_division=0))
