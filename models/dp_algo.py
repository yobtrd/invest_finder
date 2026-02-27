from functools import lru_cache
from typing import Union


def calculate_optimal_profit_dp_bottom_up_1d(
    budget_cents: Union[float, int], stocks_list: list[dict]
) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses dynamic programming with bottom-up method and 1d array to template and update all already
    calculated best profit for n budget_cents. Uses a second array to reconstruct and obtain the
    names of the optimal stocks.

    Complexity: O(nW) time and O(W) space where:
        - n: number of stocks
        - W: budget in cents

    Args:
        budget_cents: Available funds for stock purchases (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (best_profit, optimal_stocks) where:
            - best_profit: Total profit value (float/int)
            - optimal_stocks: List of purchased stock names (list[str])
    """
    best_profit_for_budget = [0] * (budget_cents + 1)
    selected_stocks_indice = [[] for _ in range(budget_cents + 1)]

    for stock_index, stock in enumerate(stocks_list):
        for current_budget in range(budget_cents, stock['price_cents'] - 1, -1):
            if (
                best_profit_for_budget[current_budget - stock['price_cents']]
                + stock['profit_cents']
                > best_profit_for_budget[current_budget]
            ):
                best_profit_for_budget[current_budget] = (
                    best_profit_for_budget[current_budget - stock['price_cents']]
                    + stock['profit_cents']
                )
                selected_stocks_indice[current_budget] = selected_stocks_indice[
                    current_budget - stock['price_cents']
                ] + [stock_index]

    best_profit = best_profit_for_budget[budget_cents]
    optimal_stocks = [
        stocks_list[stock_index]['name'] for stock_index in selected_stocks_indice[budget_cents]
    ]

    return best_profit, optimal_stocks


def calculate_optimal_profit_dp_bottom_up_2d(
    budget_cents: Union[float, int], stocks_list: list[dict]
) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses dynamic programming with bottom-up method and 2d array to template all already
    calculated best profit for n budget. Reconstruct the names of the optimal stock with
    a backward method.

    Complexity: O(nW) time and O(nW) space where:
        - n: number of stocks
        - W: budget in cents

    Args:
        budget_cents: Available funds for stock purchases (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (best_profit, optimal_stocks) where:
            - best_profit: Total profit value (float/int)
            - optimal_stocks: List of purchased stock names (list[str])
    """
    stocks_length = len(stocks_list)
    dp_array = [[0] * (budget_cents + 1) for _ in range(stocks_length + 1)]

    for i in range(1, stocks_length + 1):
        stock_profit = stocks_list[i - 1]['profit_cents']
        stock_price = stocks_list[i - 1]['price_cents']
        for current_budget in range(budget_cents + 1):
            if current_budget >= stock_price:
                dp_array[i][current_budget] = max(
                    dp_array[i - 1][current_budget],
                    dp_array[i - 1][current_budget - stock_price] + stock_profit,
                )
            else:
                dp_array[i][current_budget] = dp_array[i - 1][current_budget]
    best_profit = dp_array[stocks_length][budget_cents]

    optimal_stocks = []
    while stocks_length and budget_cents:
        if dp_array[stocks_length][budget_cents] != dp_array[stocks_length - 1][budget_cents]:
            optimal_stocks.append(stocks_list[stocks_length - 1]['name'])
            budget_cents -= stocks_list[stocks_length - 1]['price_cents']
        stocks_length -= 1

    return best_profit, optimal_stocks


def calculate_optimal_profit_dp_top_down_lrucache(
    budget_cents: Union[float, int], stocks_list: list[dict]
) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget_cents constraints.

    Uses dynamic programming with top-down method and memoïzation with lrucache in order to cache
    all already calculated best profit for n budget. Caches also the index of all stocks to
    reconstruct and obtain the names of the optimal stocks.

    Complexity: O(nW) time and O(nW) space where:
        - n: number of stocks
        - W: budget in cents

    Args:
        budget_cents: Available funds for stock purchases (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (best_profit, optimal_stocks) where:
            - best_profit: Total profit value (float/int)
            - optimal_stocks: List of purchased stock names (list[str])
    """
    stocks_tuple = tuple(
        (index, stock['price_cents'], stock['profit_cents'])
        for index, stock in enumerate(stocks_list)
    )

    @lru_cache(maxsize=None)
    def dp(i, remaining_budget):
        if i == len(stocks_tuple) or remaining_budget <= 0:
            return (0, frozenset())

        idx, price, profit = stocks_tuple[i]

        exclude_val, exclude_set = dp(i + 1, remaining_budget)
        if price <= remaining_budget:
            include_val, include_set = dp(i + 1, remaining_budget - price)
            include_val += profit
            if include_val > exclude_val:
                return include_val, include_set | {idx}

        return exclude_val, exclude_set

    best_profit, selected_indices = dp(0, budget_cents)
    optimal_stocks = [stocks_list[i]['name'] for i in selected_indices]
    return best_profit, optimal_stocks


def calculate_optimal_profit_dp_top_down_dict(
    budget_cents: Union[float, int], stocks_list: list[dict]
) -> tuple:
    """Calculate optimal stock purchases for maximum profit within budget constraints.

    Uses dynamic programming with top-down method and memoïzation with dictionary in order to cache
    all already calculated best profit for n budget. Caches also the index of all stocks to
    reconstruct and obtain the names of the optimal stocks.

    Complexity: O(nW) time and O(nW) space where:
        - n: number of stocks
        - W: budget in cents

    Args:
        budget_cents: Available funds for stock purchases (int)
        stocks: List of available stocks (list[dict])

    Returns:
        tuple: (best_profit, optimal_stocks) where:
            - best_profit: Total profit value (float/int)
            - optimal_stocks: List of purchased stock names (list[str])
    """
    memo = {}

    def dp(i, remaining_budget):
        key = (i, remaining_budget)
        if key in memo:
            return memo[key]

        if i == len(stocks_list) or remaining_budget <= 0:
            return (0, frozenset())

        stock = stocks_list[i]
        exclude_val, exclude_set = dp(i + 1, remaining_budget)

        if stock['price_cents'] <= remaining_budget:
            include_val, include_set = dp(i + 1, remaining_budget - stock['price_cents'])
            include_val += stock['profit_cents']
            if include_val > exclude_val:
                memo[key] = (include_val, include_set | {i})
                return memo[key]

        memo[key] = (exclude_val, exclude_set)
        return memo[key]

    result_tuple = dp(0, budget_cents)
    best_profit = result_tuple[0]
    optimal_stocks = [stocks_list[i]['name'] for i in result_tuple[1]]

    return best_profit, optimal_stocks
