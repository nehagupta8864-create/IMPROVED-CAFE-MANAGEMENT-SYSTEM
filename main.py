
# Cafe Management System

menu= {
    "Pizza":100,
    "Burger":100,
    "Cheese Burger":150,
    "Maggi":50,
    "Coffee":60,
    "Tea":80,
    "Garlic Bread":200,
    "Paratha":40,
    "Aloo Paratha":50,
    "Salad":150,
    "Pasta":200,
    "Red Sause Pasta":130
}

print(menu)

print("-----------Welcome to Brunny's Cafe--------------")
print("Here is the menu:\n")
for items, price in menu.items():
    print(f"{items}: Rs.{price}")

order_total= 0
item_1= input("Enter the name of item you want to order: ")
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"Your item {item_1} has been added to your order.")
else:
    print(f"Ordered item {item_1} is not available yet.")
    print(f"Please choose another item given below: ")
    for items,price in menu.items():
        print(f"{items}: Rs.{price}")

another_item= input("Do you want to order another item? (yes/no)")
if (another_item== "yes"):
    for items,price in menu.items():
        print(f"{items}: Rs. {price}")
    item_2= input("Enter the name of item you want to order: ")
    if item_2 in menu:
        order_total+=menu[item_2]
        print(f"Your item {item_2} has been added in your order: ")
    else:
        print(f"Ordered item {item_2} is not available yet.")
        print(f"Please enter the items given below: ")
        for items,price in menu.items():
            print(f"{items}: Rs.{price}")

print(f"The total amount of items to pay is Rs.{order_total}.")
# Cafe Management system using while loop
menu= {
    "Pizza":100,
    "Burger":100,
    "Cheese Burger":150,
    "Maggi":50,
    "Coffee":60,
    "Tea":80,
    "Garlic Bread":200,
    "Paratha":40,
    "Aloo Paratha":50,
    "Salad":150,
    "Pasta":200,
    "Red Sause Pasta":130
}

print(menu)

print("-----------Welcome to Brunny's Cafe--------------")
print("Here is the menu:\n")
for items, price in menu.items():
    print(f"{items}: Rs.{price}")

order_total= 0

while True:
    item_1= input("Enter the name of item you want to order: ")

    if item_1 in menu:
        order_total+=menu[item_1]
        print(f"Your item {item_1} has been added to your order.")
    else:
        print(f"Ordered item {item_1} is not available yet.")
        print(f"Please choose another item given below: ")
        for items,price in menu.items():
            print(f"{items}: Rs.{price}")
        continue

    another_item= input("Do you want to order another item? (yes/no): ")

    if another_item.lower() != "yes":
        break

print(f"The total amount of items to pay is Rs.{order_total}.")

