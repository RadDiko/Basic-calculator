import calculation as c

class Colculator_history:

    def __init__(self):
        self.calculations = []
        self.last_result = None

    #add calculation and update last result of calculation
    def add_calculation(self,calculation):
        self.calculations.append(calculation)
        self.last_result = calculation.get_result()

    def get_last_result(self):
        return self.last_result

    #get copy of history. If list is empty return None
    def copy(self):
        if len(self.calculations):
            ch =  Colculator_history()
            for calculation in self.calculations:
                ch.add_calculation(calculation)
            return ch
        
        return None

    #Return all calculation. If history is empty return None
    def __str__(self):
        if len(self.calculations):
            string = ""
            for calculation in self.calculations:
                string += str(calculation)
                string += "\n"
            return string
        return None