# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 4
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np


def main():
    np.random.seed(42)

    print("=" * 65)
    print("  NUMPY 30-DAY STORE SALES MATRIX ANALYZER")
    print("=" * 65)

    # Create 1D array of 120 values and reshape
    raw_1d = np.random.uniform(100, 1000, size=120)
    sales_matrix = raw_1d.reshape(30, 4)          # (30 days, 4 stores)
    weekly_view = sales_matrix.reshape(3, 10, 4)  # (3 ten-day blocks, 10 days, 4 stores)

    stores = ["North", "South", "East", "West"]

    print(f"Original 1D shape : {raw_1d.shape}")
    print(f"Matrix 2D shape   : {sales_matrix.shape}")
    print(f"Weekly 3D shape   : {weekly_view.shape}")

    # Inject invalid negative values and replace with masked median
    sales_matrix[4, 2] = -50.0
    sales_matrix[19, 0] = -10.0
    valid_mask = sales_matrix >= 0
    valid_median = np.median(sales_matrix[valid_mask])
    sales_cleaned = np.where(valid_mask, sales_matrix, valid_median)
    print(f"\nReplaced 2 invalid negative entries with median: {valid_median:.2f}")

    # Column-wise (per store) stats
    print("\n--- STORE-WISE STATISTICS ---")
    col_sum = sales_cleaned.sum(axis=0)
    col_mean = sales_cleaned.mean(axis=0)
    col_std = sales_cleaned.std(axis=0)
    col_peak_day = sales_cleaned.argmax(axis=0) + 1

    for i, name in enumerate(stores):
        print(
            f"{name:<6} | Sum: {col_sum[i]:9.2f} | Mean: {col_mean[i]:6.2f} | "
            f"Std: {col_std[i]:6.2f} | Peak Day: Day {col_peak_day[i]}"
        )

    # Row-wise (daily) top day
    daily_totals = sales_cleaned.sum(axis=1)
    best_day = int(np.argmax(daily_totals)) + 1
    print(f"\nBest Overall Day : Day {best_day} (Total: {daily_totals[best_day - 1]:.2f})")

    # Slicing: First 5 days of Store East (index 2)
    print("\nFirst 5 days for East Store:", np.round(sales_cleaned[:5, 2], 2))

    # Boolean indexing: Outliers above 90th percentile
    p90 = np.percentile(sales_cleaned, 90)
    outliers = sales_cleaned[sales_cleaned > p90]
    print(f"90th Percentile Threshold : {p90:.2f}")
    print(f"Number of Outliers (>P90) : {outliers.size}")
    print("Sample Outliers           :", np.round(outliers[:6], 2))

    # Broadcasting: percentage share per day
    pct_share = (sales_cleaned / daily_totals[:, np.newaxis]) * 100
    print("\nDay 1 Percentage Share across stores:", np.round(pct_share[0], 2))


if __name__ == "__main__":
    main()
