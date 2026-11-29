
# Swiggy Sales Data Analysis
# Analyst: Nnaemeka

#Imported libraries
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import matplotlib
matplotlib.use("Agg")
from pathlib import Path

folder = Path(__file__).parent
df = pd.read_excel(folder / "swiggy_data.xlsx")

# Import and Load The Data
df = pd.read_excel("C:/Users/EMEKA/Downloads/python swiggy/swiggy_data.xlsx")

print("Libraries imported and data loaded:", df.shape)


#Data information
df.head()
print('No of rows and columns:', df.shape)
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print('No of rows and columns:', df.shape)
df.head()
df.info

df.dtypes
print(df.dtypes)
df.describe
print(df.describe)

#KPIs 
#Total sales
df['Price (INR)'].sum()
print(df['Price (INR)'].sum())
print(f"Total value: {df['Price (INR)'].sum():.2f}") ###2 decimal places

#Average rating
df['Rating'].mean()
print(df['Rating'].mean())
print(f"Average rating: {df['Rating'].mean():.2f}") ###2 decimal places

#Avarega order value
df['Price (INR)'].mean()
print(df['Price (INR)'].mean())
print(f"Average order value: {df['Price (INR)'].mean():.2f}")

##Ratings count
Ratings_count = df['Rating Count'].sum()
print("Total ratings:", df['Rating Count'].sum())

##Total Orders 
Total_orders=len(df)
print("Total orders:", len(df))


#Charts designs 
#Monthly sales trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_revenue = df.groupby("YearMonth")["Price (INR)"].sum().reset_index()

plt.figure()
plt.plot(monthly_revenue["YearMonth"], monthly_revenue["Price (INR)"])
plt.xticks(rotation=45)
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.title("Monthly Revenue Trend")
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png", dpi=150)


#Daily Sales trend
df["DayName"] = pd.to_datetime(df["Order Date"]).dt.day_name()

daily_revenue = (
    df.groupby("DayName")["Price (INR)"]
    .sum()
    .reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
)

plt.figure(figsize=(10,5))
plt.bar(daily_revenue.index, daily_revenue.values)
plt.title("Daily Revenue Trend (Mon-Sun)")
plt.xlabel("Day")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=30)

plt.savefig("daily_revenue_bar.png", dpi=150)


#Total sales by food type
non_veg_keywords = [
    "chicken", "egg", "fish", "mutton",
    "prawn", "biryani", "kabab", "kebab",
    "non-veg", "non veg"
]

df["Food Category"] = np.where(
    df["Dish Name"].str.lower().str.contains("|".join(non_veg_keywords), na=False),
    "Non-Veg",
    "Veg"
)


non_veg_keywords = [
    "chicken", "egg", "fish", "mutton",
    "prawn", "biryani", "kabab", "kebab",
    "non-veg", "non veg"
]

df["Food Category"] = np.where(
    df["Dish Name"].str.lower().str.contains("|".join(non_veg_keywords), na=False),
    "Non-Veg",
    "Veg"
)

food_revenue = (
    df.groupby("Food Category")["Price (INR)"]
    .sum()
    .reset_index()
)


fig = px.pie(
    food_revenue,
    values="Price (INR)",
    names="Food Category",
    hole=0.5,
    title="Revenue Contribution: Veg vs Non-Veg",
)

fig.update_traces(textinfo="percent+label")

fig.update_layout(
    height=500,
    margin=dict(t=60, b=40, l=40, r=40)
)

fig.write_html("food_donut.html")


#===========================================
#Revenue Byu state
fig = px.bar(
    df.groupby("State", as_index=False)["Price (INR)"].sum()
      .sort_values("Price (INR)", ascending=False),
    x="Price (INR)",
    y="State",
    orientation="h",
    title="Revenue by State (INR)"
)

fig.update_layout(height=600, yaxis=dict(autorange="reversed"))
fig.write_html("revenue_by_state.html")


###Quarterly Permormance summary
df["Order_Date"] = pd.to_datetime(df["Order Date"])
df["Quarter"] = df["Order_Date"].dt.to_period("Q").astype(str)

quarterly_summary = (
    df.groupby("Quarter", as_index=False)
    .agg(
        Total_Sales=("Price (INR)", "sum"),
        Avg_Rating=("Rating", "mean"),
        Total_Orders=("Order_Date", "count")
    )
    .sort_values("Quarter")
)

quarterly_summary["Total_Sales"] = quarterly_summary["Total_Sales"].round(0)
quarterly_summary["Avg_Rating"] = quarterly_summary["Avg_Rating"].round(2)

print(quarterly_summary)


###Top 5 Cities by sales 
top_5_cities = (
    df.groupby("City")["Price (INR)"]
    .sum()
    .nlargest(5)
    .sort_values()
    .reset_index()
)

fig = px.bar(
    top_5_cities,
    x="Price (INR)",
    y="City",
    orientation="h",
    title="Top 5 Cities by Sales (INR)",
    color_discrete_sequence=["green"]
)

fig.show()



###Weekly trend analysis 
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Week"] = df["Order Date"].dt.to_period("W").astype(str)

weekly_revenue = df.groupby("Week")["Price (INR)"].sum().reset_index()

plt.figure(figsize=(12, 5))
plt.plot(weekly_revenue["Week"], weekly_revenue["Price (INR)"])
plt.xticks(rotation=45)
plt.xlabel("Week")
plt.ylabel("Revenue (INR)")
plt.title("Weekly Revenue Trend")
plt.tight_layout()
plt.savefig("weekly_revenue_trend.png", dpi=150)