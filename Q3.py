def max_profit(max_trades, daily_prices):
    """
    Computes maximum trading profit with at most max_trades transactions.
    
    Parameters:
        max_trades (int): Maximum number of buy-sell cycles allowed
        daily_prices (list[int]): List of daily commodity prices
        
    Returns:
        int: Maximum achievable profit
    """
    
    if not daily_prices or max_trades == 0:
        return 0
    
    n = len(daily_prices)
    
    # If trades are more than half the days, treat as unlimited trades
    if max_trades >= n // 2:
        profit = 0
        for i in range(1, n):
            if daily_prices[i] > daily_prices[i-1]:
                profit += daily_prices[i] - daily_prices[i-1]
        return profit
    
    buy = [-float('inf')] * (max_trades + 1)
    sell = [0] * (max_trades + 1)
    
    for price in daily_prices:
        for t in range(1, max_trades + 1):
            buy[t] = max(buy[t], sell[t-1] - price)
            sell[t] = max(sell[t], buy[t] + price)
    
    return sell[max_trades]

# -------------------------
# Testing and Validation
# -------------------------
def run_tests():
    test_cases = [
        {
            "input": {"max_trades": 2, "daily_prices": [2000, 4000, 1000]},
            "expected": 2000,
            "description": "Buy Day 1 at 2000 → Sell Day 2 at 4000. Profit = 2000. No further profitable trades."
        },
        {
            "input": {"max_trades": 2, "daily_prices": [1000, 3000, 2000, 5000]},
            "expected": 5000,
            "description": "Optimal Trades: Buy 1000 → Sell 3000 → Profit = 2000, Buy 2000 → Sell 5000 → Profit = 3000. Total = 5000"
        },
        {
            "input": {"max_trades": 2, "daily_prices": [5000, 4000, 3000]},
            "expected": 0,
            "description": "Edge Case: Decreasing prices → no profitable trade possible."
        },
        {
            "input": {"max_trades": 2, "daily_prices": [3000]},
            "expected": 0,
            "description": "Edge Case: Single day → cannot sell."
        }
    ]

    for idx, test in enumerate(test_cases, 1):
        result = max_profit(**test["input"])
        if "Edge Case" in test["description"]:
            print("Edge Case\n")
        else:
            print(f"Test Case {idx}\n")
        
        print(f"Input:\n\n{test['input']}\n")
        print(f"Output:\n\n{result}\n")
        print(f"{test['description']}\n")
        print("-" * 50)

# Run the tests
run_tests()