import pandas as pd

df = pd.read_csv("open_invoices.csv")
df["due_date"] = pd.to_datetime(df["due_date"])
today = pd.Timestamp.today()

df["days_past_due"] = (today - df["due_date"]).dt.days

bins = [-9999, 0, 30, 60, 90, 9999]
labels = ["Current", "1-30 Days", "31-60 Days", "61-90 Days", "90+ Days"]
df["aging_bucket"] = pd.cut(df["days_past_due"], bins=bins, labels=labels)

aging_summary = df.groupby("aging_bucket", observed=False)["amount"].sum()
print(aging_summary)