def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries
    """
    cleaned_records = []

    for line in raw_lines:
        # 1. Strip whitespace
        line = line.strip()
        
        # Skip empty lines
        if not line:
            continue

        # 2. Split by pipe delimiter '|'
        parts = line.split('|')

        # 3. Skip rows with incorrect number of fields
        # We expect 8 fields: TransactionID, Date, ProductID, ProductName, Quantity, UnitPrice, CustomerID, Region
        if len(parts) != 8:
            continue

        # Unpack the parts for easier handling
        t_id, date, p_id, p_name, qty_str, price_str, c_id, region = parts

        try:
            # 4. Handle commas within ProductName (remove them)
            # [Requirement: Handle commas within ProductName]
            p_name = p_name.replace(',', '')

            # 5. Remove commas from numeric fields
            # [Requirement: Remove commas from numeric fields]
            qty_clean = qty_str.replace(',', '')
            price_clean = price_str.replace(',', '')

            # 6. Convert types
            # [Requirement: Convert Quantity to int]
            quantity = int(qty_clean)
            
            # [Requirement: Convert UnitPrice to float]
            unit_price = float(price_clean)

            # 7. Construct the dictionary
            record = {
                'TransactionID': t_id,
                'Date': date,
                'ProductID': p_id,
                'ProductName': p_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': c_id,
                'Region': region
            }

            cleaned_records.append(record)

        except ValueError:
            # Skip rows where conversion fails (e.g., non-numeric strings in number fields)
            continue

    return cleaned_records

# --- Example Usage (How to run it) ---
if __name__ == "__main__":
    # Simulating reading from the file
    try:
        with open('sales_data.txt', 'r', encoding='utf-8', errors='replace') as f:
            # Read all lines
            all_lines = f.readlines()
            
            # Skip the header line (index 0) and pass the rest to the function
            data = parse_transactions(all_lines[1:])
            
            # Print first 3 records to verify
            print(f"Successfully parsed {len(data)} records.")
            for row in data[:3]:
                print(row)
                
    except FileNotFoundError:
        print("File not found. Make sure 'sales_data.txt' exists.")




