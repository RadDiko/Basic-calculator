import history as h
import calculaotor as calc

class Menu:

    def __init__(self):
        self.ligal_user_action = ["N","H","L","E"]
        self.history = h.Colculator_history()
        self.calculator = calc.Calculator()

    def print_instructions(self):
        print("N - Start calcultor from a new number")
        print("H - History")
        print("L - Start calculator from the last result")
        print("E - Exit programm")

    def ask_user_action(self):
        user_action = input("Action: ")

        if user_action not in self.ligal_user_action:
            print("Invalid command, try again.")
            return self.ask_user_action()
        
        return user_action

    def perform_command(self):
        user_action = self.ask_user_action()

        if user_action == "E": pass
        elif user_action == "H": print(self.get_calculation_history())
        elif user_action == "L":  self.calculator.calculate(self.history.get_last_result())
        elif user_action == "N":  self.calculator.calculate()

    def get_calculation_history(self):
        return self.history.copy()

    
