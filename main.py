from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

drinks_menu = Menu()
machine = CoffeeMaker()
money_machine = MoneyMachine()

is_machine_on = True
while is_machine_on:
    choice = input(f"What would you like? ({drinks_menu.get_items()}): ").lower()
    if choice == "off":
        is_machine_on = False
    elif choice == "report":
        machine.report()
        money_machine.report()
    else:
        drink = drinks_menu.find_drink(choice)
        if machine.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            machine.make_coffee(drink)