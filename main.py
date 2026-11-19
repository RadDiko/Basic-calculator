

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


def entering_data():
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

def open_calculator():
    while True:
        entering_data()
        if want_user_stop_program(): break
        

if __name__ == "__main__":
    open_calculator()