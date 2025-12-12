def display_menu():
    """Display the main menu options."""
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. View History")
    print("6. Exit")

def get_user_choice():
    """Get user's menu choice."""
    while True:
        choice = input("Enter your choice (1-6): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        print("Invalid choice. Please enter a number between 1 and 6.")

def get_number_input(prompt):
    """Get numeric input from user with validation."""
    while True:
        try:
            value = input(prompt).strip()
            if value == '':
                raise ValueError("Input cannot be empty")
            
            # Try to convert to float first
            num = float(value)
            
            # If it's a whole number, return as int
            if num.is_integer():
                return int(num)
            return num
            
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def format_number(num):
    """Format number for display (remove unnecessary decimal places)."""
    if num is None:
        return "0"
    if isinstance(num, float) and num.is_integer():
        return str(int(num))
    elif isinstance(num, float):
        return f"{num:.6g}"  # Remove trailing zeros
    return str(num)

def validate_operation(operation):
    """Validate if operation is supported."""
    valid_operations = ['+', '-', '*', '/']
    return operation in valid_operations