# Урок 3.5. Новый ноутбук; routes.csv лежит в той же папке.
# %% 1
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
# %% 2
y = routes["choose_bus"].copy()  # 1 — автобус, 0 — велосипед; метки уже заданы в карточках.
X = routes[["distance_km", "weather", "heavy_bag"]].copy()
# Список возможной погоды задан заранее; статистики по test не изучаем.
X["weather"] = pd.Categorical(X["weather"], categories=["rain", "snow", "sun"])
encoded = pd.get_dummies(X, columns=["weather"], dtype=int)
print("Числовые признаки:")
print(encoded.head().to_string(index=False))
print("Известные классы:", y.value_counts().sort_index().to_dict())
# %% 3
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
# %% 4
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
# %% 5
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
# %% 6
k_values = [1, 3, 5, 9, 15]  # Заранее заданные кандидаты; при ничьей первый в списке.
models = {}  # Модели храним отдельно от таблицы их оценок.
rows = []
for k in k_values:
    candidate = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean")
    candidate.fit(X_train_scaled, y_train)  # Сохраняет учебные признаки и метки.
    train_pred = candidate.predict(X_train_scaled)  # Вопросы по собственным примерам.
    val_pred = candidate.predict(X_val_scaled)      # Другие объекты для выбора k.
    models[k] = candidate
    rows.append({"k": k,
                 "F1 train": f1_score(y_train, train_pred, zero_division=0),
                 "F1 val": f1_score(y_val, val_pred, zero_division=0)})
k_results = pd.DataFrame(rows)
print(k_results.to_string(index=False))
best_row = k_results["F1 val"].idxmax()  # Индекс первой строки с максимальной F1 val.
best_k = int(k_results.loc[best_row, "k"])  # Читаем k, не саму F1 и не индекс строки.
best_model = models[best_k]  # Уже обученная модель; не создаём новый пустой объект.
print("Выбрали k:", best_k)
# %% 7
plt.figure(figsize=(8, 4))
plt.plot(k_results["k"], k_results["F1 train"], marker="o", label="Train: знакомые примеры")
plt.plot(k_results["k"], k_results["F1 val"], marker="o", label="Val: выбор числа соседей")
plt.xticks(k_values)
plt.ylim(0, 1.05)
plt.xlabel("Число соседей k")
plt.ylabel("F1 класса класса «автобус»")
plt.title("Одна подготовка и разные k")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
# %% 8
# Для разбора берём ПЕРВУЮ val-поездку; истинный класс не подсказываем поиску.
query_scaled = X_val_scaled[:1]  # Форма (1,5), не одиночная строка формы (5,).
distances, positions = best_model.kneighbors(query_scaled, return_distance=True)
print("Запрос в исходных единицах:")
print(X_val.iloc[[0]].to_string(index=False))
print("Позиции соседей внутри train:", positions[0])
# kneighbors возвращает позиции, а не исходные индексы Pandas.
neighbor_rows = X_train.iloc[positions[0]].copy()
neighbor_rows["Известный класс"] = y_train.iloc[positions[0]].to_numpy()
neighbor_rows["Расстояние"] = distances[0]  # После StandardScaler, не километры.
print(neighbor_rows.to_string())
print("Голоса:", neighbor_rows["Известный класс"].value_counts().sort_index().to_dict())
print("Ответ KNN:", best_model.predict(query_scaled))
print("Известный класс запроса для проверки:", int(y_val.iloc[0]))
# %% 9
plt.figure(figsize=(8, 4))
plt.bar(np.arange(1, best_k + 1), distances[0], color="#4f46e5")
plt.xticks(np.arange(1, best_k + 1))
plt.xlabel("Место соседа по близости")
plt.ylabel("Расстояние в преобразованных признаках")
plt.title("Соседи первой val-поездки")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
# %% 10
# Порог вероятности сегодня не подбираем: predict использует голоса соседей.
# Только теперь применяем ту же подготовку и выбранный k к test.
X_test_scaled = scaler.transform(X_test)
test_pred = best_model.predict(X_test_scaled)
report = pd.DataFrame({"Истина": y_test.to_numpy(), "Ответ KNN": test_pred})
report["Верно"] = report["Истина"] == report["Ответ KNN"]
print(report.head().to_string(index=False))
print("Ошибки:")
print(report[~report["Верно"]].to_string(index=False))
test_metrics = {
    "Accuracy": accuracy_score(y_test, test_pred),
    "Precision": precision_score(y_test, test_pred, pos_label=1, zero_division=0),
    "Recall": recall_score(y_test, test_pred, pos_label=1, zero_division=0),
    "F1": f1_score(y_test, test_pred, pos_label=1, zero_division=0)
}
print(pd.Series(test_metrics, name="Test"))
# %% 11
cm = confusion_matrix(y_test, test_pred, labels=[0, 1])
print("Матрица test:")
print(cm)
fig, ax = plt.subplots(figsize=(6, 5))
ConfusionMatrixDisplay(cm, display_labels=["Велосипед", "Автобус"]).plot(
    ax=ax, cmap="Blues", colorbar=False)
ax.set_xlabel("Ответ KNN")
ax.set_ylabel("Истинный класс")
ax.set_title("Итоговая проверка выбранного k")
plt.tight_layout()
plt.show()
# Класс-ориентир определён по train, затем повторяется на все test-строки.
majority_class = int(y_train.mode().iloc[0])
baseline_pred = np.full(len(y_test), majority_class)
print("F1 постоянного учебного класса:", f1_score(y_test, baseline_pred, zero_division=0))
