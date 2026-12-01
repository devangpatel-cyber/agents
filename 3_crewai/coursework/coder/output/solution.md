To achieve the assignment, I created a Python script named `solution.py` in the sandbox environment. This script implements a function that calculates the sum of the first 1,000,000 terms of the series \(1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \dots\), where the \(i\)-th term (starting from \(i=0\)) is \(\frac{(-1)^i}{2i+1}\). The sum is then multiplied by 4 as requested.

The Python code used is:
```python
def calculate_series(n):
    total = 0.0
    for i in range(n):
        # The series is 1 - 1/3 + 1/5 - 1/7 + ...
        # The terms are (-1)^i / (2*i + 1)
        term = ((-1)**i) / (2 * i + 1)
        total += term
    return total * 4

if __name__ == "__main__":
    n = 1000000
    result = calculate_series(n)
    print(f"The result for the first {n} terms is: {result}")
```

Executing this script resulted in the following output:
The result for the first 1000000 terms is: 3.1415916535897743