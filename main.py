def get_user_number(n):
    while True:
        user_text = input(f"Number {n}: ")
        try:
            return int(user_text)
        except:
            print("It is not valid enter data")

def get_user_operation():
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


def entering_data(first_user_number = None):
    if first_user_number is None:
        first_user_number = get_user_number("1")
    user_operation_symbol,user_operation = get_user_operation()
    second_user_number = get_user_number("2")
    print(f"{first_user_number} {user_operation_symbol} {second_user_number} = {user_operation(first_user_number,second_user_number)}")

def want_user_stop_program():
    while True:
        continue_text = input("Continue Y/N?: ")
        if continue_text == "Y":
            return False
        elif continue_text == "N":
            return True
        else:
            print("Pleace enter Y or N")

def get_last_result():
    

def open_calculator():
    while True:
        print_menu_instructions()
        user_action = input("Action: ")
        if user_action == "E": break
        elif user_action == "H": break
        elif user_action == "L": entering_data(get_last_result())
        elif user_action == "N": entering_data()
        else: print("Invalid command, try again.")

def print_menu_instructions():
    print("N - Start calcultor from a new number")
    print("H - History")
    print("L - Start calculator from the last result")
    print("E - Exit programm")


if __name__ == "__main__":
    open_calculator()