def customer_analysis(transactions):
    """
    Analyzes customer purchase patterns
    Returns: dictionary of customer statistics sorted by total_spent descending
    """
    temp_stats = {}

    # 1. Aggregate Data
    for t in transactions:
        c_id = t['CustomerID']
        p_name = t['ProductName']
        amount = t['Quantity'] * t['UnitPrice']

        if c_id not in temp_stats:
            # Initialize entry for new customer
            temp_stats[c_id] = {
                'total_spent': 0.0,
                'purchase_count': 0,
                'products_set': set() # Use a set to keep products unique
            }
        
        # Update aggregates
        temp_stats[c_id]['total_spent'] += amount
        temp_stats[c_id]['purchase_count'] += 1
        temp_stats[c_id]['products_set'].add(p_name)

    # 2. Finalize Calculations (Average & Formats)
    final_list = []
    for c_id, stats in temp_stats.items():
        # Calculate Average Order Value
        avg_val = stats['total_spent'] / stats['purchase_count']
        
        # Structure the data exactly as requested
        customer_data = {
            'total_spent': stats['total_spent'],
            'purchase_count': stats['purchase_count'],
            'avg_order_value': round(avg_val, 2), # Round for cleaner output
            'products_bought': list(stats['products_set']) # Convert set back to list
        }
        final_list.append((c_id, customer_data))

    # 3. Sort by total_spent descending
    # We sort the list of tuples based on the 'total_spent' key inside the dictionary
    final_list.sort(key=lambda item: item[1]['total_spent'], reverse=True)

    # 4. Convert back to dictionary (preserves order in Python 3.7+)
    sorted_results = {k: v for k, v in final_list}

    return sorted_results