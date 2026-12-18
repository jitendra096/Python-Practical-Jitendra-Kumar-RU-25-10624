# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 5
# Question Number: 5.3 - Executive Business Analytics Dashboard

import matplotlib.pyplot as plt
import numpy as np


def main():
    np.random.seed(10)

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 135, 150, 145, 165, 180, 175, 190, 210, 225, 240, 260])
    expenses = np.array([85, 90, 95, 98, 102, 110, 108, 115, 122, 130, 138, 145])
    profit = revenue - expenses
    ad_spend = np.array([12, 14, 18, 15, 20, 24, 22, 26, 30, 32, 35, 38])

    categories = ["Electronics", "Furniture", "Apparel", "Stationery", "Accessories"]
    category_sales = [820, 540, 410, 230, 195]

    order_values = np.random.normal(loc=2500, scale=600, size=250)

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    fig.suptitle("Executive Business Analytics Dashboard — 2026", fontsize=16, fontweight="bold", y=0.98)

    # 1. Line Plot: Revenue vs Expenses
    axes[0, 0].plot(months, revenue, marker="o", linewidth=2.2, color="#1f77b4", label="Revenue")
    axes[0, 0].plot(months, expenses, marker="s", linewidth=2.2, color="#d62728", label="Expenses")
    axes[0, 0].set_title("Monthly Revenue vs. Expenses", fontweight="bold")
    axes[0, 0].set_ylabel("Amount (in Rs. Thousands)")
    axes[0, 0].legend()
    axes[0, 0].tick_params(axis="x", rotation=30)

    # 2. Scatter Plot: Ad Spend vs Profit
    axes[0, 1].scatter(ad_spend, profit, color="#2ca02c", s=80, alpha=0.85, edgecolors="black")
    axes[0, 1].set_title("Advertising Spend vs. Monthly Profit", fontweight="bold")
    axes[0, 1].set_xlabel("Ad Spend (Rs. Thousands)")
    axes[0, 1].set_ylabel("Profit (Rs. Thousands)")

    # 3. Bar Chart: Category-wise Sales
    colors = ["#1f4e79", "#2e75b6", "#5b9bd5", "#9dc3e6", "#bdd7ee"]
    bars = axes[1, 0].bar(categories, category_sales, color=colors, edgecolor="black", linewidth=0.6)
    axes[1, 0].set_title("Category-wise Annual Sales", fontweight="bold")
    axes[1, 0].set_ylabel("Total Sales (Rs. Thousands)")
    axes[1, 0].tick_params(axis="x", rotation=15)
    for bar in bars:
        h = bar.get_height()
        axes[1, 0].text(bar.get_x() + bar.get_width() / 2, h + 12, f"{h}", ha="center", va="bottom", fontsize=9)

    # 4. Histogram: Order-Value Distribution
    axes[1, 1].hist(order_values, bins=18, color="#7f55a3", edgecolor="white", alpha=0.9)
    axes[1, 1].set_title("Order-Value Distribution", fontweight="bold")
    axes[1, 1].set_xlabel("Order Value (Rs.)")
    axes[1, 1].set_ylabel("Frequency")

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig("dashboard.png", dpi=150)
    plt.close()
    print("Dashboard saved successfully as 'dashboard.png'.")


if __name__ == "__main__":
    main()
