def add_nums(a,b):
    return a + b

def subtract_nums(a,b):
    return a - b

def multiply_nums(a,b):
    return a * b

def divide_nums(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero")
    return a / b