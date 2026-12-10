#Практическая работа №7, Вариант 7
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
df_orders["order_hour"] = df_orders["order_datetime"].dt.hour
df_orders["revenue"] = df_orders["price"] * df_orders["quantity"]

print(df_orders.shape)
df_orders.head()

print("Задание 1: ")
hourly_stats = df_orders.groupby("order_hour").agg(
    orders_count=("order_id", "count"),
    revenue_sum=("revenue", "sum"),
)
print(hourly_stats)


print("Задание 2: ")
plt.figure(figsize=(10, 5))
plt.plot(hourly_stats.index, hourly_stats["orders_count"], marker="o")
plt.title("Количество заказов по часам")
plt.xlabel("Час")
plt.ylabel("Количество заказов")
plt.xticks(range(0, 24))
plt.grid(alpha=0.3)
plt.show()


print("Задание 3: ")
peak_hour = hourly_stats["orders_count"].idxmax()
print(f"Час пиковой активности: {peak_hour}:00 — {hourly_stats.loc[peak_hour, 'orders_count']} заказов")

print("Задание 4: ")
plt.figure(figsize=(10, 5))
plt.plot(hourly_stats.index, hourly_stats["revenue_sum"], marker="o", color="orange")
plt.title("Выручка по часам")
plt.xlabel("Час")
plt.ylabel("Суммарная выручка")
plt.xticks(range(0, 24))
plt.grid(alpha=0.3)
plt.show()

max_revenue_hour = hourly_stats["revenue_sum"].idxmax()
print(f"Час с максимальной выручкой: {max_revenue_hour}:00 — {hourly_stats.loc[max_revenue_hour, 'revenue_sum']:,.0f}")


