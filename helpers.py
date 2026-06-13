import json, os

seed_data = [
    {
        "Example Item": {
        "recipe": {"Stick": 3, "Banana": 2}, 
        "quantity": 1
        }
    }
]

def read_data():
    try:
        with open("data.json", "r") as file:
            if (file):
                data = json.load(file)
                return data
    except FileNotFoundError:
        print("File not found!")
        pass
        
def create_file():
    try:
        if (os.path.exists("data.json")):
            pass
        else:
            with open("data.json", "x") as file:
                file.write(json.dumps(seed_data))
    except FileNotFoundError:
        print("File not found!")
        pass

def create_recipe(recipe):
    data = read_data()
    data.append(recipe)
    try:
        with open("data.json", "w") as file:
            file.write(json.dumps(data))
    except FileNotFoundError:
        print("File not found!")
        pass

def show_recipes():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            print("")
            for item in data:
                for key in item.keys():
                    print(key)
                    print(f"Produces: {item.get(key).get("quantity")}")
                    print("░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
                    for ingredient in item.get(key).get("recipe"):
                        print(f"{ingredient}: {item.get(key).get("recipe")[ingredient]}")
                    print("--------------------------------")

    except FileNotFoundError:
        print("File not found!")
        pass

def print_recipe_helper():
    print("Enter the item name: ")
    item_name = input("")
    add_items = True
    list_of_ingredients = []
    no_quantity = True
    quantity = 0
    while (add_items):
        print("Add an item + quantity required (ex: Stick:1), or enter to finish")
        res = input("")
        if (res == ""):
            add_items = False
        else:
            ingred = res.split(":")
            list_of_ingredients.append((ingred[0], int(ingred[1])))
    
    while (no_quantity):
        try:
            quantity = int(input("How many items will this make: "))

            no_quantity = False
        except ValueError:
            print("Please enter a number.")

    recipe = {}
    for ingred in list_of_ingredients:
        recipe[ingred[0]] = ingred[1]
    to_add = {item_name:{"recipe": recipe, "quantity": quantity}}
    create_recipe(to_add)

    print(f"Added {item_name} to the list of recipes!")