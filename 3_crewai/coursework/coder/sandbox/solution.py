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
