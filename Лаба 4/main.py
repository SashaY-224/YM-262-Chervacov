#Практическая работа 4, Вариант 7

import pandas as pd
import numpy as np

df_events_records = pd.read_json("events_records.json", orient="records")
df_events_lines = pd.read_json("events_lines.json", lines=True)

df_events = pd.concat(
    [df_events_records, df_events_lines],
    ignore_index=True
)

df_events["event_time"] = pd.to_datetime(df_events["event_time"])
df_events["event_time_msk"] = (
    df_events["event_time"]
    .dt.tz_localize("UTC")
    .dt.tz_convert("Europe/Moscow")
)

df_events_user = df_events.sort_values(["user_id", "event_time_msk"]).copy()

df_events_user["prev_event_time"] = (
    df_events_user
    .groupby("user_id")["event_time_msk"]
    .shift(1)
)
df_events_user["delta_since_prev"] = (
    df_events_user["event_time_msk"] - df_events_user["prev_event_time"]
)

print(df_events_user[["user_id", "event_time_msk", "prev_event_time", "delta_since_prev"]].head(10))

#Задание 1 Первое событие пользователя не имеет предыдущего (NaT) — mean() его пропускает
print("Задание 1: ")
user_intervals = (
    df_events_user
    .groupby("user_id")
    .agg(
        events_count=("event_id", "count"),
        mean_interval=("delta_since_prev", "mean"),
        median_interval=("delta_since_prev", "median"),
    )
)
user_intervals["mean_interval_hours"] = user_intervals["mean_interval"] / pd.Timedelta(hours=1)

print("Пользователей:", user_intervals.shape[0])
print(user_intervals.sort_values("mean_interval").head(10))
print(user_intervals["mean_interval_hours"].describe())

#Задание 2
print("Задание 2: ")
min_user = user_intervals["mean_interval"].idxmin()
max_user = user_intervals["mean_interval"].idxmax()

print("Минимальный средний интервал:")
print(user_intervals.loc[[min_user]])
print()
print("Максимальный средний интервал:")
print(user_intervals.loc[[max_user]])

# Для сравнения — по 5 самых «частых» и самых «редких» пользователей
print()
print(user_intervals.nsmallest(5, "mean_interval_hours")[["events_count", "mean_interval"]])
print(user_intervals.nlargest(5, "mean_interval_hours")[["events_count", "mean_interval"]])

# Связь среднего интервала с общим числом событий пользователя
corr = user_intervals["events_count"].corr(user_intervals["mean_interval_hours"])
print(f"Корреляция числа событий и среднего интервала: {corr:.2f}")

# Сколько интервалов укладывается в одну сессию (<= 30 минут)
share_short = (df_events_user["delta_since_prev"] <= pd.Timedelta(minutes=30)).mean()
print(f"Доля интервалов не длиннее 30 минут: {share_short:.1%}")

#Задание 2
print("Задание 3: ")

