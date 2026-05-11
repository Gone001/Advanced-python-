store={"pants":{"Jack&Jones":3000,"peter_england":79999,"Amiri":80000},
       "shirts":{"Gucci":2500,"tommy hilfiger":3000,"calvin klien":4000},
       "jackets":{"Gucci":7000,"tommy hilfiger":6000,"calvin klien":75000},
       "Shoes":{"Gucci":8900,"Bata":5000,"Nike":4000}}
        
while True:

    print("\n========= RETAIL STORE =========")

    print("""
1. Show Inventory
2. Add Item
3. Update Item
4. Delete Item
5. Search Item
6. Exit
""")

    choice = input("Enter your choice: ").strip()
    # SHOW INVENTORY
    if choice == "1":
        print("\n===== INVENTORY =====")
        for category, brands in store.items():
            print(f"\n{category.upper()}")
            for brand, price in brands.items():
                print(f"{brand} : ₹{price}")
    # ADD ITEM
    elif choice == "2":
        category = input("Enter category: ").strip().lower()
        brand = input("Enter brand name: ").strip()
        price = int(input("Enter price: "))
        # agar category nahi hai toh create karo
        if category not in store:
            store[category] = {}
        store[category][brand] = price
        print(f"{brand} added successfully!")
    # UPDATE ITEM
    elif choice == "3":
        category = input("Enter category: ").strip().lower()
        brand = input("Enter brand name: ").strip()
        if category in store and brand in store[category]:
            new_price = int(input("Enter new price: "))
            store[category][brand] = new_price
            print("Item updated successfully!")
        else:
            print("Item not found!")
    # DELETE ITEM
    elif choice == "4":
        category = input("Enter category: ").strip().lower()
        brand = input("Enter brand name: ").strip()
        if category in store and brand in store[category]:
            del store[category][brand]
            print("Item deleted successfully!")
        else:
            print("Item not found!")
    # SEARCH ITEM
    elif choice == "5":
        item = input("Enter item name: ").strip().lower()
        found = False
        for category, brands in store.items():
            for brand, price in brands.items():
                if brand.lower() == item:
                    print(f"Category : {category}\nBrand  : {brand}\nPrice  : ₹{price}")
                    found = True
        if not found:
            print("Item not found!")
    #EXIT
    elif choice == "6":

        print("Exiting program...")
        break

    else:
        print("Invalid choice!")