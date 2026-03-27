import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sales_dataset.csv")
print(df.describe())
print(df.head())

df["date"] = pd.to_datetime(df["date"])

df.groupby("date")["sales"].sum().plot()
plt.title("Sales Trend")
plt.show()

df.groupby("region")["sales"].sum().plot(kind="bar")
plt.title("Sales by Region")
plt.show()

df.groupby("Category")["profit"].sum().plot(kind="bar")
plt.title("Profit by Category")
plt.show()
