def find_peak_sales_day(transactions):
    """
    Identifies the date with highest revenue

    Returns:
        tuple: (date, revenue, transaction_count)
    """

    daily_summary = {}

    # Aggregate revenue and transaction count by date
    for tx in transactions:
        date = tx["Date"]
        revenue = tx["Quantity"] * tx["UnitPrice"]

        if date not in daily_summary:
            daily_summary[date] = {
                "revenue": 0.0,
                "transaction_count": 0
            }

        daily_summary[date]["revenue"] += revenue
        daily_summary[date]["transaction_count"] += 1

    # Find the date with maximum revenue
    peak_date, stats = max(
        daily_summary.items(),
        key=lambda item: item[1]["revenue"]
    )

    return (peak_date, stats["revenue"], stats["transaction_count"])