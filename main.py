import os

from src.data_loader import load_data, get_project_root

from src.cleaning import inspect_data, clean_data, validate_cleaned_data

from src.analysis import (
    get_summary_metrics,
    sales_by_category,
    sales_by_sub_category,
    profit_by_sub_category,
    sales_by_region,
    sales_by_state,
    monthly_sales_trend,
    top_customers
)

from src.visualizations import (
    plot_sales_by_category,
    plot_sales_by_subcategory,
    plot_sales_trend,
    plot_sales_by_region,
    plot_sales_by_state,
    plot_top_customers,
    plot_discount_vs_profit,
    plot_sales_distribution
)


def print_summary(metrics):
    """Print the main sales summary metrics."""

    print("")
    print("SALES OVERVIEW")
    print("-" * 40)

    print("Total Sales:", round(metrics["total_sales"], 2))
    print("Total Profit:", round(metrics["total_profit"], 2))
    print("Total Orders:", metrics["total_orders"])
    print("Average Sale Amount:", round(metrics["average_sale"], 2))
    print("Average Discount:", round(metrics["average_discount"], 3))


def build_insights(
    category_totals,
    region_totals,
    trend,
    top_cust,
    subcat_profit
):
    """Build key insights from the analysis results."""

    insights = []

    if not category_totals.empty:
        top_category = category_totals.idxmax()
        top_category_sales = category_totals.max()

        insights.append(
            "Top performing category: "
            + str(top_category)
            + " with total sales of "
            + str(round(top_category_sales, 2))
        )

    if not region_totals.empty:
        top_region = region_totals.idxmax()
        top_region_sales = region_totals.max()

        insights.append(
            "Top performing region: "
            + str(top_region)
            + " with total sales of "
            + str(round(top_region_sales, 2))
        )

    if not trend.empty:
        best_month = trend.idxmax()
        best_month_sales = trend.max()

        insights.append(
            "Best sales month: "
            + best_month.strftime("%B %Y")
            + " with total sales of "
            + str(round(best_month_sales, 2))
        )

    if not top_cust.empty:
        top_customer = top_cust.idxmax()
        top_customer_sales = top_cust.max()

        insights.append(
            "Top customer by sales: "
            + str(top_customer)
            + " with total sales of "
            + str(round(top_customer_sales, 2))
        )

    if not subcat_profit.empty:
        lowest_profit_subcat = subcat_profit.idxmin()
        lowest_profit = subcat_profit.min()

        insights.append(
            "Lowest profit sub-category: "
            + str(lowest_profit_subcat)
            + " with total profit of "
            + str(round(lowest_profit, 2))
        )

    return insights


def save_insights(insights, path):
    """Save generated insights to a text file."""

    try:
        with open(path, "w", encoding="utf-8") as file:
            for line in insights:
                file.write(line + "\n")

    except OSError as error:
        print("Error: could not save insights to file.")
        print("Details:", error)


def main():
    """Run the complete data analysis workflow."""

    # Load data
    df = load_data("raw_sales_data.csv")

    if df is None:
        print("Could not load the dataset. Exiting.")
        return

    # Inspect original data
    inspect_data(df)

    # Clean data
    df = clean_data(df)

    # Validate cleaned data
    validate_cleaned_data(df)

    # Display cleaned dataset information
    print("")
    print("DATA AFTER CLEANING")
    print("-" * 40)
    print("Shape:", df.shape)
    print("Missing values remaining:", df.isnull().sum().sum())
    print("Duplicate rows remaining:", df.duplicated().sum())

    # Summary metrics
    metrics = get_summary_metrics(df)
    print_summary(metrics)

    # Analysis
    category_totals = sales_by_category(df)
    subcat_totals = sales_by_sub_category(df)
    subcat_profit = profit_by_sub_category(df)
    region_totals = sales_by_region(df)
    state_totals = sales_by_state(df)
    trend = monthly_sales_trend(df)
    top_cust = top_customers(df)

    # Create visualizations
    plot_sales_by_category(category_totals)
    plot_sales_by_subcategory(subcat_totals)
    plot_sales_by_region(region_totals)
    plot_sales_by_state(state_totals)
    plot_sales_trend(trend)
    plot_top_customers(top_cust)
    plot_discount_vs_profit(df)
    plot_sales_distribution(df)

    # Build insights
    insights = build_insights(
        category_totals,
        region_totals,
        trend,
        top_cust,
        subcat_profit
    )

    print("")
    print("KEY INSIGHTS")
    print("-" * 40)

    for line in insights:
        print("-", line)

    # Save insights
    insights_path = os.path.join(
        get_project_root(),
        "insights_summary.txt"
    )

    save_insights(insights, insights_path)

    print("")
    print("Charts saved in the visualizations folder.")
    print("Insights saved to insights_summary.txt")


if __name__ == "__main__":
    main()
    
