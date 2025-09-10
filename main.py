import art

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

COINS = {
    "quarter": 0.25,
    "dime": 0.10,
    "nickle": 0.05,
    "penny": 0.01
}

machine_on = True

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def total_user_cash(qtr, dm, nkl, pen, denominations):
    """Calculates the total amount of cash inserted by the user."""
    user_payment = []

    tot_qtr = qtr * denominations["quarter"]
    tot_dm = dm * denominations["dime"]
    tot_nkl = nkl * denominations["nickle"]
    tot_pen = pen * denominations["penny"]

    user_payment.extend([tot_qtr, tot_dm, tot_nkl, tot_pen])

    total = sum(user_payment)

    return round(total, 2)

def check_resources(drink_ingredients):
    """Checks if there are enough resources to make the coffee."""
    for ingredient in drink_ingredients:
        if drink_ingredients[ingredient] > resources[ingredient]:
            print(f"Sorry, we don't have enough {ingredient}.")
            return False
    return True

def make_coffee(drink_name, drink_ingredients):
    """Makes the drink, and removes the ingredients from resources."""
    for ingredient in drink_ingredients:
        resources[ingredient] -= drink_ingredients[ingredient]
    print(f"Here's your {drink_name} ☕. Enjoy!\n\n\n")

machine_cash_drawer = 0

print(art.logo)

while machine_on:
    report = (f"\nReport\nMilk: {resources["milk"]}\nWater: {resources["water"]}\nCoffee: "
              f"{resources["coffee"]}\nMoney: ${machine_cash_drawer:.2f}")

    user_order = input("Welcome! 😊  What can we get you? Espresso, Latte or Cappuccino"
                       "\nYou can place your order, by typing the name of the drink. Type here:\n").lower()

    if user_order == "report":
        print(report)
    elif user_order == "off":
        machine_on = False
        break
    else:
        price = MENU[user_order]["cost"]
        order_ingredients = MENU[user_order]["ingredients"]

        print(f"\nThat will be ${price:.2f}, please insert your coins. We accept, Quarters, Dimes, Nickles and Pennies.\n")
        quarters = int(input("Insert number of Quarters:\n"))
        dimes = int(input("Insert number of Dimes:\n"))
        nickles = int(input("Insert number of Nickles:\n"))
        pennies = int(input("Insert number of Pennies:\n"))

        user_cash = total_user_cash(quarters, dimes, nickles, pennies, COINS)

        print(f"\nYou have inserted: ${user_cash}.\n")

        if user_cash == price:
            machine_cash_drawer = machine_cash_drawer + user_cash
            print("You have exact change. No change needed.\n")
            if check_resources(order_ingredients):
                make_coffee(user_order, order_ingredients)
        elif user_cash > price:
            change = user_cash - price
            machine_cash_drawer = machine_cash_drawer + price
            print(f"You inserted ${user_cash:.2f}, your drink is ${price:.2f}, your change is ${change:.2f}.\n")
            if check_resources(order_ingredients):
                make_coffee(user_order, order_ingredients)
        else:
            print("You don't have enough money, money refunded.\nSorry, no coffee for you.\n\n\n")