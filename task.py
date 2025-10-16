# =================================================================
# PYTHON FUNDAMENTALS EXERCISES
# This script addresses nine fundamental programming tasks 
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
        
    print("\n" + "=" * 50)
    print("--- ALL EXERCISES COMPLETE ---")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    run_all_exercises()
