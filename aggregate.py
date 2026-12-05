# ---Self Assessment Questions---
# 1. Looking at the four charts, I think someone could understand
# the main findings because each chart has a clear title and labels.
# The bar charts make it easy to compare revenue between regions
# and product categories, while the line chart shows how revenue
# changes throughout the year. The histogram helps explain how
# individual order values are distributed. Adding the actual
# highest values to the charts could make the findings even clearer.


# 2. My findings can be explained using numbers and context.
# Q1: The region with the highest revenue generated $[VALUE],
# which was [PERCENTAGE]% above the average regional revenue.
#
# Q2: [MONTH] had the highest monthly revenue of $[VALUE],
# which was [PERCENTAGE]% above the average monthly revenue.
#
# Q3: The average order value was $[MEAN], while the median
# order value was $[MEDIAN]. This helps show how individual
# order values are distributed and whether unusually large
# orders affect the average.


# 3. The most difficult part of this lab was understanding how
# to group the data and choose the correct chart for each question.
# I also had to understand how to calculate averages and compare
# different regions. I think this lab helped me become more
# comfortable using Python to analyze data and create visualizations.
# For the capstone, I want to improve how I explain the results
# and connect the numbers to actual business decisions.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import calendar

# ---Exercise 1---
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(9, 5))

sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
top_region = region_revenue.iloc[0]

print(
    f"Q1: {top_region['region']} generated the highest revenue "
    f"with ${top_region['revenue']:,.2f}."
)

# ---Exercise 2---
df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

monthly_revenue["month_name"] = monthly_revenue["month"].apply(
    lambda x: calendar.month_abbr[x]
)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue["month_name"],
    monthly_revenue["revenue"],
    marker="o",
    linestyle="-",
    color="darkgreen"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(12), monthly_revenue["month_name"])
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
average_revenue = monthly_revenue["revenue"].mean()

percentage_above_average = (
    (peak_month["revenue"] - average_revenue) / average_revenue
) * 100

print(
    f"Q2: {peak_month['month_name']} was the peak month, "
    f"with revenue {percentage_above_average:.2f}% above the monthly average."
)

# ---Exercise 3---
plt.figure(figsize=(9, 5))

plt.hist(
    df["revenue"],
    bins=20,
    color="cornflowerblue",
    edgecolor="black"
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

skewness = df["revenue"].skew()

if skewness > 0.5:
    distribution = "right-skewed"
    explanation = "The median is more representative because high-value orders pull the mean upward."
elif skewness < -0.5:
    distribution = "left-skewed"
    explanation = "The median is more representative because low-value orders pull the mean downward."
else:
    distribution = "approximately symmetric"
    explanation = "The mean and median should provide relatively similar representations of a typical order."

print(
    f"Q3: The distribution is {distribution}. {explanation}"
)

# ---Exercise 4---
category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(10, 5))

plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="darkorange"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.show()

print("Q4: This chart identifies which product categories contribute the most to total revenue.")

# ---Exercise 5---
# Q1 uses Seaborn's sns.barplot instead of Matplotlib's plt.bar.
# Difference: Seaborn provides a cleaner default appearance
# with less code required to create the chart.

# ---Exercise 6---
region_stats = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_stats["average_order_value"] = (
    region_stats["total_revenue"] / region_stats["order_count"]
)

print("\nRevenue and Order Count by Region:")
print(region_stats.to_string(index=False))

# Identify region with the most orders
most_orders = region_stats.loc[region_stats["order_count"].idxmax()]

# Identify region with the highest average order value
highest_aov = region_stats.loc[
    region_stats["average_order_value"].idxmax()
]

print(
    f"\nRegion with the most orders: {most_orders['region']} "
    f"({most_orders['order_count']} orders)."
)

print(
    f"Region with the highest AOV: {highest_aov['region']} "
    f"(${highest_aov['average_order_value']:,.2f})."
)

# Q6 Answer:
# The region with the most orders is identified above.
# The region with the highest average order value is also identified above.