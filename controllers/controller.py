import csv
import timeit
import tracemalloc
from pathlib import Path
from typing import Union

from models.bruteforce_algo import (
    calculate_optimal_profit_itertools,
    calculate_optimal_profit_recursive,
    calculate_optimal_profit_while_loop,
)
from models.dp_algo import (
    calculate_optimal_profit_dp_bottom_up_1d,
    calculate_optimal_profit_dp_bottom_up_2d,
    calculate_optimal_profit_dp_top_down_dict,
    calculate_optimal_profit_dp_top_down_lrucache,
)
from models.greedy_algo import calculate_optimal_profit_greedy

BUDGET = 500


class Controller:
    """controller for managing the algorithm treatment."""

    ALGORITHM_CONFIG = {
        "1": {"name": "algorithme glouton", "func": calculate_optimal_profit_greedy},
        "2": {
            "name": "algorithme force brute récursif naïf",
            "func": calculate_optimal_profit_recursive,
        },
        "3": {
            "name": "algorithme force brute itératif avec boucle while",
            "func": calculate_optimal_profit_while_loop,
        },
        "4": {
            "name": "algorithme force brute itératif avec itertools",
            "func": calculate_optimal_profit_itertools,
        },
        "5": {
            "name": "algorithme programmation dynamique bottom-up 1D",
            "func": calculate_optimal_profit_dp_bottom_up_1d,
        },
        "6": {
            "name": "algorithme programmation dynamique bottom-up 2D",
            "func": calculate_optimal_profit_dp_bottom_up_2d,
        },
        "7": {
            "name": "algorithme programmation dynamique top-down avec lru_cache",
            "func": calculate_optimal_profit_dp_top_down_lrucache,
        },
        "8": {
            "name": "algorithme programmation dynamique top-down avec dictionnaire",
            "func": calculate_optimal_profit_dp_top_down_dict,
        },
    }

    def __init__(self, view):
        """Initializes the view."""
        self.view = view

    def main_menu(self):
        """Manages menu selection."""
        choice = self.view.display_main_menu_choice()
        if choice == "1":
            stocks_list, budget_cents = self.process_data_treatment()
            self.process_algorithm_treatment(stocks_list, budget_cents)
        elif choice == "2":
            quit()

    def second_menu(self, stocks_list, budget_cents):
        """Manages second menu selection."""
        choice = self.view.display_second_menu_choice()
        if choice == "1":
            self.main_menu()
        elif choice == "2":
            self.process_algorithm_treatment(stocks_list, budget_cents)
        elif choice == "3":
            quit()

    def process_algorithm_treatment(self, stocks_list: list, budget_cents: int):
        """Orchestrate algorithm execution flow including optional benchmarking."""
        config, args = self.get_algorithm_choice(stocks_list, budget_cents)
        self.run_algorithm(stocks_list, budget_cents, config, args)
        if self.view.get_benchmark_choice():
            self.run_benchmark(config, args)
        self.second_menu(stocks_list, budget_cents)

    def get_algorithm_choice(self, stocks_list: list, budget_cents: int) -> tuple[dict, list]:
        """
        Retrieve algorithm configuration based on user choice.

        Returns:
            tuple: (config_dict, args_list)
        """
        choice = self.view.display_algorithm_choice()
        config = self.ALGORITHM_CONFIG[choice]
        args = [budget_cents, 0, stocks_list] if choice == "2" else [budget_cents, stocks_list]
        return config, args

    def run_algorithm(self, stocks_list: list, budget_cents: int, config: dict, args: list):
        """Execute selected algorithm and display results."""
        self.view.display_loading()
        result = config["func"](*args)
        remaining_budget = self.calculate_remaining_budget(budget_cents, result[1], stocks_list)
        self.view.display_results(budget_cents, remaining_budget, result, config["name"])

    def run_benchmark(self, config: dict, args: list):
        """Execute performance benchmarking for selected algorithm."""
        self.view.display_loading()
        cpu, ram = self.process_benchmark(config["func"], *args)
        self.view.display_benchmark(cpu, ram)

    def process_data_treatment(self) -> tuple[list, int]:
        """Handle complete data loading and transformation pipeline."""
        data_file = self.get_data_file()
        stocks_list = self.load_data(data_file)
        prepared_data, budget_cents = self.transform_data(stocks_list, BUDGET)
        self.view.confirm_loading(prepared_data, data_file.name)
        return prepared_data, budget_cents

    def get_data_file(self) -> Path:
        """Prompt user for data file selection from ./data/ directory."""
        path = Path("data/").resolve()
        file = list(path.iterdir())
        selected = self.view.get_data_file_choice(file)
        return selected

    def load_data(self, data_file: Path) -> list:
        """Parse CSV stock data excluding header row."""
        with open(data_file, newline="") as file:
            data_file = list(csv.reader(file))[1:]
        return data_file

    def transform_data(self, data: list, budget) -> list:
        """Transform data into analyzable dict values and budget in budget cents."""
        converted_stock = []
        for stock in data:
            price_cents = int(float(stock[1]) * 100)
            if "%" in stock[2]:
                profit_cents = int(price_cents * float(stock[2].replace("%", "")) / 100)
            else:
                profit_cents = int(price_cents * float(stock[2]) / 100)

            stock_dict = {
                'name': stock[0],
                'price_cents': price_cents,
                'profit_cents': profit_cents,
            }
            converted_stock.append(stock_dict)

        stocks_list = [
            s for s in converted_stock if s['price_cents'] > 0 and s['profit_cents'] >= 0
        ]
        return stocks_list, (budget * 100)

        stocks_list = [
            s for s in converted_stock if s['price_cents'] > 0 and s['profit_cents'] >= 0
        ]
        return stocks_list, (budget * 100)

    def calculate_remaining_budget(
        self, budget_cents: int, purchased_stocks: list[str], total_stocks: list[dict]
    ) -> Union[float, int]:
        """Calculates the remaining budget_cents after optimal stock purchases."""
        stock_prices = {stock['name']: stock['price_cents'] for stock in total_stocks}
        total_spent = sum(stock_prices[name] for name in purchased_stocks)
        return budget_cents - total_spent

    def process_benchmark(self, func, *args, iterations=1):
        """Gets time an space benchmark of the specified algorithm for three tests."""
        time_str = f"func({','.join(str(a) for a in args)})"
        cpu = timeit.timeit(time_str, globals=locals(), number=iterations) / iterations

        tracemalloc.start()
        for _ in range(iterations):
            func(*args)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        return cpu, peak / 1024
