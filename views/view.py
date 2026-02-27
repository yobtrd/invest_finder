from typing import Union


class View:

    def display_main_menu_choice(self):
        options = ["Choisir un fichier CSV à charger", "Quitter"]
        for i, option in enumerate(options, 1):
            print(f"{i} - {option}")
        return self.get_validated_choice(len(options))

    def display_second_menu_choice(self):
        print("=" * 50)
        options = [
            "Retourner au menu principal et choisir un nouveau fichier",
            "Choisir un autre algorithme pour le même fichier",
            "Quitter",
        ]
        for i, option in enumerate(options, 1):
            print(f"{i} - {option}")
        return self.get_validated_choice(len(options))

    def get_data_file_choice(self, items):
        for i, item in enumerate(items, 1):
            print(f"{i}: {item.name}")
        choice = self.get_validated_choice(len(items))
        return items[int(choice) - 1]

    def confirm_loading(self, data, data_name):
        print(f"Les données du fichier {data_name} ont été chargés avec {len(data)} éléments")

    def display_algorithm_choice(self):
        print("\nChoisir un type d'algorithme pour traiter les données :")
        options = [
            "Algorithme gloutons",
            "Algorithme force brute récursif naïf",
            "Algorithme force brute itératif avec boucle while",
            "Algorithme force brute itératif avec iterools",
            "Algorithme programmation dynamique bottom-up avec tableau 1d",
            "Algorithme programmation dynamique bottom-up avec tableau 2d",
            "Algorithme programmation dynamique top-down avec lru cache",
            "Algorithme programmation dynamique top-down avec dictionnaire",
        ]
        for i, option in enumerate(options, 1):
            print(f"{i} - {option}")
        return self.get_validated_choice(len(options))

    def get_validated_choice(self, max_options):
        """Manages multiple-choice selections and related errors."""
        while True:
            choice = input("Choix: ")
            if choice.isdigit() and 1 <= int(choice) <= max_options:
                return choice
            print(f"Choix invalide, veuillez choisir entre 1 et {max_options}")

    def get_benchmark_choice(self):
        """Manages yes/no questions and related inputs errors."""
        while True:
            choice = (
                input(
                    "Voulez-vous lancer un benchmark de l'algorithme (y / n) ?\n"
                    "(attention, ceci peut prendre un certain temps)\n"
                )
                .strip()
                .lower()
            )
            if choice == "y":
                return True
            if choice == "n":
                return False
            print('Veuillez entrer "y" pour confirmer ou "n" pour annuler\n')

    def display_results(
        self,
        budget_cents: Union[float, int],
        remaining_budget_cents: Union[float, int],
        result: tuple,
        algorithm_type: str,
    ):
        print(
            f"Calcul terminé.\n\nRésultat avec l'utilisation de l'{algorithm_type}:\n"
            f"- Budget inital: {budget_cents / 100:.2f}€ ;\n"
            f"- Budget restant: {remaining_budget_cents / 100:.2f}€ ;\n"
            f"- Meilleur profit: {result[0] / 100:.2f}€ ;\n"
            f"- Actions à acheter: {', '.join(result[1])} ;\n"
            f"- Total dépensé: {(budget_cents - remaining_budget_cents) / 100:.2f}€.\n"
        )

    def display_benchmark(self, cpu_benchmark: float, ram_benchmark: float):
        print(
            "Calcul terminé.\n\nRésultats:\n"
            "- Temps d'exécution de l'algorithme (moyenne de 3 tests): "
            f"{cpu_benchmark} secondes ;\n"
            f"- Pic mémoire de l'algorithme (sur 3 tests): {ram_benchmark} Kb."
        )

    def display_loading(self):
        print("\nCalcul en cours...\n")
