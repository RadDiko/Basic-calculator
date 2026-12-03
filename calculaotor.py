from calculation import Calculation

class Calculator:

    def __init__(self):
        pass

    def calculate(self,first_user_number = None):
        if first_user_number is None:
            first_user_number = self.get_user_number("1")
        else: 
            print(f"Number 1: {first_user_number}")

        user_operation_symbol,user_operation =  self.get_user_operation()
        second_user_number =  self.get_user_number("2")
        return Calculation(first_user_number,
                           second_user_number,
                           user_operation_symbol,
                           user_operation(first_user_number,second_user_number)
                           )

    #Ask user about number
    def get_user_number(self,n):
        while True:
            user_text = input(f"Number {n}: ")
            try:
                return float(user_text)
            except:
                print("It is not valid enter data")

    #Ask user about operation. Return symbol for operation and lamda
    def get_user_operation(self):
        while True:
            user_text = input(f"Operation: ")
            if user_text == "+":
                return user_text,lambda a,b: a + b
            elif user_text == "-":
                return user_text,lambda a,b: a - b
            elif user_text == "/":
                return user_text,lambda a,b: a / b
            elif user_text == "*":
                return user_text,lambda a,b: a * b
            elif user_text == "**":
                return user_text,lambda a,b: a ** b
            elif user_text == "%":
                return user_text,lambda a,b: a * b / 100
            else:
                print("It is not valid enter data")