#Практическая работа 6, Вариант 7.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Заказы
order_files = [
    "orders_2024_01.csv",
    "orders_2024_02.csv",
    "orders_2024_03.csv",
]
df_orders = pd.concat(
    [pd.read_csv(f, parse_dates=["order_datetime"]) for f in order_files],
    ignore_index=True
)
df_orders["revenue"] = df_orders["price"] * df_orders["quantity"]

# События
df_events = pd.concat(
    [
        pd.read_json("events_records.json", orient="records"),
        pd.read_json("events_lines.json", lines=True),
    ],
    ignore_index=True
)
df_events["event_time"] = pd.to_datetime(df_events["event_time"])

# Агрегаты по пользователю
orders_by_user = (
    df_orders
    .groupby("user_id")
    .agg(
        orders_count=("order_id", "nunique"),
        revenue_sum=("revenue", "sum"),
        first_order=("order_datetime", "min"),
    )
)
events_by_user = (
    df_events
    .groupby("user_id")
    .agg(
        events_total=("event_id", "count"),
        first_event=("event_time", "min"),
    )
)

user_features = orders_by_user.merge(events_by_user, on="user_id", how="outer")
user_features["first_activity"] = user_features[["first_order", "first_event"]].min(axis=1)

# Только пользователи с заказами
user_features = user_features[user_features["orders_count"].notna()].copy()
print("Пользователей с заказами:", len(user_features))

#Задание 1
print("Задание 1: ")
split_date = user_features["first_activity"].dropna().quantile(0.7)

train_df = user_features[user_features["first_activity"] <= split_date]
test_df = user_features[user_features["first_activity"] > split_date]

print("Дата разделения (70-й перцентиль first_activity):", split_date)
print("Размер train:", train_df.shape)
print("Размер test:", test_df.shape)
print(f"Доля train: {len(train_df) / len(user_features):.0%}")

print()
print("Период first_activity в train:", train_df["first_activity"].min(), "—", train_df["first_activity"].max())
print("Период first_activity в test: ", test_df["first_activity"].min(), "—", test_df["first_activity"].max())

#Задание 2
print("Задание 2: ")
features_to_compare = ["orders_count", "revenue_sum", "events_total"]

compare = (
    train_df[features_to_compare].describe().T
    .join(test_df[features_to_compare].describe().T, suffixes=('_train', '_test'))
)
print(compare[["mean_train", "mean_test", "50%_train", "50%_test", "std_train", "std_test"]].round(1))

# пункт 2
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

for ax, col in zip(axes, features_to_compare):
    sns.histplot(train_df[col], ax=ax, color="steelblue", alpha=0.6, label="train", stat="density")
    sns.histplot(test_df[col], ax=ax, color="orange", alpha=0.6, label="test", stat="density")
    ax.set_title(f"Распределение {col}")
    ax.legend()

plt.tight_layout()
plt.show()

#Пункт 3
# Относительное различие средних train vs test
diff = (
    (test_df[features_to_compare].mean() - train_df[features_to_compare].mean())
    / train_df[features_to_compare].mean() * 100
)
print("Относительное различие средних (test относительно train), %:")
print(diff.round(1))


