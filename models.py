from datetime import datetime

# In-memory storage for calculation history
calculation_history = []

class Calculator:
    """Simple calculator class with history tracking."""
    
    def __init__(self):
        self.history = calculation_history
    
    def _record_calculation(self, operation, num1, num2, result):
        """Record a calculation in the history."""
        record = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'operation': operation,
            'operand1': num1,
            'operand2': num2,
            'result': result,
            'expression': f"{num1} {operation} {num2} = {result}"
        }
        self.history.append(record)
    
    def add(self, num1, num2):
        """Add two numbers."""
        result = num1 + num2
        self._record_calculation('+', num1, num2, result)
        return result
    
    def subtract(self, num1, num2):
        """Subtract second number from first number."""
        result = num1 - num2
        self._record_calculation('-', num1, num2, result)
        return result
    
    def multiply(self, num1, num2):
        """Multiply two numbers."""
        result = num1 * num2
        self._record_calculation('*', num1, num2, result)
        return result
    
    def divide(self, num1, num2):
        """Divide first number by second number."""
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = num1 / num2
        self._record_calculation('/', num1, num2, result)
        return result
    
    def get_history(self):
        """Get calculation history."""
        return self.history.copy()
    
    def display_history(self):
        """Display calculation history."""
        if not self.history:
            print("No calculations performed yet.")
            return
        
        print("Calculation History:")
        print("-" * 50)
        for i, record in enumerate(self.history, 1):
            print(f"{i}. {record['timestamp']} - {record['expression']}")
    
    def clear_history(self):
        """Clear calculation history."""
        self.history.clear()