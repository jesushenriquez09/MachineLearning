import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df = pd.read_csv("datos_limpio.csv")


# Convertir columnas categóricas en dummies
df = pd.get_dummies(df, drop_first=True)

x = df.drop(columns=["precio"])
y = df["precio"]

# Separar datos
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
r2 = r2_score(y_test, y_pred)

print("Nuevo R²:", r2)
