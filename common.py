import pandas as pd
CHANNELS = ["InStore", "UberEats", "DoorDash", "SelfDelivery"]
ORDERS = [c + "Orders" for c in CHANNELS]

def load_data(path="data/restaurants.csv"):
    df = pd.read_csv(path)
    share = df[ORDERS].div(df[ORDERS].sum(axis=1), axis=0)
    df["AggregatorShare"] = share["UberEatsOrders"] + share["DoorDashOrders"]
    df["TopAggregatorShare"] = share[["UberEatsOrders", "DoorDashOrders"]].max(axis=1)
    # 0 = one channel only, 1 = equal use of all four
    df["Diversification"] = (1 - (share ** 2).sum(axis=1)) / 0.75
    df["Risk"] = pd.cut(df["AggregatorShare"], [-1, 0.5, 0.7, 1],
                        labels=["Low", "Medium", "High"])
    df["TotalProfit"] = df[[c + "NetProfit" for c in CHANNELS]].sum(axis=1)
    df["ProfitMargin"] = df["TotalProfit"] / df[[c + "Revenue" for c in CHANNELS]].sum(axis=1)
    return df

def channel_share(df, by):
    totals = df.groupby(by)[ORDERS].sum()
    return totals.div(totals.sum(axis=1), axis=0) * 100
