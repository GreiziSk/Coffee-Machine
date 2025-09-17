MENU = {
    "espresso":{
        "ingredients":{
            "water":50,
            "coffee":18,
        },
        "cost":1.5,
    },
    "latte":{
        "ingredients":{
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost":2.5,
    },
    "cappucino":{
        "ingredients":{
            "water": 250,
            "milk": 100,
            "coffee": 24
        },
        "cost":3.0,
    }

}

resources= {
    "water":300,
    "milk":400,
    "coffee":150,
}

money = 0
def is_sufficient(order_ingredients):
    is_enough = True
    for items in order_ingredients:
       if order_ingredients[items]>= resources[items]:
        print(f"sorry there is not enough {items}")
        is_enough = False
    return is_enough

def report():
    print(f"water left {resources["water"]}ml")
    print(f"milk left {resources["milk"]}ml")
    print(f"coffee left {resources["coffee"]}gr")
    print(f"total in the machine {money}$ ")

def coin_counter():
    print("please insert coins: ")
    total = int(input("how many quarters will you enter :")) * 0.25
    total += int(input("how many dimes will you enter :")) * 0.10
    total += int(input("how many nickels will you enter :")) * 0.05
    total += int(input("how many pennies will you enter :")) * 0.01
    return  total

def transaction(money_recieved,drink_cost):
     if money_recieved >= drink_cost:
         change = round(money_recieved - drink_cost, 2)
         print(f"here is ${change} in change ")
         global money
         money += drink_cost
         return True
     else:
         print("sorry you dont have enough money for this beverage")
         return False

def making_coffee(drink_name,ingredients):
    for items in ingredients:
        resources[items] -= ingredients[items]
    print(f"here is you {drink_name} enjoy")



machine_working = True
while machine_working:
    choice = input("what would you like to drink(espresso/latte/cappucino): ").lower()
    if choice == "report":
       report()
    elif choice =="off":
        machine_working = False
    else:
        drink = MENU[choice]
        if is_sufficient(drink["ingredients"]):
            payment = coin_counter()
            if transaction(payment,drink["cost"] ):
                making_coffee(choice,drink["ingredients"])
