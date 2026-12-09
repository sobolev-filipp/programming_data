# Урок 3.4. Запускай из папки с trips.csv.
import numpy as np  # Массивы для постоянного прогноза и графиков.
import pandas as pd  # Чтение CSV и отчёты.
import matplotlib.pyplot as plt  # Рисунки с подписями.
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, ConfusionMatrixDisplay)

# В Colab загрузи trips.csv через «Файлы»; локально положи рядом с ноутбуком.
trips = pd.read_csv("trips.csv")
print(trips.head().to_string(index=False))
print("Размер исходной таблицы:", trips.shape)


# Исторические минуты превращаем в известные ответы: 1 только при >30.
y = (trips["duration_min"] > 30).astype(int)
# Фактических минут среди признаков нет: до поездки они неизвестны.
X = trips[["distance_km", "weather", "rush_hour"]].copy()
# Допустимые слова заданы условиями до разделения, а не изучены по test.
X["weather"] = pd.Categorical(X["weather"], categories=["rain", "snow", "sun"])
encoded = pd.get_dummies(X, columns=["weather"], dtype=int)
print("Первые ответы:", y.head().to_list())
print("Количество ответов каждого класса:")
print(y.value_counts().sort_index())
print("Числовые признаки:")
print(encoded.head().to_string(index=False))


# Передаём все признаки и все соответствующие ответы вместе.
# Вторая часть получит 20% строк текущего входа — это наш будущий test.
X_pool, X_test, y_pool, y_test = train_test_split(
    encoded,          # 150 строк числовых признаков.
    y,                # 150 известных меток в том же порядке.
    test_size=0.2,    # 30 во вторую часть, 120 в первую.
    random_state=42,  # Фиксируем случайный выбор для повторения опыта.
    stratify=y       # Сохраняем примерно ту же долю классов 0/1.
)
print("Признаки pool:", X_pool.shape, "ответы pool:", len(y_pool))
print("Признаки test:", X_test.shape, "ответы test:", len(y_test))


# Разделяем только временный запас; отложенный test не трогаем.
X_train, X_val, y_train, y_val = train_test_split(
    X_pool,           # 120 строк признаков, оставшихся после первого вызова.
    y_pool,           # Их 120 правильных ответов.
    test_size=0.25,   # Вторая часть: 25% от 120 = 30 поездок для val.
    random_state=42,  # Повторяемый случайный выбор внутри pool.
    stratify=y_pool   # Используем метки именно текущего входа.
)
print("Train:", X_train.shape, "ответов:", len(y_train))
print("Val:", X_val.shape, "ответов:", len(y_val))
print("Test остался:", X_test.shape, "ответов:", len(y_test))


# Каждая тройка содержит название, признаки и ответы ОДНОЙ части.
for name, data, answers in [("Train", X_train, y_train),
                            ("Val", X_val, y_val),
                            ("Test", X_test, y_test)]:
    print(name, data.shape, "ответов:", len(answers))
    print(answers.value_counts().sort_index().to_dict())


model = LogisticRegression(max_iter=1000, solver="lbfgs", C=1.0)
model.fit(X_train, y_train)  # Только учебные признаки и известные классы.
print("Классы в порядке модели:", model.classes_)
print("Форма массива весов:", model.coef_.shape)
print("Смещение:", model.intercept_)


# Вероятности идут по классам в порядке, который хранит обученная модель.
print("Порядок классов:", model.classes_)
# Превращаем массив классов в обычный список и ищем позицию метки 1.
class_one_column = list(model.classes_).index(1)
print("Номер столбца для долгой поездки:", class_one_column)


# На вход идут только признаки 30 поездок: правильные ответы не подсказываем.
val_probabilities = model.predict_proba(X_val)
print("Форма массива:", val_probabilities.shape)
print("Первые пять пар вероятностей:")
print(val_probabilities[:5])


# До запятой указываем строки, после запятой — столбец.
# Двоеточие означает ВСЕ строки; class_one_column содержит позицию класса 1.
val_p_long = val_probabilities[:, class_one_column]
print("Число вероятностей долгой поездки:", len(val_p_long))
print("Первые пять:", val_p_long[:5])


# Столбцы отчёта создаём из значений в одном и том же порядке поездок.
val_preview = pd.DataFrame({
    "Известный класс": y_val.to_numpy(),
    "Вероятность долгой": val_p_long
})
print(val_preview.head().to_string(index=False))


threshold_demo = 0.5  # Пока проверяем одно правило, ещё не выбираем лучшее.
# Сравнение даст массив логических значений по всем поездкам сразу.
val_labels_demo = (val_p_long >= threshold_demo).astype(int)
print("Первые вероятности:", val_p_long[:5])
print("Ответы после порога:", val_labels_demo[:5])


# Новый столбец содержит метку модели для каждой строки отчёта.
val_preview["Ответ при 0.5"] = val_labels_demo
print(val_preview.head().to_string(index=False))
# Первый аргумент — правильные метки; второй — наши ответы после порога.
print("Матрица на val при 0.5:")
print(confusion_matrix(y_val, val_labels_demo, labels=[0, 1]))


# Эти варианты определяем до просмотра итоговой проверки.
thresholds = [0.3, 0.5, 0.7]
rows = []  # Пока пустой список: сюда добавим одну строку отчёта на порог.


for threshold in thresholds:
    # В каждом круге другие только порог и полученные по нему ответы.
    labels = (val_p_long >= threshold).astype(int)
    # Один словарь описывает один опыт с текущим порогом.
    rows.append({
        "Порог": threshold,
        "Accuracy": accuracy_score(y_val, labels),
        "Precision": precision_score(y_val, labels, pos_label=1, zero_division=0),
        "Recall": recall_score(y_val, labels, pos_label=1, zero_division=0),
        "F1": f1_score(y_val, labels, pos_label=1, zero_division=0)
    })
    print("Проверили порог:", threshold, "предупреждений:", labels.sum())


# Каждый словарь списка rows станет строкой с одинаковыми столбцами.
val_metrics = pd.DataFrame(rows)
print(val_metrics.to_string(index=False))


# Выбираем столбец F1, а затем индекс первой строки с его максимумом.
best_row = val_metrics["F1"].idxmax()
print("Индекс выбранной строки:", best_row)
# Из этой строки берём именно Порог, а не значение самой F1.
best_threshold = float(val_metrics.loc[best_row, "Порог"])
print("Выбран порог:", best_threshold)


plt.figure(figsize=(8, 4))
for metric in ["Precision", "Recall", "F1"]:
    plt.plot(val_metrics["Порог"], val_metrics[metric], marker="o", label=metric)
plt.xlabel("Порог вероятности")
plt.ylabel("Значение метрики на val")
plt.ylim(0, 1.05)
plt.title("Меняем порог, сохраняя модель")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


test_p_long = model.predict_proba(X_test)[:, class_one_column]
test_labels = (test_p_long >= best_threshold).astype(int)
report = pd.DataFrame({"Истина": y_test.to_numpy(),
                       "Вероятность": test_p_long, "Ответ": test_labels})
report["Верно"] = report["Истина"] == report["Ответ"]
print(report.head().to_string(index=False))
print("Несовпадения:")
print(report[~report["Верно"]].to_string(index=False))
test_metrics = {
    "Accuracy": accuracy_score(y_test, test_labels),
    "Precision": precision_score(y_test, test_labels, pos_label=1, zero_division=0),
    "Recall": recall_score(y_test, test_labels, pos_label=1, zero_division=0),
    "F1": f1_score(y_test, test_labels, pos_label=1, zero_division=0)
}
print(pd.Series(test_metrics, name="Test"))


cm = confusion_matrix(y_test, test_labels, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()  # Разворачиваем по строкам: TN, FP, FN, TP.
print("TN:", tn, "FP:", fp, "FN:", fn, "TP:", tp)
fig, ax = plt.subplots(figsize=(6, 5))
ConfusionMatrixDisplay(cm, display_labels=["Не дольше", "Дольше"]).plot(
    ax=ax, cmap="Blues", colorbar=False)
ax.set_xlabel("Ответ модели")
ax.set_ylabel("Истинный класс")
ax.set_title("Test: четыре исхода решения")
plt.tight_layout()
plt.show()
# Ориентир задаём по train, не по распределению test.
majority_class = int(y_train.mode().iloc[0])
constant_labels = np.full(len(y_test), majority_class)
print("Постоянный учебный класс:", majority_class)
print("Его accuracy:", accuracy_score(y_test, constant_labels))
print("Его recall класса 1:", recall_score(y_test, constant_labels, pos_label=1, zero_division=0))
