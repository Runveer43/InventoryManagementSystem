from src.inventory import Inventory

inventory_obj = Inventory()
inventory_obj.load_file()


print("=============INVENTORY MANAGEMENT SYSTEM==============")
c = 1
while c != 0:
    print('''
                        1. Add Product
                        2. Display Products
                        3. Search Product
                        4. Update Product
                        5. Delete Product
                        6. Low Stock Report
                        7. Stock Value
                        8. Total Inventory Value
                        9. Sort Products
                        10. Exit 
        ''')
    
    d = 1
    while d != 0:
        try:
            choice = int(input("Enter your choice: "))
            d = 0
        except ValueError:
            print("Please Enter integer choices only!!")
    
    match choice:
        case 1:
            inventory_obj.add_product()
        case 2:
            inventory_obj.display_products()
        case 3:
            e = 1
            while e != 0:
                try:
                    productID_key = int(input("Enter your ProductID to search: "))
                    e = 0
                except ValueError:
                    print("Please Enter integer productIDkey only!!")
            record = inventory_obj.search_product(productID_key)
            if record != []:
                print("PRODUCT FOUND, BELOW IS THE DETAILS: ")
                print(f"ID: {record[0]}")
                print(f"Name: {record[1]}")
                print(f"Category: {record[2]}")
                print(f"Quantity: {record[3]}")
                print(f"Price: {record[4]}")
            else:
                print("Product Not found in the inventory!!")
        case 4:
            f = 1
            while f != 0:
                try:
                    productID_key = int(input("Enter your ProductID to update: "))
                    f = 0
                except ValueError:
                    print("Please Enter integer productIDkey only!!")
            inventory_obj.update_product(productID_key)
        case 5:
            w = 1
            while w != 0:
                try:
                    productID_key = int(input("Enter your ProductID to delete: "))
                    w = 0
                except ValueError:
                    print("Please Enter integer productIDkey only!!")
            inventory_obj.delete_product(productID_key)
        case 6:
            inventory_obj.low_stock_report()
        case 7:
            p = 1
            while p != 0:
                try:
                    productID_key = int(input("Enter your ProductID to find Stock Value: "))
                    p = 0
                except ValueError:
                    print("Please Enter integer productIDkey only!!")
            inventory_obj.stock_value(productID_key)
        case 8:
            inventory_obj.total_inventory_value()
        case 9:
            inventory_obj.sort_products()
        case 10:
            print("Exiting IMS menu.............")
            c = 0
        case _:
            print("INVALID CHOICE, PLEASE RE ENTER CHOICE!!")


inventory_obj.save_file()
print("========================================================")





              



