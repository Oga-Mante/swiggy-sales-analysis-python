# Swiggy Sales Analysis (Python)

An exploratory analysis of 197,430 Swiggy food orders, built with Python. It looks at sales over time, by state and city, by day of the week, and by food type (Veg vs Non-Veg).

![Monthly revenue trend](Images/monthly_revenue_trend.png)

## Business Questions
1. How do sales change by month, week and day of the week?
2. Which states and cities generate the most sales?
3. How much of the sales come from Veg and Non-Veg dishes?
4. How do sales and ratings compare across quarters?

## Key Findings
- The dataset holds 197,430 orders from FILL IN START DATE to FILL IN END DATE, with a total order value of 53.01M INR.
- The average order value is 268.51 INR and the average rating is 4.34, across 5.59M ratings.
- Sales by quarter: Q1 19.67M INR (73,096 orders), Q2 19.90M INR (74,163 orders) and Q3 13.44M INR (50,171 orders). Q3 is lower because the data stops in August, so it is not a full quarter.
- Veg dishes account for FILL IN VEG % of sales and Non-Veg dishes for FILL IN NON-VEG %.
- Sales are steady across the week. FILL IN HIGHEST DAY is the highest day and FILL IN LOWEST DAY the lowest, and the gap between them is small.
- The top 5 cities by sales are FILL IN FROM THE PRINTED TABLE. The top states are FILL IN TOP 3 STATES.
- The peak week was FILL IN PEAK WEEK, and the lowest full week was FILL IN LOWEST WEEK. Weekly sales varied by FILL IN VARIATION % around the average, so weekly sales were FILL IN: steady or uneven.

## Charts
| | |
|---|---|
| ![Daily revenue](Images/daily_revenue_bar.png) | ![Veg vs Non-Veg](Images/food_donut.png) |
| ![Revenue by state](Images/revenue_by_state.png) | ![Weekly trend](Images/weekly_revenue_trend.png) |

Interactive versions are in the `Images` folder: `food_donut.html`, `revenue_by_state.html` and `top_5_cities.html`. Download them and open them in a browser.

## What I Did
- Loaded and checked the data with pandas (shape, data types, missing values).
- Calculated KPIs: total sales, average rating, average order value, total ratings and total orders.
- Built trends by month, week, day of the week and quarter.
- Ranked states and cities by sales.
- Classified dishes as Veg or Non-Veg using keywords in the dish name.
- Charted the results with matplotlib and Plotly Express.

## Limitations
- The price column is the dish price. There is no quantity or discount column, so "sales" here means the sum of listed order prices and not confirmed revenue.
- Veg and Non-Veg labels come from keywords in dish names, so a few dishes may be labelled wrongly.
- The data ends in August, so Q3 is a partial quarter, and the first and last weeks are partial weeks.
- The dataset was supplied with a tutorial, and I do not know if it is real or synthetic.

## Project Structure
```
swiggy-sales-analysis-python/
  main.py
  README.md
  Data/
    swiggy_data.xlsx
  Images/
    (charts as PNG and HTML)
```

## How to Run
1. Install Python 3.10 or later.
2. Install the libraries: `python -m pip install pandas numpy matplotlib seaborn plotly openpyxl`
3. Run `python main.py` from the project folder. The charts are saved in the `Images` folder.

## Credit
This project follows a YouTube tutorial: "Real Time Swiggy Sales Analysis, Zero to Hero Edition 2026" by FILL IN CHANNEL NAME. https://youtu.be/RWrnqhSYUmk
The dataset was provided with the tutorial. I do not own it, and no licence was stated.

## Tools
Python, pandas, NumPy, matplotlib, Plotly Express, VS Code

## Author
Obioma God'swill Nnaemeka, Data Analyst and Economist
LinkedIn: Obioma Nnaemeka
