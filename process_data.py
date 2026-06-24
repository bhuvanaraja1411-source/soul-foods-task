import pandas as pd

df = pd.concat([
    pd.read_csv("data/daily_sales_data_0.csv"),
    pd.read_csv("data/daily_sales_data_1.csv"),
    pd.read_csv("data/daily_sales_data_2.csv")
])

df = df[df["product"] == "pink morsel"]

df["Sales"] = df["quantity"] * df["price"].replace("[$]", "", regex=True).astype(float)

output = df[["Sales", "date", "region"]]
output.columns = ["Sales", "Date", "Region"]

output.to_csv("output.csv", index=False)

print("Task Completed!")