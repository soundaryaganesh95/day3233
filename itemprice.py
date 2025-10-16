# This script calculates the total bill for a single item purchase, 
# including sales tax, based on user-provided price and quantity.

def calculate_and_print_bill():
    """
    Prompts the user for item price and quantity, calculates the final bill
    (subtotal, tax, total), and prints a formatted invoice.
    """
    
    # 1. Constants
    TAX_RATE = 0.075  # 7.5% sales tax
    
    print("--- Simple Invoice Calculator ---")
    
    # 2. Get user input
    try:
        item_price = float(input("Enter the item price (e.g., 15.99): $"))
        quantity = int(input("Enter the quantity: "))
    except ValueError:
        print("\n[ERROR] Invalid input. Please ensure you enter numbers for price and quantity.")
        return # Exit the function if input is invalid

    # 3. Calculations
    subtotal = item_price * quantity
    sales_tax = subtotal * TAX_RATE
    total_bill = subtotal + sales_tax
    
    # 4. Formatting Constants
    INVOICE_WIDTH = 40
    SEPARATOR_CHAR = "-"
    
    separator = SEPARATOR_CHAR * INVOICE_WIDTH
    
    # 5. Print Formatted Invoice
    print("\n" + separator)
    print(f"{'INVOICE':^{INVOICE_WIDTH}}")
    print(separator)
    
    # Item Details
    print(f"Item Price:\t\t${item_price:,.2f}")
    print(f"Quantity:\t\t{quantity}")
    print(separator)
    
    # Financial Summary
    print(f"{'Subtotal:':<30} ${subtotal:7,.2f}")
    print(f"Tax ({TAX_RATE*100:.1f}%):{'':<21} ${sales_tax:7,.2f}")
    print(SEPARATOR_CHAR * (INVOICE_WIDTH // 2) + "------" + SEPARATOR_CHAR * (INVOICE_WIDTH // 2 - 6))

    # Total
    print(f"{'TOTAL DUE:':<30} ${total_bill:7,.2f}")
    print(separator + "\n")

if __name__ == "__main__":
    calculate_and_print_bill()
