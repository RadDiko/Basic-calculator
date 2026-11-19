import calculation as c

class Colculator_history:

    last_result = 0
    calculations = []

    def __init__(self):
        pass

    def add_calculation(self,f_number,s_number,operation_text,operation):
        result = operation(f_number,s_number)
        self.calculations.append(c.Calculation(f_number,s_number,operation_text,result))
        self.last_result = result

    def get_last_result(self):
        return self.last_result

    def __str__(self):
        for calculation in self.calculations:
            print(calculation)