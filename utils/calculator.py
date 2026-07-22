def add_nums(a,b):
    """returns the sum of a and b."""
    return a + b

def subtract_nums(a,b):
    """returns the difference of a and b."""
    return a - b

def multiply_nums(a,b):
    """returns the product of a and b."""
    return a * b

def divide_nums(a,b):
    """returns the quotient of a and b."""
    if b == 0:
        raise ValueError("Denominator cannot be zero")
    return a / b