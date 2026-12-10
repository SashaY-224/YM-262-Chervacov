#Практичекая работа №1, вариант 7.

import pandas as pd
import numpy as np

data = {
    'ID': range(1, 11),
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva',
             'Frank', 'Grace', 'Helen', 'Ivan', 'Julia'],
    'Age': [23, 35, 29, 40, 28, 45, 32, 27, 38, 31],
    'City': ['Moscow', 'SPb', 'Moscow', 'Kazan', 'SPb',
             'Moscow', 'SPb', 'Kazan', 'Moscow', 'SPb'],
    'Salary': [50000, 70000, 60000, 80000, 55000,
               90000, 65000, 58000, 75000, 62000]
}
df = pd.DataFrame(data)
print(df)

# задание 1
print("Задание 1: ")
print(df.columns)

#Задаиние 2
print("Задание 2: ")
print(df.iloc[:-2])

#Задание 3
print("Задание 3: ")
mean_age = df['Age'].mean()
print(f"Средний возраст: {mean_age}")
print(df[df['Age'] < mean_age])

#Задание 4
print("Задание 4: ")
print(df['City'].nunique())

#Задание 5
print("Задание 5: ")
df['Rank'] = df['Salary'].rank(ascending=False).astype(int)
print(df[['Name', 'Salary', 'Rank']])