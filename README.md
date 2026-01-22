# Python5
# Python Calculator

A simple **command-line calculator** written in Python that performs basic arithmetic: addition, subtraction, multiplication, and division. This program uses separate functions for each operation, default argument values, and handles errors like division by zero.

## 📌 Features

- Add, subtract, multiply, and divide two numbers  
- Uses separate functions for each operation  
- Default argument values  
- Handles division by zero gracefully  
- Clean, menu-based interface for user input  

## 🛠️ Installation

1. Make sure you have **Python (3.x)** installed
2. Save the file as `calculator.py`
3. Open a terminal or command prompt
4. Run the program:

```bash
python calculator.py

# Usage
When the program starts, you will see a menu:

1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit
Enter the number corresponding to the operation you want
Enter the two numbers when prompted
The result is shown immediately

Example:
Enter your choice (1-5): 1
Enter first number: 4
Enter second number: 5
Result: 9

# Functions (Overview)
add(a, b) → Returns a + b
subtract(a, b) → Returns a - b
multiply(a, b) → Returns a * b
divide(a, b) → Returns a / b, or an error message on division by zero
Each function has a docstring explaining its purpose and parameters.

# Testing
To test functions independently in a Python shell:
from calculator import add, subtract, multiply, divide
print(add(10, 5))      # 15
print(subtract(10, 5)) # 5
print(multiply(4, 3))  # 12
print(divide(10, 0))   # Error: Division by zero is not allowed




