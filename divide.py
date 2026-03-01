#!/usr/bin/env python3
"""
divide.py - Simple division utility
TEST 5/54: Storm → Beast → Colossus → ProfessorX pipeline
"""

def divide(a, b):
    """
    Divide two numbers with error handling.
    
    Args:
        a: Numerator (int or float)
        b: Denominator (int or float)
    
    Returns:
        Result of a / b
        
    Raises:
        ZeroDivisionError: If b is zero
        TypeError: If inputs are not numbers
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    
    return a / b


def main():
    """CLI interface for divide utility"""
    import sys
    
    if len(sys.argv) != 3:
        print("Usage: divide.py <numerator> <denominator>")
        sys.exit(1)
    
    try:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        result = divide(a, b)
        print(f"{a} / {b} = {result}")
    except ValueError:
        print("Error: Arguments must be numbers")
        sys.exit(1)
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except TypeError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
