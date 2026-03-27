import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

df = pd.read_csv("Sales_dataset.csv")
df["date"] = pd.to_datetime(df["date"])

df["days"] = (df["date"] - df["date"].min()).dt.days

X = df[["days"]]
y = df["sales"]

model = LinearRegression()
model.fit(X,y)

future_days = np.arange(df["days"].max()+1, df["days"].max()+31).reshape(-1,1)
predictions = model.predict(future_days)

print("Next 30 days sales forecast:")
print(predictions)

plt.plot(predictions)
plt.title("Next 30 Days Sales Forecast")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.show()