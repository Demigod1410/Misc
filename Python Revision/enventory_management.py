inventory = {
    "pen": [120, 5],
    "notebook": [45, 40],
    "marker": [0, 25]
}

while True:
    print("\n----- SHOP INVENTORY MANAGER -----")
    print("1. Add / Restock Item")
    print("2. Sell Item")
    print("3. Display Low Stock Items")
    print("4. Show Total Inventory Value")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    ## 1. Add or Restock Item
    if choice == 1:
        item = input("Enter item name: ").lower()
        qty = int(input("Enter quantity: "))
        price = int(input("Enter price: "))

        if item in inventory:
            inventory[item][0] += qty
            print("Item restocked successfully!")
        else:
            inventory[item] = [qty, price]
            print("New item added successfully!")

    ## 2. Sell Item
    elif choice == 2:
        item = input("Enter item name: ").lower()

        if item in inventory:
            qty = int(input("Enter quantity to sell: "))

            if inventory[item][0] >= qty:
                inventory[item][0] -= qty
                print("Sale successful!")
            else:
                print("Insufficient stock!")
        else:
            print("Item not found!")

    ## 3. Display Low Stock Items
    elif choice == 3:
        print("\nLow Stock Items:")

        for item, details in inventory.items():
            if details[0] < 20:
                print(item, ":", details[0], "units")

    ## 4. Total Inventory Value
    elif choice == 4:
        total = 0

        for item, details in inventory.items():
            total += details[0] * details[1]

        print("Total Inventory Value: Rs.", total)

    ## 5. Exit
    elif choice == 5:
        print("Exiting Inventory Manager...")
        break

    else:
        print("Invalid choice! Try again.")