import history as h
import calculaotor as calc

class Menu:

    def __init__(self):
        self.ligal_user_action = ["N","H","L","E"]
        self.history = h.Colculator_history()
        self.calculator = calc.Calculator()
        self.is_working = True

    def Is_working(self):
        return self.is_working

    def print_instructions(self):
        print("")
        print("N - Start calcultor from a new number")
        print("H - History")
        print("L - Start calculator from the last result")
        print("E - Exit programm")

    #Return user action 
    def ask_user_action(self):
        user_action = input("Action: ").capitalize()

        if user_action not in self.ligal_user_action:
            print("Invalid command, try again.")
            return self.ask_user_action()
        
        return user_action

    #Asking user action and perform it
    def perform_command(self):
        user_action = self.ask_user_action()

        if user_action == "E": self.is_working = False
        elif user_action == "H": 
            history_str = self.get_calculation_history()
            if history_str is None: 
                print("No history yet")
                return
            print(str(history_str))
                
        elif user_action == "L": self.new_calculation(self.history.get_last_result())
        elif user_action == "N": self.new_calculation()
        
    #Pergorm calculation and add it to history
    def new_calculation(self,f_num = None):
       calculation =  self.calculator.calculate(f_num)
       self.history.add_calculation(calculation)
       print(calculation)

    def get_calculation_history(self):
        return self.history.copy()

    
