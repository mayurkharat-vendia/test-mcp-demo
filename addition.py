def add_numbers(a, b):
    """
    Add two numbers and return the result.
    
    Args:
        a (int/float): First number
        b (int/float): Second number
    
    Returns:
        int/float: Sum of the two numbers
    """
    return a + b


if __name__ == "__main__":
    # Example usage
    num1 = 10
    num2 = 20
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")
    
    # Test with floats
    num3 = 5.5
    num4 = 2.3
    result2 = add_numbers(num3, num4)
    print(f"The sum of {num3} and {num4} is: {result2}")