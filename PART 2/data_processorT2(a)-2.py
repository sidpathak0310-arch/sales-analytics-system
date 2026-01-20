def daily_sales_trend(transactions):
    """
    Analyzes sales trends by date

    Returns:
        dict: daily sales statistics sorted by date
    """

    daily_data = {}

    # Step 1: Aggregate data by date
    for tx in transactions:
        date = tx["Date"]
        revenue = tx["Quantity"] * tx["UnitPrice"]
        customer = tx["CustomerID"]

        if date not in daily_data:
            daily_data[date] = {
                "revenue": 0.0,
                "transaction_count": 0,
                "unique_customers": set()
            }

        daily_data[date]["revenue"] += revenue
        daily_data[date]["transaction_count"] += 1
        daily_data[date]["unique_customers"].add(customer)

    # Step 2: Convert customer sets to counts
    for date in daily_data:
        daily_data[date]["unique_customers"] = len(
            daily_data[date]["unique_customers"]
        )

    # Step 3: Sort chronologically by date
    sorted_daily_data = dict(sorted(daily_data.items()))

    return sorted_daily_data

def daily_sales_trend(transactions):