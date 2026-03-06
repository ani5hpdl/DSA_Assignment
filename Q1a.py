from collections import defaultdict
from math import gcd

def max_collinear_points(customer_locations):
    """
    Computes the maximum number of customer locations
    lying on the same straight line.

    Parameters:
        customer_locations (list): List of [x, y] coordinates

    Returns:
        int: Maximum number of collinear points
    """
    n = len(customer_locations)
    if n <= 2:
        return n

    max_points = 0
    for i in range(n):
        slope_count = defaultdict(int)
        duplicate_points = 1
        vertical_points = 0
        current_max = 0
        x1, y1 = customer_locations[i]

        for j in range(i + 1, n):
            x2, y2 = customer_locations[j]
            if x1 == x2 and y1 == y2:
                duplicate_points += 1
            elif x1 == x2:
                vertical_points += 1
                current_max = max(current_max, vertical_points)
            else:
                dx = x2 - x1
                dy = y2 - y1
                divisor = gcd(dx, dy)
                dx //= divisor
                dy //= divisor
                slope_count[(dy, dx)] += 1
                current_max = max(current_max, slope_count[(dy, dx)])

        max_points = max(max_points, current_max + duplicate_points)

    return max_points

# -------------------------
# Testing and Validation
# -------------------------
def run_tests():
    test_cases = [
        {
            "input": [[1,1],[2,2],[3,3]],
            "expected": 3,
            "description": "All points lie on the same diagonal line."
        },
        {
            "input": [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]],
            "expected": 4,
            "description": "Four points lie on the same straight line."
        },
        {
            "input": [[1,1]],
            "expected": 1,
            "description": "Edge case: only one point."
        }
    ]

    for idx, test in enumerate(test_cases, 1):
        result = max_collinear_points(test["input"])
        print(f"Test Case {idx}\n")
        print(f"Input:\n\n{test['input']}\n")
        print(f"Output:\n\n{result}\n")
        print(f"{test['description']}\n")
        print("-" * 40)  # separator between tests

# Run all tests
run_tests()