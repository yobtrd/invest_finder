import itertools


def calculate_optimal_profit_recursive(
    remaining_budget: int, index: int, stocks: list[dict]
) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses recursive search to evaluate all possible purchase combinations,
    returning the highest achievable profit and corresponding stock selections.

    Args:
        remaining_budget: Available funds for stock purchases (float/int)
        index: Current position in stocks list (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (buy_profit, buy_list) where:
            - buy_profit: Total profit value (float/int)
            - buy_list: List of purchased stock names (list[str])
    """

    if index >= len(stocks) or remaining_budget <= 0:
        return (0, [])

    skip_profit, skip_list = calculate_optimal_profit_recursive(remaining_budget, index + 1, stocks)

    if remaining_budget >= stocks[index]["price_cents"]:
        recursive_profit, recursive_list = calculate_optimal_profit_recursive(
            remaining_budget - stocks[index]["price_cents"], index + 1, stocks
        )
        buy_profit = stocks[index]["profit_cents"] + recursive_profit
        buy_list = [stocks[index]["name"]] + recursive_list

        return (buy_profit, buy_list) if buy_profit > skip_profit else (skip_profit, skip_list)

    else:
        return skip_profit, skip_list


def calculate_optimal_profit_while_loop(budget: int, stocks: list[dict]) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses while loop to test all possible combinations and find the best one.

    Args:
        budget: Available funds for stock purchases (float/int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (max_profit, best_combination) where:
            - max_profit: Total profit value (float/int)
            - best_combination: List of purchased stock names (list[str])
    """
    max_profit = 0
    best_combination = []
    current_combinations = [([], budget, 0, 0)]  # (selected, remaining, idx, current_profit)

    while current_combinations:
        selected, remaining, idx, profit = current_combinations.pop()
        if idx >= len(stocks):
            if profit > max_profit:
                max_profit = profit
                best_combination = selected
        else:
            current_combinations.append((selected, remaining, idx + 1, profit))
            if remaining >= stocks[idx]["price_cents"]:
                new_profit = profit + stocks[idx]["profit_cents"]
                current_combinations.append(
                    (
                        selected + [stocks[idx]["name"]],
                        remaining - stocks[idx]["price_cents"],
                        idx + 1,
                        new_profit,
                    )
                )

    return max_profit, best_combination


def calculate_optimal_profit_itertools(budget: int, stocks_list: list[dict]) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses itertools module to creates all possible combinations.

    Args:
        budget: Available funds for stock purchases (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (optimal_profit, optimal_stock) where:
            - optimal_profit: Total profit value (int)
            - optimal_stock: List of purchased stock names (list[str])
    """
    optimal_profit = 0
    optimal_stock = []
    for i in range(1, len(stocks_list) + 1):
        for combo in itertools.combinations(stocks_list, i):
            total_price = sum(stock["price_cents"] for stock in combo)
            total_profit = sum(stock["profit_cents"] for stock in combo)
            if total_price <= budget and total_profit > optimal_profit:
                optimal_profit = total_profit
                optimal_stock = [stock["name"] for stock in combo]
    return optimal_profit, optimal_stock
