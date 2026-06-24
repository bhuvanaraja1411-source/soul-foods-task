import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# load files
df1 = pd.read_csv("data/daily_sales_data_0.csv")
df2 = pd.read_csv("data/daily_sales_data_1.csv")
df3 = pd.read_csv("data/daily_sales_data_2.csv")

# combine
df = pd.concat([df1, df2, df3])

# sales column
df["sales"] = df["price"] * df["quantity"]

# date convert
df["date"] = pd.to_datetime(df["date"])

# sort
df = df.sort_values("date")

app = Dash(__name__)

app.layout = html.Div([
    
    html.H1(
        "Soul Foods Sales Visualiser",
        style={
            "textAlign": "center",
            "color": "#ff4d6d"
        }
    ),

    dcc.RadioItems(
        id="region-filter",
        options=[
            {"label": "All", "value": "all"},
            {"label": "North", "value": "north"},
            {"label": "East", "value": "east"},
            {"label": "South", "value": "south"},
            {"label": "West", "value": "west"},
        ],
        value="all",
        inline=True,
        style={"textAlign": "center", "marginBottom": "20px"}
    ),

    dcc.Graph(id="sales-chart")

],
style={
    "backgroundColor": "#f8f9fa",
    "padding": "20px",
    "fontFamily": "Arial"
})

@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)
def update_chart(region):

    filtered_df = df

    if region != "all":
        filtered_df = df[df["region"].str.lower() == region]

    fig = px.line(
        filtered_df,
        x="date",
        y="sales",
        title=f"Pink Morsels Sales - {region.title()}",
        labels={"date": "Date", "sales": "Sales"}
    )

    return fig

if __name__ == "__main__":
    app.run(debug=True)