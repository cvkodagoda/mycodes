#THIS IS MY CODE
items = []


#1.adding
def add_item():
    code = input("Enter Item Code: ")

    if find_item(code) != None:
        print("Item already exists!")
        return

    name = input("Enter Item Name: ")
    price = float(input("Enter Unit Price: "))
    quantity = int(input("Enter Quantity: "))

    item = {
        "code": code,
        "name": name,
        "price": price,
        "quantity": quantity
    }

    items.append(item)
    print("Item added successfully!")

#2.view items
def view_items():
    if len(items) == 0:
        print("No items available.")
    else:
        for item in items:
            print(item)



#3.search item
def search_item():
    code = input("Enter Item Code: ")

    item = find_item(code)

    if item != None:
        print("Item Found:", item)
    else:
        print("Item not found!")

def find_item(code):
    for item in items:
        if item["code"] == code:
            return item

    return None





#4.calculate bill
def calculate_bill(price, quantity):
    return price * quantity


#5.sell item
def sell_item():
    code = input("Enter Item Code: ")

    item = find_item(code)

    if item != None:
        quantity = int(input("Enter Quantity to Sell: "))

        if quantity <= item["quantity"] and quantity > 0:

            bill = calculate_bill(item["price"], quantity)

            item["quantity"] = item["quantity"] - quantity

            print("Sale Successful!")
            print("Total Bill: Rs.", bill)

        else:
            print("Not enough stock!")

    else:
        print("Item not found!")


#6.restock item
def restock_item():
    code = input("Enter Item Code: ")

    item = find_item(code)

    if item != None:
        quantity = int(input("Enter Quantity to Add: "))

        if quantity > 0:
            item["quantity"] = item["quantity"] + quantity
            print("Stock updated successfully!")
        else:
            print("Invalid quantity!")

    else:
        print("Item not found!")


#7.low stock items
def low_stock_items():
    found = False

    for item in items:
        if item["quantity"] < 5:
            print(item)
            found = True

    if found == False:
        print("No low stock items!")


#menu
while True:

    print("\n===== SHOP INVENTORY SYSTEM =====")
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Sell Item")
    print("5. Restock Item")
    print("6. Show Low Stock Items")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_item()

    elif choice == "2":
        view_items()

    elif choice == "3":
        search_item()

    elif choice == "4":
        sell_item()

    elif choice == "5":
        restock_item()

    elif choice == "6":
        low_stock_items()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")

#END OF THE CODE
