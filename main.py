from menu import Menu

def open_calculator():
    menu = Menu()
    while menu.Is_working():
        menu.print_instructions()
        menu.perform_command()

if __name__ == "__main__":
    open_calculator()