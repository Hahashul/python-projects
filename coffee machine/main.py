# Coffee Machine Project
from data import menu
from data import resources
profit=0

def check_resources(recipe):
    for item in recipe:
        if recipe[item]>resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True   
    
def process_money():
    print("Please insert coins.\n")
    total=int(input("how many 500 rupee notes?: "))*500
    total+=int(input("how many 200 rupee notes?: "))*200
    total+=int(input("how many 100 rupee notes?: "))*100
    total+=int(input("how many 50 rupee notes?: "))*50
    return total

def  transaction_successful(drink_cost,total_money):
    if drink_cost<=total_money:
        change=total_money-drink_cost
        print(f"Here is ₹{change} in change.")
        global profit
        profit+=drink_cost
        resources["money"]=profit
        return resources
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

def make_coffee(required_ingredients,drink_name):
    for item in required_ingredients:
        resources[item]=resources[item]-required_ingredients[item]
    print(f"\nHere is your {drink_name} ☕️. Enjoy!\n\n")


is_on=True
while is_on:
    choice=input("What would you like(espresso/latte/cappuccino):").lower()
    if choice=="off":
        is_on=False
    elif choice=="report":
        for item in resources:
            print(f"{item}: {resources[item]}")
        print("\n")    
    else:
        drink=menu[choice]
        if check_resources(drink["ingredients"]):
            total=process_money()
            if transaction_successful(drink["cost"],total):
                make_coffee(drink["ingredients"],choice)

