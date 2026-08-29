import numpy as np


def get_summary_metrics(df):
    """Calculate the main summary metrics for the dataset."""

    metrics = {
        "total_sales": np.sum(df["Sales"].values),

        "total_profit": np.sum(df["Profit"].values),

        "total_orders": df["Order ID"].nunique(),

        "average_sale": np.mean(df["Sales"].values),

        "average_discount": np.mean(df["Discount"].values)
    }

    return metrics


def sales_by_category(df):
    """Calculate total sales for each product category."""

    return (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )


def sales_by_sub_category(df):
    """Calculate total sales for each sub-category."""

    return (
        df.groupby("Sub-Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )


def profit_by_sub_category(df):
    """Calculate total profit for each sub-category."""

    return (
        df.groupby("Sub-Category")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )


def sales_by_region(df):
    """Calculate total sales for each region."""

    return (
        df.groupby("Region")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )


def sales_by_state(df, top_n=10):
    """Return the top states by total sales."""

    return (
        df.groupby("State")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )


def monthly_sales_trend(df):
    """Calculate total sales for each month."""

    monthly = df.copy()

    monthly["Order Month"] = (
        monthly["Order Date"]
        .dt.to_period("M")
    )

    trend = (
        monthly.groupby("Order Month")["Sales"]
        .sum()
    )

    trend.index = trend.index.to_timestamp()

    return trend


def top_customers(df, top_n=10):
    """Return the top customers by total sales."""

    return (
        df.groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )
