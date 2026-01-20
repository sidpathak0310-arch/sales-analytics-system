def region_wise_sales(transactions):
    """
    Analyzes sales by region

    Returns:
        dict: region-wise sales statistics
    """

    region_data = {}
    grand_total = 0.0

    # Step 1: Aggregate sales and count per region
    for tx in transactions:
        region = tx["Region"]
        sale_amount = tx["Quantity"] * tx["UnitPrice"]
        grand_total += sale_amount

        if region not in region_data:
            region_data[region] = {
                "total_sales": 0.0,
                "transaction_count": 0
            }

        region_data[region]["total_sales"] += sale_amount
        region_data[region]["transaction_count"] += 1

    # Step 2: Calculate percentage contribution
    for region in region_data:
        percentage = (region_data[region]["total_sales"] / grand_total) * 100
        region_data[region]["percentage"] = round(percentage, 2)

    # Step 3: Sort by total_sales (descending)
    sorted_region_data = dict(
        sorted(
            region_data.items(),
            key=lambda item: item[1]["total_sales"],
            reverse=True
        )
    )

    return sorted_region_data