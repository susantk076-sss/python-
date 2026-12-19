# Sure Since you are learning python, here is a simple coffee project that you can try out. It uses functions, dictionaries, loops, and user input to simulate a coffee machine. You can customize it further as you learn more about Python.


MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18
        },
        "cost": 1.5
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24
        },
        "cost": 3.0
    }
}
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

def check_resources(drink):
    """Returns True if there are sufficient resources to make the drink, False otherwise."""
    for item in MENU[drink]["ingredients"]:
        if MENU[drink]["ingredients"][item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    quarters = int(input("How many quarters?: "))  # 0.25
    dimes = int(input("How many dimes?: "))        # 0.10
    nickels = int(input("How many nickels?: "))    # 0.05
    pennies = int(input("How many pennies?: "))    # 0.01
    total = quarters * 0.25 + dimes * 0.10 + nickels * 0.05 + pennies * 0.01
    return total

def make_coffee(drink):
    """Deducts the required ingredients from the resources and makes the coffee."""
    for item in MENU[drink]["ingredients"]:
        resources[item] -= MENU[drink]["ingredients"][item]
    print(f"Here is your {drink}. Enjoy!")

machine_on = True

while machine_on:
    
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if choice == "off":
        machine_on = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
    elif choice in MENU:
        if check_resources(choice):
            payment = process_coins()
            if payment >= MENU[choice]["cost"]:
                change = round(payment - MENU[choice]["cost"], 2)
                if change > 0:
                    print(f"Here is ${change} in change.")
                make_coffee(choice)
            else:
                print("Sorry that's not enough money. Money refunded.")
    else:
        print("Invalid selection. Please choose again.")        