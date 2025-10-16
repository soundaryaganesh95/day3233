# This script prompts the user for personal information (name, age, height)
# and displays the details in a structured, formatted profile card.

def print_user_details():
    """
    Prompts the user for name, age, and height, then prints the details
    in a well-formatted ASCII card.
    """
    
    print("--- User Data Entry ---")
    
    # 1. Get user input
    name = input("Please enter your full name: ")
    
    # Using a try/except block to ensure age and height are entered as numbers
    try:
        # Convert input string to integer
        age = int(input("Please enter your age (in years): "))
        
        # Convert input string to float (using meters for height)
        height = float(input("Please enter your height (in meters, e.g., 1.75): "))
    except ValueError:
        print("\n[ERROR] Invalid input for age or height. Please ensure you enter numbers.")
        return # Exit the function if input is invalid

    # 2. Define Formatting Constants
    CARD_WIDTH = 50
    BORDER_CHAR = "="
    
    border = BORDER_CHAR * CARD_WIDTH
    
    # 3. Print Formatted Output
    print("\n" + border)
    print(f"{BORDER_CHAR}{' USER PROFILE CARD ':^{CARD_WIDTH - 2}}{BORDER_CHAR}")
    print(border)

    # Name Line: Left-aligned label, left-aligned value
    print(f"{BORDER_CHAR} {'Name:':<15} {name:<{CARD_WIDTH - 18}}{BORDER_CHAR}")
    
    # Age Line: Display age and units
    # The empty string '' is used as the value to be padded by spaces, 
    # filling the remaining width dynamically.
    print(f"{BORDER_CHAR} {'Age:':<15} {age} years{'':<{CARD_WIDTH - 24}}{BORDER_CHAR}")
    
    # Height Line: Format height to two decimal places
    # The empty string '' is used as the value to be padded by spaces.
    print(f"{BORDER_CHAR} {'Height:':<15} {height:.2f} meters{'':<{CARD_WIDTH - 27}}{BORDER_CHAR}")

    print(border + "\n")

if __name__ == "__main__":
    print_user_details()
