
def get_user_number():
    while True:
        user_text = input("Number: ")
        try:
            return int(user_text)
        except:
            print("It is not valid enter data")

def open_calculator():
    print(get_user_number())

if __name__ == "__main__":
    open_calculator()