import os

import matplotlib.pyplot as plt

from src.data_loader import get_project_root


def get_output_path(filename):
    """Return the path for a visualization output file."""

    output_folder = os.path.join(
        get_project_root(),
        "visualizations"
    )

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    return os.path.join(
        output_folder,
        filename
    )


def plot_sales_by_category(category_totals):
    """Create a bar chart of sales by category."""

    plt.figure(figsize=(8, 5))

    plt.bar(
        category_totals.index,
        category_totals.values,
        color="#6C5CE7"
    )

    plt.title("Total Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_by_category.png"),
        dpi=150
    )

    plt.close()


def plot_sales_by_subcategory(subcat_totals):
    """Create a horizontal bar chart of sales by sub-category."""

    plt.figure(figsize=(9, 6))

    plt.barh(
        subcat_totals.index,
        subcat_totals.values,
        color="#00B894"
    )

    plt.title("Total Sales by Sub-Category")
    plt.xlabel("Total Sales")
    plt.ylabel("Sub-Category")

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_by_subcategory.png"),
        dpi=150
    )

    plt.close()


def plot_sales_trend(trend):
    """Create a line chart showing monthly sales."""

    plt.figure(figsize=(9, 5))

    plt.plot(
        trend.index,
        trend.values,
        marker="o",
        color="#0984E3"
    )

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_trend.png"),
        dpi=150
    )

    plt.close()


def plot_sales_by_region(region_totals):
    """Create a bar chart of sales by region."""

    plt.figure(figsize=(7, 5))

    plt.bar(
        region_totals.index,
        region_totals.values,
        color="#FDCB6E"
    )

    plt.title("Total Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_by_region.png"),
        dpi=150
    )

    plt.close()


def plot_sales_by_state(state_totals):
    """Create a horizontal bar chart of the top states by sales."""

    plt.figure(figsize=(9, 6))

    plt.barh(
        state_totals.index,
        state_totals.values,
        color="#74B9FF"
    )

    plt.title("Top 10 States by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("State")

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_by_state.png"),
        dpi=150
    )

    plt.close()


def plot_top_customers(customer_totals):
    """Create a horizontal bar chart of the top customers."""

    plt.figure(figsize=(9, 6))

    plt.barh(
        customer_totals.index,
        customer_totals.values,
        color="#E17055"
    )

    plt.title("Top 10 Customers by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Customer")

    plt.tight_layout()

    plt.savefig(
        get_output_path("top_customers.png"),
        dpi=150
    )

    plt.close()


def plot_discount_vs_profit(df):
    """Create a scatter plot showing discount versus profit."""

    plt.figure(figsize=(7, 5))

    plt.scatter(
        df["Discount"],
        df["Profit"],
        alpha=0.4,
        color="#D63031"
    )

    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")

    plt.tight_layout()

    plt.savefig(
        get_output_path("discount_vs_profit.png"),
        dpi=150
    )

    plt.close()


def plot_sales_distribution(df):
    """Create a histogram showing the distribution of sales."""

    plt.figure(figsize=(7, 5))

    plt.hist(
        df["Sales"],
        bins=30,
        color="#6C5CE7"
    )

    plt.title("Distribution of Sale Amounts")
    plt.xlabel("Sales")
    plt.ylabel("Number of Orders")

    plt.tight_layout()

    plt.savefig(
        get_output_path("sales_distribution.png"),
        dpi=150
    )

    plt.close()
