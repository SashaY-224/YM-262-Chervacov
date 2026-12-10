#Практическая работа 2, Вариант 7

import pandas as pd
import numpy as np

# Таблица 1: Продажи
sales = pd.DataFrame({
    'OrderID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone',
                'Laptop', 'Tablet', 'Phone', 'Laptop', 'Tablet'],
    'Quantity': [1, 2, 1, 3, 1, 2, 1, 4, 1, 2],
    'Price': [50000, 30000, 20000, 50000, np.nan,
              50000, 20000, 30000, 50000, np.nan],
    'Region': ['Moscow', 'SPb', 'Kazan', 'Moscow', 'SPb',
               'Kazan', np.nan, 'SPb', 'Moscow', 'Kazan']
})
# Таблица 2: Информация о товарах
products = pd.DataFrame({
    'Product': ['Laptop', 'Phone', 'Tablet', 'Monitor'],
    'Category': ['Electronics', 'Electronics', 'Electronics', 'Accessories'],
    'Weight_kg': [2.5, 0.2, 0.5, 3.0]
})

#Задание 1
print("Задание 1: ")
print(sales.groupby('Product')['Price'].std())

#Задание 2
print("Задание 2: ")
print(sales['Region'].value_counts())
print("Регион с наибольшим числом заказов:", sales['Region'].value_counts().idxmax())

#Задание 3
print("Задание 3: ")
sales['Price'] = sales['Price'].fillna(sales['Price'].median())
print(sales[['OrderID', 'Product', 'Price']])

#Задание 4
print("Задание 4: ")
print(sales.sort_values(['Product', 'Quantity'], ascending=[True, True]))

#Задание 5
print("Задание 5: ")
result = pd.merge(sales, products, on='Product', how='right')
print(result)

