import plotly.express as px
import streamlit as st
from common import *

st.set_page_config(page_title="SkyCity Channel Analytics", layout="wide")
data = st.cache_data(load_data)()
st.title("Auckland Restaurant Order Channels")

def pick(label, col):
    options = sorted(data[col].unique())
    return st.sidebar.multiselect(label, options, default=options)

df = data[data["Subregion"].isin(pick("Subregion", "Subregion"))
          & data["CuisineType"].isin(pick("Cuisine", "CuisineType"))
          & data["Segment"].isin(pick("Segment", "Segment"))]
view = st.sidebar.radio("Channels", ["All", "In-Store", "Delivery"])
cols = {"All": ORDERS, "In-Store": ORDERS[:1], "Delivery": ORDERS[1:]}[view]
if df.empty:
    st.warning("No restaurants match these filters.")
    st.stop()

a, b, c, d = st.columns(4)
a.metric("Orders (selected channels)", f"{df[cols].sum().sum():,.0f}")
b.metric("In-store reliance", f"{df['InStoreOrders'].sum() / df[ORDERS].sum().sum():.1%}")
c.metric("Aggregator dependence", f"{df[ORDERS[1:3]].sum().sum() / df[ORDERS].sum().sum():.1%}")
d.metric("Diversification (0 to 1)", f"{df['Diversification'].mean():.2f}")

t1, t2, t3, t4 = st.tabs(["Channel mix", "Subregion heatmap", "Cuisine and segment", "Risk"])
with t1:
    totals = df[cols].sum().reset_index()
    totals.columns = ["Channel", "Orders"]
    st.plotly_chart(px.bar(totals, x="Channel", y="Orders"))
    profit = {c: df[c + "NetProfit"].sum() / df[c + "Revenue"].sum() * 100
              for c in CHANNELS if c + "Orders" in cols}
    st.plotly_chart(px.bar(x=list(profit), y=list(profit.values()),
                           labels={"x": "Channel", "y": "Net profit margin %"}))
def share_of_selected(by):
    totals = df.groupby(by)[cols].sum()
    return totals.div(df.groupby(by)[ORDERS].sum().sum(axis=1), axis=0) * 100
with t2:
    st.caption("Percent of all orders in each subregion")
    st.plotly_chart(px.imshow(share_of_selected("Subregion"), text_auto=".1f", aspect="auto"))
with t3:
    for by in ["CuisineType", "Segment"]:
        st.plotly_chart(px.bar(share_of_selected(by), barmode="stack", title=f"Share % by {by}"))
with t4:
    counts = df["Risk"].value_counts().reset_index()
    st.plotly_chart(px.pie(counts, names="Risk", values="count"))
    st.caption("High: Uber Eats + DoorDash above 70% of orders. Medium: 50% to 70%.")
    st.dataframe(df[df["Risk"] == "High"][["RestaurantName", "Subregion", "CuisineType",
                 "Segment", "AggregatorShare", "ProfitMargin"]])
