import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2023-01-01", periods=365)

data = pd.DataFrame({
    "date": dates,
    "sales": np.random.randint(1000, 5000, size=365),
    "profit": np.random.randint(200, 1000, size=365),
    "region": np.random.choice(["North", "South", "East", "West"], 365),
    "Category" : np.random.choice(["Electronics", "Clothing", "Grocery"], 365)
})

data.to_csv("Sales_dataset.csv", index=False)

print("Dataset created!")