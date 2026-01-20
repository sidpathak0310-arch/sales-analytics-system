from email import utils


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters
    Returns: tuple (valid_transactions, invalid_count, filter_summary)
    """
    
    # --- 1. INITIALIZE COUNTERS ---
    total_input = len(transactions)
    invalid_count = 0
    filtered_by_region_count = 0
    filtered_by_amount_count = 0
    
    valid_pool = []   # Holds records that pass validation
    final_result = [] # Holds records that pass validation AND filters

    # --- 2. VALIDATION PHASE ---
    for row in transactions:
        is_valid = True

        # Rule: Quantity and UnitPrice must be > 0
        if row['Quantity'] <= 0 or row['UnitPrice'] <= 0:
            is_valid = False
        
        # Rule: TransactionID must start with 'T'
        if not str(row['TransactionID']).startswith('T'):
            is_valid = False
            
        # Rule: ProductID must start with 'P'
        if not str(row['ProductID']).startswith('P'):
            is_valid = False
            
        # Rule: CustomerID must start with 'C'
        if not str(row['CustomerID']).startswith('C'):
            is_valid = False

        # Rule: All required fields must be present (no None or empty strings)
        required_keys = ['TransactionID', 'ProductID', 'CustomerID', 'Region']
        for key in required_keys:
            if not row.get(key):
                is_valid = False
                break

        if is_valid:
            valid_pool.append(row)
        else:
            invalid_count += 1

    # --- 3. FILTER DISPLAY ---
    # (Requirement: Print available regions and amount range before filtering)
    if valid_pool:
        unique_regions = sorted(list(set(r['Region'] for r in valid_pool)))
        amounts = [r['Quantity'] * r['UnitPrice'] for r in valid_pool]
        min_avail = min(amounts) if amounts else 0
        max_avail = max(amounts) if amounts else 0
        
        print("\n--- Data Statistics ---")
        print(f"Available Regions: {', '.join(unique_regions)}")
        print(f"Transaction Amount Range: ${min_avail:,.2f} to ${max_avail:,.2f}")

    # --- 4. FILTERING PHASE ---
    current_data = valid_pool

    # Apply Region Filter
    if region:
        before_n = len(current_data)
        current_data = [r for r in current_data if r['Region'] == region]
        filtered_by_region_count = before_n - len(current_data)
        print(f"Filter applied (Region='{region}'): {len(current_data)} records remain.")

    # Apply Amount Range Filter
    if min_amount is not None or max_amount is not None:
        before_n = len(current_data)
        temp_list = []
        for r in current_data:
            total = r['Quantity'] * r['UnitPrice']
            
            # Check min constraint
            if min_amount is not None and total < min_amount:
                continue
            # Check max constraint
            if max_amount is not None and total > max_amount:
                continue
            
            temp_list.append(r)
        
        current_data = temp_list
        filtered_by_amount_count = before_n - len(current_data)
        print(f"Filter applied (Amount limits): {len(current_data)} records remain.")

    final_result = current_data

    # --- 5. SUMMARY ---
    filter_summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region_count,
        'filtered_by_amount': filtered_by_amount_count,
        'final_count': len(final_result)
    }

    return final_result, invalid_count, filter_summary


