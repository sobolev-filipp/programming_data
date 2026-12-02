# Полный учебный пример. Файл trips.csv положите рядом.
# Это код урока, а не решения домашних заданий.
# Подключаем NumPy: квадратный корень и массив одинаковых прогнозов.
import numpy as np  # Корень и массив постоянного прогноза.
# Подключаем Pandas: будем читать CSV и выбирать столбцы таблиц.
import pandas as pd  # Таблицы.
# Подключаем рисование; команды plt изменяют текущую картинку.
import matplotlib.pyplot as plt  # Графики.
# Берём класс нужной модели; импорт пока ничего не обучает.
from sklearn.linear_model import LinearRegression
# Функция разделит признаки и ответы, сохранив соответствие строк.
from sklearn.model_selection import train_test_split
# Функции проверят прогнозы; они не меняют обученную модель.
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


trips = pd.read_csv("trips.csv")
print("Первые пять поездок:")
print(trips.head().to_string(index=False))
print("Размер:", trips.shape)


y = trips["duration_min"]  # Точные минуты, НЕ сравнение с порогом 30.
# Выбираем известные до поездки сведения, копия сохранит исходный CSV без изменений.
X = trips[["distance_km", "weather", "rush_hour"]].copy()
print("Первые ответы в минутах:", y.head().to_list())
print("Вход до кодирования:")
print(X.head().to_string(index=False))


X["weather"] = pd.Categorical(X["weather"], categories=["rain", "snow", "sun"])
# Возвращаем новую числовую таблицу: только погода заменяется флажками.
encoded = pd.get_dummies(X, columns=["weather"], dtype=int)
print("Признаки после кодирования:")
print(encoded.head().to_string(index=False))
print("Столбцы:", list(encoded.columns))


X_pool, X_test, y_pool, y_test = train_test_split(encoded, y, test_size=0.2, random_state=42)
# Делим только остаток: 25% от 120 дают 30 val и 90 train.
X_train, X_val, y_train, y_val = train_test_split(X_pool, y_pool, test_size=0.25, random_state=42)
print("Train:", X_train.shape, len(y_train))
print("Val:", X_val.shape, len(y_val))
print("Test:", X_test.shape, len(y_test))


print(trips.head().to_string(index=False))
print("Размеры:", X_train.shape, X_val.shape, X_test.shape)


# Создаём отдельную модель формулы минут; параметры будут найдены в fit.
distance_model = LinearRegression()  # Создание ещё не подбирает коэффициенты.
# Двойные скобки сохраняют вход таблицей: 90 строк, один признак расстояния.
distance_model.fit(X_train[["distance_km"]], y_train)


w = distance_model.coef_[0]  # Один коэффициент — минут на километр.
# Из обученной модели достаём общую добавку к прогнозу в минутах.
b = distance_model.intercept_  # Добавка, минуты.
print("Наклон:", w)
print("Смещение:", b)


query = pd.DataFrame({"distance_km": [8]})  # Таблица из одного объекта.
print("Прогноз для 8 км:", distance_model.predict(query)[0])


# Сто точек нужны для изображения линии, это не новые наблюдения.
# Создаём сетку расстояний только для рисования линии, не для обучения.
line_X = pd.DataFrame({"distance_km": np.linspace(X_train["distance_km"].min(),
                                                X_train["distance_km"].max(), 100)})
# Применяем уже найденную формулу к сетке расстояний.
line_y = distance_model.predict(line_X)


plt.figure(figsize=(8, 5))
plt.scatter(X_train["distance_km"], y_train, alpha=0.6, label="Учебные поездки")
plt.plot(line_X["distance_km"], line_y, color="red", label="Прогноз по расстоянию")
plt.xlabel("Расстояние, км")
plt.ylabel("Длительность, мин")
plt.title("Обученная прямая и учебные поездки")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
# Показываем готовый рисунок; данные и модель от этого не меняются.
plt.show()


# Задаём имена сравниваемых вариантов и их входные столбцы.
feature_sets = {"Расстояние": ["distance_km"], "Все признаки": list(encoded.columns)}
# Словарь сохранит обученные объекты по названиям вариантов.
models, val_mae = {}, {}


for name, columns in feature_sets.items():
    # У каждого варианта собственный новый объект и собственные веса.
    candidate = LinearRegression()  # Отдельный объект для каждого входа.
    # Подбираем параметры только по учебным строкам и соответствующим ответам.
    candidate.fit(X_train[columns], y_train)
    # Проверяем готовые параметры на val с теми же столбцами, что при fit.
    val_pred = candidate.predict(X_val[columns])
    # Словарь сохранит обученные объекты по названиям вариантов.
    models[name] = candidate
    # Средний абсолютный промах в минутах сохраняем под именем варианта.
    val_mae[name] = mean_absolute_error(y_val, val_pred)


print(pd.Series(val_mae, name="MAE на val, мин"))
# Для MAE меньшая ошибка лучше: выбираем имя по значению из словаря.
best_name = min(val_mae, key=val_mae.get)  # Меньшая ошибка лучше.
# Достаём обученный объект, а не создаём новую необученную модель.
best_model = models[best_name]
# Запоминаем вход выбранной модели, чтобы не поменять смысл столбцов.
best_columns = feature_sets[best_name]
print("Выбран вариант:", best_name)


# Только после выбора получаем прогнозы ранее отложенных объектов.
test_pred = best_model.predict(X_test[best_columns])
# Сравниваем истину и прогноз: усредняем модули промахов, единицы — минуты.
mae = mean_absolute_error(y_test, test_pred)
# Усредняем квадраты промахов: единицы — минуты в квадрате.
mse = mean_squared_error(y_test, test_pred)
# Корень возвращает единицы в минуты, крупные ошибки влияют сильнее.
rmse = np.sqrt(mse)
# Сравниваем квадратные ошибки с постоянным средним этой оценочной группы.
r2 = r2_score(y_test, test_pred)


constant_minutes = y_train.median()
# Делаем столько одинаковых прогнозов, сколько поездок проверяем.
baseline_pred = np.full(len(y_test), constant_minutes)
# По той же MAE оцениваем постоянный ориентир на тех же поездках.
baseline_mae = mean_absolute_error(y_test, baseline_pred)


print(f"MAE: {mae:.2f} мин; MSE: {mse:.2f} мин²")


print(f"RMSE: {rmse:.2f} мин; R²: {r2:.3f}")


print(f"Постоянный прогноз: {constant_minutes:.2f} мин; его MAE: {baseline_mae:.2f} мин")


# Соединяем известные ответы и прогнозы по порядку строк.
report = pd.DataFrame({"Истина": y_test.to_numpy(), "Прогноз": test_pred})
# Положительное значение означает: в реальности ехали дольше прогноза.
report["Остаток"] = report["Истина"] - report["Прогноз"]
# Модуль оставляет размер ошибки без направления.
report["Модуль ошибки"] = report["Остаток"].abs()
print(report.sort_values("Модуль ошибки", ascending=False).head().to_string(index=False))


fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].scatter(report["Истина"], report["Прогноз"], alpha=0.7)
# Находим общий минимум истины и прогнозов для начала диагонали.
low = min(report["Истина"].min(), report["Прогноз"].min())
# Находим общий максимум для конца диагонали совпадения.
high = max(report["Истина"].max(), report["Прогноз"].max())
axes[0].plot([low, high], [low, high], "r--", label="Идеальное совпадение")
axes[0].set_xlabel("Известные минуты")
axes[0].set_ylabel("Прогноз, мин")
axes[0].legend()


axes[1].scatter(report["Прогноз"], report["Остаток"], alpha=0.7)
axes[1].axhline(0, color="red", linestyle="--")
axes[1].set_xlabel("Прогноз, мин")
axes[1].set_ylabel("Остаток y − прогноз, мин")
plt.tight_layout()
# Показываем готовый рисунок; данные и модель от этого не меняются.
plt.show()
