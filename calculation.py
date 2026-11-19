class Calculation:

    def __init__(self,f_number,s_number,operation_text,result):
        self.f_nubmer = f_number
        self.s_number = s_number
        self.operation_text = operation_text
        self.result = result

    def __str__(self):
        print(f"{self.f_nubmer} {self.operation_text} {self.s_number} = {self.result}")