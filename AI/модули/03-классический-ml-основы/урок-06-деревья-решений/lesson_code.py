# Урок 3.6. Полный учебный опыт. Данные club.csv положи рядом.

import numpy as np  # Массивы и постоянный ответ для простого ориентира.
import pandas as pd  # Таблицы карточек, оценок и ошибок.
import matplotlib.pyplot as plt  # Рисунки дерева и графики результатов.
from sklearn.model_selection import train_test_split  # Делим признаки и ответы вместе.
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text  # Дерево и два вида его записи.
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score  # Проверка меток.
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay  # Таблица ошибок и её рисунок.
# Читаем локальный CSV с заголовками столбцов; получаем DataFrame.
club = pd.read_csv("club.csv")
# Показываем первые восемь карточек без служебного индекса слева.
print(club.head(8).to_string(index=False))
# shape сообщает число строк и столбцов, а не значения признаков.
print("Размер таблицы:", club.shape)
# Считаем известные классы; сортируем по метке 0, затем 1.
print("Выборы команд:\n", club["choose_quest"].value_counts().sort_index())

# Явно задаём три допустимых входа и их порядок.
feature_cols = ["free_min", "players", "likes_puzzles"]
# Двойные скобки через список выбирают таблицу трёх столбцов.
X = club[feature_cols].copy()
# Отдельный столбец содержит метку той же строки: 0 — настолка, 1 — квест.
y = club["choose_quest"].copy()
# Показываем вход и ответ раздельно, не теряя порядок первых строк.
print("Признаки:\n", X.head(5).to_string(index=False))
print("Ответы:", y.head(5).tolist())
print("Формы:", X.shape, y.shape)

# Из пары X/y получаем две согласованные пары: запас и итоговую проверку.
X_pool, X_test, y_pool, y_test = train_test_split(
    X, y,                # Признаки и ответы одних и тех же 150 строк.
    test_size=0.2,       # Во ВТОРУЮ часть отдаём 20% текущего входа: 30 карточек.
    random_state=42,     # Фиксируем воспроизводимый вариант перемешивания.
    stratify=y,          # По меткам исходных 150 строк сохраняем близкие доли классов.
)
# Пока смотрим только размеры: test не используем для выбора глубины.
print("Pool:", X_pool.shape, y_pool.shape)
print("Test:", X_test.shape, y_test.shape)

# Разделяем только pool; теперь вторая часть будет пробной проверкой val.
X_train, X_val, y_train, y_val = train_test_split(
    X_pool, y_pool,       # Согласованные признаки и метки 120 оставшихся карточек.
    test_size=0.25,       # Во вторую часть берём 25% от 120, то есть 30.
    random_state=42,      # Делаем повторяемым и это разделение.
    stratify=y_pool,      # Состав классов берём у текущего входа, а не у всех 150.
)
# Печатаем три пары размеров, чтобы проверить, что split действительно выполнен.
print("Train:", X_train.shape, y_train.shape)
print("Val:", X_val.shape, y_val.shape)
print("Test:", X_test.shape, y_test.shape)

# Создаём классификатор с ограничением глубины 2.
first_tree = DecisionTreeClassifier(max_depth=2, criterion="gini", random_state=42)
# Строим вопросы и ответы листьев по 90 учебным карточкам.
first_tree.fit(X_train, y_train)
# Получаем 30 прогнозов для других карточек пробной проверки.
first_val_pred = first_tree.predict(X_val)
# Считаем F1 класса 1 — квест, сравнивая метки в одинаковом порядке.
first_val_f1 = f1_score(y_val, first_val_pred, pos_label=1, zero_division=0)
# Смотрим размер дерева и несколько ответов до одной общей оценки.
print("Глубина:", first_tree.get_depth(), "листьев:", first_tree.get_n_leaves())
print("Первые прогнозы:", first_val_pred[:5])
print("Настоящие метки:", y_val.iloc[:5].tolist())
print("F1 val:", round(first_val_f1, 3))

# None — без ограничения глубины; порядок понадобится при одинаковой F1.
depth_candidates = [1, 2, 3, 4, 6, None]
# Сюда добавим строки с числами, которые позже превратим в таблицу.
depth_rows = []
# В этом словаре имя варианта будет связано с обученным объектом.
depth_models = {}

# Перебираем ограничения в заранее записанном порядке.
for depth in depth_candidates:
    # Делаем текстовую подпись, пригодную для словаря и графика.
    name = "без лимита" if depth is None else str(depth)
    # У каждого кандидата отдельный объект; меняется только max_depth.
    candidate_tree = DecisionTreeClassifier(max_depth=depth, criterion="gini", random_state=42)
    # Вопросы строятся только по учебным строкам, не по val.
    candidate_tree.fit(X_train, y_train)
    # Два разных набора признаков дают два массива прогнозов.
    train_pred = candidate_tree.predict(X_train)
    val_pred = candidate_tree.predict(X_val)
    # Считаем одну и ту же F1 на знакомых и отложенных примерах.
    train_f1 = f1_score(y_train, train_pred, pos_label=1, zero_division=0)
    val_f1 = f1_score(y_val, val_pred, pos_label=1, zero_division=0)
    # Записываем оценки и реальный размер дерева в одну строку отчёта.
    depth_rows.append({"вариант": name, "глубина": candidate_tree.get_depth(),
                       "листья": candidate_tree.get_n_leaves(),
                       "F1 train": train_f1, "F1 val": val_f1})
    # Сохраняем именно обученный объект, а не только его оценку.
    depth_models[name] = candidate_tree
# После завершения всех шести проходов собираем таблицу чисел.
depth_scores = pd.DataFrame(depth_rows)
# round меняет вид копии таблицы для печати; выбор будет по исходным оценкам.
print(depth_scores.round(3).to_string(index=False))

# idxmax возвращает индекс первой строки с максимальной F1 val.
best_row_index = depth_scores["F1 val"].idxmax()
# loc читает ячейку: строка по индексу, столбец по названию.
best_name = depth_scores.loc[best_row_index, "вариант"]
# По подписи берём обученную модель из словаря.
best_tree = depth_models[best_name]
print("Выбранный вариант:", best_name)
print("Его глубина:", best_tree.get_depth())

# Создаём поле рисунка шириной 9 и высотой 4 дюйма.
fig, ax = plt.subplots(figsize=(9, 4))
# Каждая строковая подпись кандидата получает своё место на оси X.
ax.plot(depth_scores["вариант"], depth_scores["F1 train"], marker="o", label="train")
# На тех же местах рисуем оценки пробной проверки.
ax.plot(depth_scores["вариант"], depth_scores["F1 val"], marker="s", label="val")
# Подписи объясняют настройку и смысл измеряемого числа.
ax.set_xlabel("Ограничение глубины max_depth")
ax.set_ylabel("F1 класса «квест»")
ax.set_title("Усложнение дерева: train и val")
# F1 — доля в пределах 0..1; оставляем верхний запас для маркеров.
ax.set_ylim(0, 1.05)
# Подписи label становятся легендой, сетка помогает считывать оценки.
ax.legend()
ax.grid(alpha=0.25)
# Размещаем подписи внутри поля и показываем готовый рисунок.
fig.tight_layout()
plt.show()

# Преобразуем построенное дерево в строку с именами трёх входов.
learned_rules = export_text(best_tree, feature_names=feature_cols, decimals=2)
# print показывает вопросы; экспорт ничего не переобучает.
print(learned_rules)

# Большое поле нужно, чтобы восемь листьев не слились в нечитаемые подписи.
fig, ax = plt.subplots(figsize=(16, 8))
# Рисуем уже обученную модель; все флажки здесь относятся к отображению.
plot_tree(best_tree, feature_names=feature_cols,
          class_names=["настолка", "квест"],
          filled=True, rounded=True, node_ids=True,
          impurity=True, proportion=False, precision=2, fontsize=9, ax=ax)
# Название поясняет, какое дерево выбрано по val.
ax.set_title("Выбранное дерево: max_depth=3, классы 0/1")
fig.tight_layout()
plt.show()

# Названия, порядок столбцов и единицы совпадают с X_train.
new_team = pd.DataFrame({"free_min": [40], "players": [3], "likes_puzzles": [1]})
# Получаем массив из одной метки и показываем его вместе с запросом.
new_team_pred = best_tree.predict(new_team)
print(new_team.to_string(index=False))
print("Ответ:", new_team_pred)

# Возвращает отметки посещённых узлов: строка запроса и столбцы узлов дерева.
path_marks = best_tree.decision_path(new_team)
# Для одного запроса indices перечисляет позиции ненулевых отметок — посещённые узлы.
visited_nodes = path_marks.indices
# apply возвращает по номеру конечного листа на каждый запрос; [0] берёт первый.
leaf_number = best_tree.apply(new_team)[0]
print("Посещённые узлы:", visited_nodes)
print("Конечный лист:", leaf_number)

# Независимые копии не меняют исходные учебные карточки и запрос.
train_seconds = X_train.copy()
team_seconds = new_team.copy()
# Переводим один и тот же признак в секунды в обоих входах.
train_seconds["free_min"] = train_seconds["free_min"] * 60
team_seconds["free_min"] = team_seconds["free_min"] * 60
# Имя столбца сохраняем только для этого сравнения; теперь его числа — секунды.
seconds_tree = DecisionTreeClassifier(max_depth=3, criterion="gini", random_state=42)
# Заново учим отдельное дерево на соответствующим образом переведённом train.
seconds_tree.fit(train_seconds, y_train)
# Сравниваем два ответа на одну и ту же команду в двух правильных записях.
seconds_pred = seconds_tree.predict(team_seconds)
print("Минуты:", new_team_pred, "секунды:", seconds_pred)
print("Совпали:", np.array_equal(new_team_pred, seconds_pred))

# Числа идут в том же порядке, что три входных столбца.
importance = pd.Series(best_tree.feature_importances_, index=feature_cols)
# Сортировка по возрастанию удобна для горизонтальных столбиков.
importance = importance.sort_values()
print("Важности:\n", importance.round(3))
# Сумма показывает нормировку, а не общую точность.
print("Сумма:", importance.sum())
# На рисунке названия признаков лежат на вертикальной оси.
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(importance.index, importance.values, color="#4f46e5")
ax.set_xlabel("Вклад в снижение Gini в этом дереве")
ax.set_ylabel("Признак")
ax.set_title("На какие входы опиралось выбранное дерево")
ax.set_xlim(0, 1)
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
plt.show()

# Признаки уже числовые, единицы исходные: сразу передаём выбранному дереву.
test_pred = best_tree.predict(X_test)
# Собираем отчёт; индексы сохраняют соответствие меток и признаков.
test_report = X_test.copy()
test_report["истина"] = y_test
test_report["прогноз"] = test_pred
# Сравнение двух столбцов возвращает по True/False для каждой строки.
wrong_rows = test_report["истина"] != test_report["прогноз"]
# Показываем небольшой отчёт и отдельно все несовпадения.
print(test_report.head(8).to_string(index=False))
print("Ошибки:\n", test_report[wrong_rows].to_string(index=False))
# Каждая метрика проверяет одну и ту же пару массивов.
print("Accuracy:", round(accuracy_score(y_test, test_pred), 3))
print("Precision:", round(precision_score(y_test, test_pred, pos_label=1, zero_division=0), 3))
print("Recall:", round(recall_score(y_test, test_pred, pos_label=1, zero_division=0), 3))
print("F1:", round(f1_score(y_test, test_pred, pos_label=1, zero_division=0), 3))

# Строки матрицы — истина, столбцы — прогноз; порядок классов задаём явно.
test_cm = confusion_matrix(y_test, test_pred, labels=[0, 1])
print(test_cm)
# Display связывает числа с понятными названиями классов.
cm_view = ConfusionMatrixDisplay(test_cm, display_labels=["настолка", "квест"])
fig, ax = plt.subplots(figsize=(6, 5))
# Рисуем целые количества; отдельная цветовая шкала здесь не обязательна.
cm_view.plot(ax=ax, cmap="Blues", values_format="d", colorbar=False)
ax.set_title("Итоговая проверка: 30 команд")
ax.set_xlabel("Ответ модели")
ax.set_ylabel("Настоящий выбор")
fig.tight_layout()
plt.show()

# mode возвращает наиболее частые метки учебных ответов; берём первую.
common_class = y_train.mode().iloc[0]
# len(y_test) даёт только нужное число ответов, сами test-метки в выбор класса не входят.
baseline_pred = np.full(len(y_test), common_class)
# Сравниваем заранее понятный ориентир и выбранную модель на одном test.
baseline_f1 = f1_score(y_test, baseline_pred, pos_label=1, zero_division=0)
print("Постоянный класс из train:", common_class)
print("F1 простого ориентира:", round(baseline_f1, 3))
print("F1 выбранного дерева:", round(f1_score(y_test, test_pred, pos_label=1, zero_division=0), 3))
