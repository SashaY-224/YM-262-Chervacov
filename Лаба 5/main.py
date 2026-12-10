#Практическая работа 5, Вариант 7
import timeit

import pandas as pd
import numpy as np

df_events_records = pd.read_json("events_records.json", orient="records")
df_events_lines = pd.read_json("events_lines.json", lines=True)

df_events_raw = pd.concat(
    [df_events_records, df_events_lines],
    ignore_index=True
)

print("Исходные типы данных:")
print(df_events_raw.dtypes)
print()
print(df_events_raw.info(memory_usage="deep"))

#Задание 1
print("Задание 1: ")
df_events_opt = df_events_raw.astype({
    "event_id": "int32",
    "user_id": "int32",
    "event_type": "category",
    "page": "category",
})
df_events_opt["event_time"] = pd.to_datetime(df_events_opt["event_time"])

memory_raw = df_events_raw.memory_usage(deep=True)
memory_opt = df_events_opt.memory_usage(deep=True)

memory_table = pd.DataFrame({
    "dtype_before": df_events_raw.dtypes.astype(str),
    "dtype_after": df_events_opt.dtypes.astype(str),
    "memory_before_kb": memory_raw / 1024,
    "memory_after_kb": memory_opt / 1024,
}).drop(index="Index", errors="ignore")

memory_table["saving_pct"] = (
    100 * (1 - memory_table["memory_after_kb"] / memory_table["memory_before_kb"])
)

print(memory_table.round(2))
print()
total_raw = memory_raw.sum() / 1024
total_opt = memory_opt.sum() / 1024
print(f"Всего до оптимизации: {total_raw:.1f} KB")
print(f"Всего после оптимизации: {total_opt:.1f} KB")
print(f"Экономия памяти: {100 * (1 - total_opt / total_raw):.1f}%")

#Задание 2
print("Задание 2: ")
def bench_value_counts(series, number=200, repeat=5):
    timings = timeit.repeat(lambda: series.value_counts(), number=number, repeat=repeat)
    return min(timings) / number * 1e6  # мкс на один вызов


t_raw = bench_value_counts(df_events_raw["event_type"])
t_opt = bench_value_counts(df_events_opt["event_type"])

print(f"value_counts() по str:      {t_raw:.1f} мкс")
print(f"value_counts() по category: {t_opt:.1f} мкс")
print(f"Ускорение: {t_raw / t_opt:.2f}x")



df_events_big_raw = pd.concat([df_events_raw] * 100, ignore_index=True)
df_events_big_opt = df_events_big_raw.astype({
    "event_id": "int32",
    "user_id": "int32",
    "event_type": "category",
    "page": "category",
})

print(f"Строк в увеличенной таблице: {len(df_events_big_raw):,}".replace(",", " "))

t_big_raw = bench_value_counts(df_events_big_raw["event_type"])
t_big_opt = bench_value_counts(df_events_big_opt["event_type"])

print(f"value_counts() по str:      {t_big_raw:.1f} мкс")
print(f"value_counts() по category: {t_big_opt:.1f} мкс")
print(f"Ускорение: {t_big_raw / t_big_opt:.2f}x")

mem_big_raw = df_events_big_raw.memory_usage(deep=True).sum() / 1024**2
mem_big_opt = df_events_big_opt.memory_usage(deep=True).sum() / 1024**2
print()
print(f"Память (str):      {mem_big_raw:.2f} MB")
print(f"Память (category): {mem_big_opt:.2f} MB")
