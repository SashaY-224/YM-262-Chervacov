# Практическая работа №8. Вариант 7
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

orders_files = [
    "orders_2024_01.csv",
    "orders_2024_02.csv",
    "orders_2024_03.csv",
]
df_orders = pd.concat([pd.read_csv(f) for f in orders_files], ignore_index=True)
df_orders["order_datetime"] = pd.to_datetime(df_orders["order_datetime"])
df_orders["revenue"] = df_orders["price"] * df_orders["quantity"]
df_orders["weekday"] = df_orders["order_datetime"].dt.day_name()

print(df_orders.shape)
df_orders.head()

#Задание 1
print("Задание 1-2")
df_orders["is_weekend"] = df_orders["order_datetime"].dt.day_of_week >= 5

print(df_orders.groupby("is_weekend")["order_id"].count())

sns.histplot(
    data=df_orders,
    x="revenue",
    hue="is_weekend",
    bins=50,
    stat="density",
    common_norm=False,
    alpha=0.5,
)
plt.title("Распределение revenue: будни vs выходные")
plt.show()

#Задание 3
print("Задание 3")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.boxplot(data=df_orders, x="is_weekend", y="revenue", ax=axes[0])
axes[0].set_title("Boxplot revenue: будни vs выходные")
axes[0].set_xticks([0, 1], labels=["Будни", "Выходные"])

sns.violinplot(data=df_orders, x="is_weekend", y="revenue", ax=axes[1])
axes[1].set_title("Violinplot revenue: будни vs выходные")
axes[1].set_xticks([0, 1], labels=["Будни", "Выходные"])

plt.tight_layout()
plt.show()

#Задание 4
print("Задание 4")
group_stats = df_orders.groupby("is_weekend")["revenue"].agg(["count", "sum", "mean", "median"])
group_stats.index = ["Будни", "Выходные"]
print(group_stats.round(2))

group_stats[["mean", "median"]].plot(kind="bar")
plt.title("Среднее и медиана revenue: будни vs выходные")
plt.xticks(rotation=0)
plt.show()

#Задание 5
print("Задание 5")