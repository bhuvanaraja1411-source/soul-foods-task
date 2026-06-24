import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px

# load 3 files
df1 = pd.read_csv("data/daily_sales_data_0.csv")
df2 = pd.read_csv("data/daily_sales_data_1.csv")
df3 = pd.read_csv("data/daily_sales_data_2.csv")

# combine
df = pd.concat([df1, df2, df3])

# create SALES column (IMPORTANT FIX)
df["sales"] = df["price"] * df["quantity"]

# date convert
df["date"] = pd.to_datetime(df["date"])

# sort
df = df.sort_values("date")

# chart
fig = px.line(
    df,
    x="date",
    y="sales",
    labels={"date": "Date", "sales": "Sales"},
    title="Soul Foods Sales Visualiser"
)

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Soul Foods Sales Visualiser"),
    dcc.Graph(figure=fig)
])

if __name__ == "__main__":
    app.run(debug=True)