from menu import Menu

def open_calculator():
    menu = Menu()
    while menu.Is_working():
        try:
            menu.print_instructions()
            menu.perform_command()
        except:
            print("Ты долбоёб")

if __name__ == "__main__":
    open_calculator()