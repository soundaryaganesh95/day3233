# =================================================================
# PYTHON FUNDAMENTALS EXERCISES
# This script addresses fifteen fundamental programming tasks 
# covering print(), variables, data types, input(), and arithmetic.
# =================================================================

def run_all_exercises():
    # Helper function for separating exercises visually
    def print_separator(title):
        print("\n" + "=" * 50)
        print(f"--- {title} ---")
        print("=" * 50)
        
    # -----------------------------------------------------------------
    # 1. Print Your Name
    # -----------------------------------------------------------------
    print_separator("1. Print Your Name")
    print("Jane Gemini")

    # -----------------------------------------------------------------
    # 2. Print Multiple Lines
    # -----------------------------------------------------------------
    print_separator("2. Print Multiple Lines")
    print("""
Welcome to the Python Fundamentals Course!
This section demonstrates basic output techniques.
Learning to code starts here.
""")

    # -----------------------------------------------------------------
    # 3. Variable Assignment and Printing
    # -----------------------------------------------------------------
    print_separator("3. Variable Assignment and Printing")
    my_name = "Gemini AI"
    my_age = 1 
    my_favorite_color = "Deep Blue"
    
    print(f"Name: {my_name}")
    print(f"Age: {my_age}")
    print(f"Favorite Color: {my_favorite_color}")

    # -----------------------------------------------------------------
    # 4. Data Type Identification
    # -----------------------------------------------------------------
    print_separator("4. Data Type Identification (using type())")
    sample_string = "Hello"
    sample_integer = 100
    sample_float = 3.14159
    sample_boolean = True
    
    print(f"'{sample_string}' is of type: {type(sample_string)}")
    print(f"'{sample_integer}' is of type: {type(sample_integer)}")
    print(f"'{sample_float}' is of type: {type(sample_float)}")
    print(f"'{sample_boolean}' is of type: {type(sample_boolean)}")

    # -----------------------------------------------------------------
    # 5. Taking User Input
    # -----------------------------------------------------------------
    print_separator("5. Taking User Input")
    user_name = input("Please enter your name: ")
    print(f"Welcome to the interactive exercises, {user_name}!")

    # -----------------------------------------------------------------
    # 6. Sum of Two Numbers
    # -----------------------------------------------------------------
    print_separator("6. Sum of Two Numbers")
    try:
        num1_str = input("Enter the first whole number: ")
        num2_str = input("Enter the second whole number: ")
        
        # Convert strings to integers before adding
        num1 = int(num1_str)
        num2 = int(num2_str)
        
        sum_result = num1 + num2
        print(f"The sum of {num1} and {num2} is: {sum_result}")
    except ValueError:
        print("[ERROR] Please enter valid integers for the sum calculation.")

    # -----------------------------------------------------------------
    # 7. Data Type Conversion (String to Float)
    # -----------------------------------------------------------------
    print_separator("7. Data Type Conversion (String to Float)")
    try:
        data_input = input("Enter any number (e.g., 42): ")
        print(f"Initial type of input: {type(data_input)}")
        
        # Convert the string input to a float
        data_float = float(data_input)
        
        print(f"Value after conversion: {data_float}")
        print(f"New type after conversion: {type(data_float)}")
    except ValueError:
        print("[ERROR] Could not convert input to a float.")

    # -----------------------------------------------------------------
    # 8. Formatted Sentence Using f-strings
    # -----------------------------------------------------------------
    print_separator("8. Formatted Sentence Using f-strings")
    try:
        f_name = input("Enter your first name: ")
        f_age = int(input("Enter your current age: "))
        f_city = input("Enter your current city: ")
        
        print(f"\n{f_name} is {f_age} years old and currently lives in {f_city}.")
    except ValueError:
        print("[ERROR] Please ensure age is entered as a whole number.")

    # -----------------------------------------------------------------
    # 9. Area of a Rectangle
    # -----------------------------------------------------------------
    print_separator("9. Area of a Rectangle")
    try:
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        
        area = length * width
        
        # Display the result using an f-string
        print(f"\nRectangle Details:")
        print(f"Length: {length:.2f}, Width: {width:.2f}")
        print(f"The calculated area is: {area:.2f} square units.")
    except ValueError:
        print("[ERROR] Please enter valid numbers for length and width.")
        
    # =================================================================
    # NEW EXERCISES START HERE (10-15)
    # =================================================================
    
    # -----------------------------------------------------------------
    # 10. Printing a Receipt (Formatted Bill)
    # -----------------------------------------------------------------
    print_separator("10. Printing a Receipt (Formatted Bill)")
    try:
        bill_item = input("Enter item name: ")
        bill_quantity = int(input("Enter quantity: "))
        bill_price = float(input("Enter price per item: "))
        
        TAX_RATE = 0.05  # 5%
        
        subtotal = bill_quantity * bill_price
        tax_amount = subtotal * TAX_RATE
        final_total = subtotal + tax_amount
        
        print("\n" + "=" * 35)
        print(f"{'SALES RECEIPT':^35}")
        print("-" * 35)
        print(f"{'Item:':<15}{bill_item: >20}")
        print(f"{'Qty x Price:':<15}{bill_quantity} @ ${bill_price:,.2f}")
        print("-" * 35)
        print(f"{'Subtotal:':<15}${subtotal: >19,.2f}")
        print(f"{'Tax (5.0%):':<15}${tax_amount: >19,.2f}")
        print("=" * 35)
        print(f"{'TOTAL DUE:':<15}${final_total: >19,.2f}")
        print("=" * 35)
        
    except ValueError:
        print("[ERROR] Please enter valid numbers for quantity and price.")

    # -----------------------------------------------------------------
    # 11. Swap Two Variables
    # -----------------------------------------------------------------
    print_separator("11. Swap Two Variables (Without third variable)")
    try:
        swap_a = int(input("Enter value for A: "))
        swap_b = int(input("Enter value for B: "))
        
        print(f"Before Swap: A={swap_a}, B={swap_b}")
        
        # Pythonic way to swap variables
        swap_a, swap_b = swap_b, swap_a
        
        print(f"After Swap:  A={swap_a}, B={swap_b}")
    except ValueError:
        print("[ERROR] Please enter valid integers for swapping.")

    # -----------------------------------------------------------------
    # 12. Temperature Converter (Celsius to Fahrenheit)
    # -----------------------------------------------------------------
    print_separator("12. Temperature Converter (C to F)")
    try:
        celsius = float(input("Enter temperature in Celsius (°C): "))
        
        # Formula: F = (C * 9/5) + 32
        fahrenheit = (celsius * 9/5) + 32
        
        print(f"\n{celsius:.1f}°C is equal to {fahrenheit:.1f}°F.")
    except ValueError:
        print("[ERROR] Please enter a valid number for temperature.")

    # -----------------------------------------------------------------
    # 13. Simple Profile Display
    # -----------------------------------------------------------------
    print_separator("13. Simple Profile Display")
    p_name = input("Enter your name: ")
    p_age = input("Enter your age: ")
    p_height = input("Enter your height: ")
    p_hobby = input("Enter your favorite hobby: ")

    print("\n" + "*" * 40)
    print(f"{'PROFILE CARD':^40}")
    print("*" * 40)
    print(f"Name: {p_name}")
    print(f"Age: {p_age}")
    print(f"Height: {p_height}")
    print(f"Hobby: {p_hobby}")
    print("*" * 40)
    
    # -----------------------------------------------------------------
    # 14. Simple Report Card Generator
    # -----------------------------------------------------------------
    print_separator("14. Simple Report Card Generator")
    try:
        # Get student details
        student_name = input("Enter student name: ")
        student_class = input("Enter class/grade: ")
        
        # Get subject marks (must be integers)
        mark1 = int(input("Enter marks for Subject 1 (Max 100): "))
        mark2 = int(input("Enter marks for Subject 2 (Max 100): "))
        mark3 = int(input("Enter marks for Subject 3 (Max 100): "))
        
        # Calculations
        total_marks = mark1 + mark2 + mark3
        MAX_TOTAL = 300
        percentage = (total_marks / MAX_TOTAL) * 100
        
        # Print formatted report card
        print("\n" + "=" * 45)
        print(f"{'REPORT CARD':^45}")
        print("=" * 45)
        print(f"Name: {student_name:<30}")
        print(f"Class: {student_class:<29}")
        print("-" * 45)
        print(f"{'SUBJECT':<15} | {'MARKS':>5}")
        print("-" * 45)
        print(f"{'Subject 1':<15} | {mark1:>5}")
        print(f"{'Subject 2':<15} | {mark2:>5}")
        print(f"{'Subject 3':<15} | {mark3:>5}")
        print("-" * 45)
        print(f"{'TOTAL MARKS:':<15} | {total_marks:>5} / {MAX_TOTAL}")
        print(f"{'PERCENTAGE:':<15} | {percentage:>5.2f}%")
        print("=" * 45)
        
    except ValueError:
        print("[ERROR] Please ensure marks are entered as valid whole numbers.")
        
    # -----------------------------------------------------------------
    # 15. Simple Salary Slip Generator
    # -----------------------------------------------------------------
    print_separator("15. Simple Salary Slip Generator")
    try:
        # Constants
        TAX_RATE = 0.10  # 10% tax rate

        # Get employee details
        employee_name = input("Enter employee name: ")
        basic_salary = float(input("Enter basic monthly salary: "))
        allowances = float(input("Enter total monthly allowances (e.g., travel, housing): "))

        # Calculations
        gross_salary = basic_salary + allowances
        tax_deduction = gross_salary * TAX_RATE
        net_salary = gross_salary - tax_deduction

        # Print formatted salary slip
        print("\n" + "#" * 50)
        print(f"{'MONTHLY SALARY SLIP':^50}")
        print("#" * 50)
        print(f"{'Employee:':<20}{employee_name:>30}")
        print("-" * 50)
        print(f"{'EARNINGS':<20} | {'AMOUNT':>20}")
        print("-" * 50)
        print(f"{'Basic Salary:':<20} | ${basic_salary:>19,.2f}")
        print(f"{'Allowances:':<20} | ${allowances:>19,.2f}")
        print("-" * 50)
        print(f"{'GROSS SALARY:':<20} | ${gross_salary:>19,.2f}")
        print("-" * 50)
        print(f"{'DEDUCTIONS':<20} | {'AMOUNT':>20}")
        print("-" * 50)
        print(f"{f'Tax ({TAX_RATE*100:.0f}%):':<20} | ${tax_deduction:>19,.2f}")
        print("-" * 50)
        print(f"{'NET PAY:':<20} | ${net_salary:>19,.2f}")
        print("#" * 50)

    except ValueError:
        print("[ERROR] Please enter valid numbers for salary and allowances.")
        
    print("\n" + "=" * 50)
    print("--- ALL FIFTEEN EXERCISES COMPLETE ---")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    run_all_exercises()
