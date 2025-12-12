import pytest
from models import Calculator, calculation_history
from utils import format_number, validate_operation, get_number_input
from io import StringIO
import sys

@pytest.fixture
def calculator():
    """Create a fresh calculator instance for each test."""
    calculation_history.clear()
    return Calculator()

def test_addition(calculator):
    """Test addition operation."""
    result = calculator.add(5, 3)
    assert result == 8
    assert len(calculator.get_history()) == 1
    assert calculator.get_history()[0]['expression'] == '5 + 3 = 8'

def test_subtraction(calculator):
    """Test subtraction operation."""
    result = calculator.subtract(10, 4)
    assert result == 6
    assert len(calculator.get_history()) == 1
    assert calculator.get_history()[0]['expression'] == '10 - 4 = 6'

def test_multiplication(calculator):
    """Test multiplication operation."""
    result = calculator.multiply(7, 6)
    assert result == 42
    assert len(calculator.get_history()) == 1
    assert calculator.get_history()[0]['expression'] == '7 * 6 = 42'

def test_division(calculator):
    """Test division operation."""
    result = calculator.divide(15, 3)
    assert result == 5.0
    assert len(calculator.get_history()) == 1
    assert calculator.get_history()[0]['expression'] == '15 / 3 = 5.0'

def test_division_by_zero(calculator):
    """Test division by zero error handling."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        calculator.divide(10, 0)
    assert len(calculator.get_history()) == 0

def test_float_operations(calculator):
    """Test operations with floating point numbers."""
    result = calculator.add(2.5, 3.7)
    assert result == 6.2
    
    result = calculator.multiply(2.5, 4)
    assert result == 10.0

def test_negative_numbers(calculator):
    """Test operations with negative numbers."""
    result = calculator.add(-5, 3)
    assert result == -2
    
    result = calculator.subtract(-10, -4)
    assert result == -6
    
    result = calculator.multiply(-3, 4)
    assert result == -12

def test_history_tracking(calculator):
    """Test calculation history tracking."""
    calculator.add(1, 2)
    calculator.subtract(5, 3)
    calculator.multiply(4, 6)
    
    history = calculator.get_history()
    assert len(history) == 3
    assert history[0]['expression'] == '1 + 2 = 3'
    assert history[1]['expression'] == '5 - 3 = 2'
    assert history[2]['expression'] == '4 * 6 = 24'

def test_clear_history(calculator):
    """Test clearing calculation history."""
    calculator.add(1, 2)
    calculator.subtract(5, 3)
    assert len(calculator.get_history()) == 2
    
    calculator.clear_history()
    assert len(calculator.get_history()) == 0

def test_format_number():
    """Test number formatting utility."""
    assert format_number(5.0) == '5'
    assert format_number(5.5) == '5.5'
    assert format_number(5) == '5'
    assert format_number(3.14159) == '3.14159'

def test_validate_operation():
    """Test operation validation utility."""
    assert validate_operation('+') == True
    assert validate_operation('-') == True
    assert validate_operation('*') == True
    assert validate_operation('/') == True
    assert validate_operation('%') == False
    assert validate_operation('invalid') == False