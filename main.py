import helpers

if __name__ == ("__main__"):
    helpers.create_file()
    data = helpers.read_data()
    running = True

    while running:
        print("Enter a number to continue:\n1: Show current recipes.\n2: Add a recipe.\n3. Quit")
        try:
            result = int(input(""))
            match result:
                case 1:
                    helpers.show_recipes()
                    pass
                case 2:
                    helpers.print_recipe_helper()
                    pass
                case 3:
                    quit()
                case _:
                    "Please enter 1, 2, or 3."
        except ValueError:
            print("Incorrect input, please enter 1, 2, or 3.")
            