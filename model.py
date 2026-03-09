
import math
import re

class CalculatorModel:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    def square_root(self, a):
        if a < 0:
            raise ValueError("Cannot take square root of a negative number")
        return math.sqrt(a)
    def power(self, a, b):
        return a ** b
   
    def clear(self): 
        return ""
    def evaluate(self, expression):
        try:
            
            if not re.match(r'^[0-9+\-*/().\s]+$', expression):
                raise ValueError("Invalid characters in expression")
            return eval(expression)
        except Exception as e:
            raise ValueError("Invalid expression: " + str(e))
    def modulo(self, a, b):
        if b == 0:
            raise ValueError("Cannot modulo by zero")
        return a % b
    
