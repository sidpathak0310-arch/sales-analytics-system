from file_handler import read_sales_data
from utils.parser import parse_transactions
from utils.validator import validate_and_filter
from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)
from utils.report_generator import generate_sales_report


def main():
    """
    Main execution function for Sales Analytics System
    """

    try:
        print("=" * 40)
        print("SALES ANALYTICS SYSTEM")
        print("=" * 40)

        # ------------------ STEP 1 ------------------
        print("\n[1/10] Reading sales data...")
        raw_lines = read_sales_data("sales_data.txt")
        print(f"✓ Successfully read {len(raw_lines)} transactions")

        # ------------------ STEP 2 ------------------
        print("\n[2/10] Parsing and cleaning data...")
        parsed_transactions = parse_transactions(raw_lines)
        print(f"✓ Parsed {len(parsed_transactions)} records")

        # ------------------ STEP 3 ------------------
        print("\n[3/10] Filter Options Available:")

        amounts = [
            tx["Quantity"] * tx["UnitPrice"]
            for tx in parsed_transactions
            if "Quantity" in tx and "UnitPrice" in tx
        ]

        regions = sorted({tx["Region"] for tx in parsed_transactions if "Region" in tx})

        min_amt = min(amounts) if amounts else 0
        max_amt = max(amounts) if amounts else 0

        print(f"Regions: {', '.join(regions)}")
        print(f"Amount Range: ₹{int(min_amt)} - ₹{int(max_amt)}")

        choice = input("\nDo you want to filter data? (y/n): ").strip().lower()

        region_filter = None
        min_filter = None
        max_filter = None

        if choice == "y":
            region_filter = input("Enter region (or press Enter to skip): ").strip() or None

            min_val = input("Enter minimum amount (or press Enter to skip): ").strip()
            max_val = input("Enter maximum amount (or press Enter to skip): ").strip()

            min_filter = float(min_val) if min_val else None
            max_filter = float(max_val) if max_val else None

        # ------------------ STEP 4 ------------------
        print("\n[4/10] Validating transactions...")
        valid_transactions, invalid_count, summary = validate_and_filter(
            parsed_transactions,
            region=region_filter,
            min_amount=min_filter,
            max_amount=max_filter
        )

        print(f"✓ Valid: {len(valid_transactions)} | Invalid: {invalid_count}")

        # ------------------ STEP 5 ------------------
        print("\n[5/10] Analyzing sales data...")
        calculate_total_revenue(valid_transactions)
        region_wise_sales(valid_transactions)
        top_selling_products(valid_transactions)
        customer_analysis(valid_transactions)
        daily_sales_trend(valid_transactions)
        find_peak_sales_day(valid_transactions)
        low_performing_products(valid_transactions)
        print("✓ Analysis complete")

        # ------------------ STEP 6 ------------------
        print("\n[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"✓ Fetched {len(api_products)} products")

        # ------------------ STEP 7 ------------------
        print("\n[7/10] Enriching sales data...")
        product_mapping = create_product_mapping(api_products)
        enriched_transactions = enrich_sales_data(valid_transactions, product_mapping)

        enriched_count = sum(1 for tx in enriched_transactions if tx["API_Match"])
        success_rate = (enriched_count / len(enriched_transactions)) * 100 if enriched_transactions else 0

        print(f"✓ Enriched {enriched_count}/{len(enriched_transactions)} transactions ({success_rate:.1f}%)")

        # ------------------ STEP 8 ------------------
        print("\n[8/10] Saving enriched data...")
        save_enriched_data(enriched_transactions)
        print("✓ Saved to: data/enriched_sales_data.txt")

        # ------------------ STEP 9 ------------------
        print("\n[9/10] Generating report...")
        generate_sales_report(valid_transactions, enriched_transactions)
        print("✓ Report saved to: output/sales_report.txt")

        # ------------------ STEP 10 ------------------
        print("\n[10/10] Process Complete!")
        print("=" * 40)

    except Exception as error:
        print("\n❌ An error occurred!")
        print("Reason:", error)
        print("Please check input files or try again.")


if __name__ == "__main__":
    main()