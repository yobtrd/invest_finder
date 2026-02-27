def calculate_optimal_profit_greedy(budget_cents: int, stocks_list: list[dict]) -> tuple:
    """Calculate almost optimal stock purchases for maximum profit within budget constraints.

    Uses greedy algoritm with sorted best price / profit per stock.

    Args:
        budget_cents: Available funds for stock purchases (float/int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (opitmal_profit, optimal_stocks) where:
            - opitmal_profit: Total profit value (float/int)
            - optimal_stocks: List of purchased stock names (list[str])
    """
    sorted_list = sorted(
        stocks_list, key=lambda stock: stock["profit_cents"] / stock["price_cents"], reverse=True
    )
    optimal_stock = []
    optimal_profit = 0
    for stock in sorted_list:
        if stock["price_cents"] > budget_cents:
            continue
        budget_cents -= stock["price_cents"]
        optimal_profit += stock["profit_cents"]
        optimal_stock.append(stock["name"])
    return optimal_profit, optimal_stock
