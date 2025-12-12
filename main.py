#!/usr/bin/env python3

from models import Calculator
from utils import display_menu, get_user_choice, get_number_input

def main():
    """Main application loop for the Simple Calculator."""
    calculator = Calculator()
    
    print("Welcome to Simple Calculator!")
    print("=" * 30)
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == '6':
            print("Thank you for using Simple Calculator!")
            break
        elif choice == '5':
            calculator.display_history()
        elif choice in ['1', '2', '3', '4']:
            try:
                num1 = get_number_input("Enter first number: ")
                num2 = get_number_input("Enter second number: ")
                
                if choice == '1':
                    result = calculator.add(num1, num2)
                elif choice == '2':
                    result = calculator.subtract(num1, num2)
                elif choice == '3':
                    result = calculator.multiply(num1, num2)
                elif choice == '4':
                    result = calculator.divide(num1, num2)
                
                print(f"Result: {result}")
                
            except ValueError as e:
                print(f"Error: {e}")
            except ZeroDivisionError as e:
                print(f"Error: {e}")
        else:
            print("Invalid choice. Please try again.")
        
        print()

if __name__ == "__main__":
    main()