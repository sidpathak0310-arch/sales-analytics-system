def calculate_total_revenue(transactions):
    """
    Calculates total revenue from all transactions

    Returns:
        float: total revenue
    """

    total_revenue = 0.0

    for tx in transactions:
        total_revenue += tx["Quantity"] * tx["UnitPrice"]

    return total_revenue

