# Swiggy Sales Analysis (Python)

An exploratory analysis of 197,430 Swiggy food orders from 1 January to 31 August 2025, built with Python. It looks at sales over time, by state and city, by day of the week, and by food type (Veg vs Non-Veg).

![Monthly revenue trend](Images/monthly_revenue_trend.png)

## Business Questions
1. How do sales change by month, week and day of the week?
2. Which states and cities generate the most sales?
3. How much of the sales come from Veg and Non-Veg dishes?
4. How do sales and ratings compare across quarters?

## Key Findings
- The dataset holds 197,430 orders across 28 states, with a total order value of 53.01M INR, an average order value of 268.51 INR and an average rating of 4.34 (5.59M ratings).
- Sales are steady over time. Monthly sales stay between 6.3M and 6.8M INR, and weekly sales vary by only 2.8% around the average of 1.53M INR.
- The peak full week was 17 to 23 February 2025 (1.70M INR), and the lowest full week was 10 to 16 March 2025 (1.43M INR). The first week of the data is a partial week, so it is left out of these comparisons.
- Quarterly sales: Q1 19.67M INR (73,096 orders), Q2 19.90M INR (74,163 orders), Q3 13.44M INR (50,171 orders). Q3 holds only July and August. The average rating is 4.34 in every quarter.
- Veg dishes account for 62.9% of sales (139,546 orders) and Non-Veg dishes for 37.1% (57,884 orders).
- Sales are even across the week. Saturday is the highest day (7.78M INR) and Tuesday the lowest (7.36M INR), a gap of 5.8%.
- Bengaluru is the top city with 5.46M INR (10.3% of all sales), followed by Lucknow, Hyderabad, Mumbai and New Delhi. These five cities make up 32.9% of sales. By state, Karnataka leads, followed by Uttar Pradesh and Telangana.

## Recommendations
1. Prioritise Bengaluru and the next four cities, since together they bring about a third of sales.
2. Keep Veg dishes central to promotions and menus, as they drive nearly two thirds of sales.
3. Weekday sales differ by only about 6%, so a small test, such as a Tuesday offer, is a low risk way to lift the quietest day.

## Charts
| | |
|---|---|
| ![Daily revenue](Images/daily_revenue_bar.png) | ![Veg vs Non-Veg](Images/food_donut.png) |
| ![Revenue by state](Images/revenue_by_state.png) | ![Weekly trend](Images/weekly_revenue_trend.png) |

Interactive versions are in the `Images` folder: `food_donut.html`, `revenue_by_state.html` and `top_5_cities.html`. Download them and open them in a browser.

## What I Did
- Loaded and checked the data with pandas (shape, data types, missing values). There are no missing values.
- Calculated KPIs: total sales, average rating, average order value, total ratings and total orders.
- Built trends by month, week, day of the week and quarter.
- Ranked states and cities by sales.
- Classified dishes as Veg or Non-Veg using keywords in the dish name.
- Charted the results with matplotlib and Plotly Express.

## Limitations
- The price column is the dish price. There is no quantity or discount column, so "sales" here means the sum of listed order prices and not confirmed revenue.
- Veg and Non-Veg labels come from keywords in dish names, so a few dishes may be labelled wrongly.
- The data covers eight months only. Q3 has two months, and the first week of January is a partial week.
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
This project follows a YouTube tutorial, "Real Time Swiggy Sales Analysis, Zero to Hero Edition 2026": https://youtu.be/RWrnqhSYUmk
The dataset was provided with the tutorial. I do not own it, and no licence was stated.

## Tools
Python, pandas, NumPy, matplotlib, Plotly Express, VS Code

## Author
Obioma God'swill Nnaemeka, Data Analyst and Economist
LinkedIn: Obioma Nnaemeka
