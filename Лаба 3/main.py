#Практическая работа №3, вариант 7
import pandas as pd
import numpy as np

orders_files = [
    "orders_2024_01.csv",
    "orders_2024_02.csv",
    "orders_2024_03.csv",

]

#Задание 1
print("Задание 1")
chunk_size = 1_000
total_rows = 0
paid_chunks = []

for f in orders_files:
    for chunk in pd.read_csv(f, chunksize=chunk_size):
        total_rows += len(chunk)
        paid_chunk = chunk[chunk["status"] == "paid"].copy()
        paid_chunks.append(paid_chunk)

df_paid = pd.concat(paid_chunks, ignore_index=True)
print("Всего строк прочитано:", total_rows)
print("Строк со статусом paid:", df_paid.shape[0])
print(df_paid.head())

#Задание 2
print("Задание 2")
df_paid["revenue"] = df_paid["price"] * df_paid["quantity"]

total_revenue = df_paid["revenue"].sum()
paid_orders_count = df_paid["order_id"].nunique()
avg_check = total_revenue / paid_orders_count

print("Общая выручка:", total_revenue)
print("Количество оплаченных заказов:", paid_orders_count)
print("Средний чек:", avg_check)

#Задание 3
print("Задание 3")
df_products = pd.read_excel("products.xlsx", sheet_name="products")

df_paid_products = df_paid.merge(df_products, on="product_id", how="left")

avg_price_by_category = df_paid_products.groupby("category_name")["price"].mean()
print(avg_price_by_category)

#Задание 4
print("Задание 4")
df_paid.to_csv("paid_orders.csv", index=False)
print("Сохранено строк:", df_paid.shape[0])

#Задание 5
print("Задание 5")
dropped_rows = total_rows - df_paid.shape[0]
dropped_share = dropped_rows / total_rows * 100

print("Отброшено строк:", dropped_rows)
print(f"Доля отброшенных строк: {dropped_share:.1f}%")
