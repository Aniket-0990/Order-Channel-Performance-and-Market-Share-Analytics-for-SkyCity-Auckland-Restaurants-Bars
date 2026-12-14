from common import load_data
import numpy as np

df = load_data()
channels = ["InStore", "UberEats", "DoorDash", "SelfDelivery"]

y = (df[[c + "NetProfit" for c in channels]].sum(axis=1)
     / df[[c + "Revenue" for c in channels]].sum(axis=1)).to_numpy()
X = df[["InStoreShare", "AggregatorShare", "COGSRate", "OPEXRate", "CommissionRate", "AOV"]].to_numpy()
X = np.column_stack([np.ones(len(X)), X])      # add the intercept column

# 80% for training, 20% for testing
rows = np.random.default_rng(42).permutation(len(df))
cut = int(len(df) * 0.8)
train, test = rows[:cut], rows[cut:]

# linear regression (least squares)
weights = np.linalg.lstsq(X[train], y[train], rcond=None)[0]
pred = X[test] @ weights

r2 = 1 - ((y[test] - pred) ** 2).sum() / ((y[test] - y[test].mean()) ** 2).sum()
mae = np.abs(y[test] - pred).mean()
print("R2:", round(r2, 3), "MAE:", round(mae, 4))
