OUTPUT :

# Python Restaurant Program

print("Welcome to Python Restaurant")
print("------ MENU ------")
menu = {
    "Pizza": 150,
    "Burger": 80,
    "Pasta": 120,
    "Sandwich": 70,
    "Coffee": 50
}

for item, price in menu.items():
    print(f"{item} : {price}")

total = 0
order_more = "yes"

while order_more.lower() == "yes":
    item = input("\nEnter the item you want to order: ")
    if item in menu:
        total += menu[item]
        print(f"{item} added to your order.")
    else:
        print("Sorry, that item is not on the menu.")
    order_more = input("Do you want to order more items? (yes/no): ")

print(f"\nYour Total Bill = {total}")
print("Thank you! Visit Again")
