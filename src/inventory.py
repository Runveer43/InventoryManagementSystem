from src.product import Product
import ast

import os

current_dir = os.path.dirname(__file__)
project_dir = os.path.dirname(current_dir)
file_path = os.path.join(project_dir, "inventory.txt")




class Inventory:

    def __init__(self):
        self.products = []
        


    def add_product(self):
        a = 1
        while a != 0:
            try:
                productID = int(input("Enter your product ID: "))
                record = self.search_product(productID)
                if record == []:
                    a = 0
                else:
                    print("The productID is already present!! Enter unique ID")
            except ValueError:
                print("Enter integer ID!!")
        
        productName = input("Enter Product Name: ")
        category = input("Enter the category: ")

        b = 1
        while b != 0:
            try:
                quantity = int(input("Enter the quantity: "))
                b = 0
            except ValueError:
                print("Enter integer quantity!!")

        c = 1
        while c != 0:
            try:
                price = float(input("Enter your price: "))
                c = 0
            except ValueError:
                print("Enter float price!!")
        
        product_obj = Product(productID,productName,category,quantity,price)
        x = product_obj.get_productID()
        y = product_obj.get_productName()
        z = product_obj.get_category()
        m = product_obj.get_quantity()
        n = product_obj.get_price()

        self.products.append([x,y,z,m,n])
        print("Product Added Successfully!!")
       


    def display_products(self):
        print(f"{'ID':<8}{'Name':<15}{'Category':<15}{'Qty':<8}{'Price':<10}")
        print('-' * 56)
        for record in self.products:
            print(f"{record[0]:<8}"
                  f"{record[1]:<15}"
                  f"{record[2]:<15}"
                  f"{record[3]:<8}"
                  f"{record[4]:<10}")
            


    def search_product(self,productID_key):
        for record in self.products:
            if record[0] == productID_key:
                return record
        return []
    


    def update_product(self,productID_key):
        record = self.search_product(productID_key)
        if record != []:
            d = 1
            while d != 0:
                print('''
                         1. Update Quantity
                         2. Update Price 
                         3. Exit''')
                e = 1
                while e != 0:
                    try:
                        choice = int(input("Enter your choice: "))
                        e = 0
                    except ValueError:
                        print("Enter integer choices please!!")
                    
                match choice:
                    case 1:
                        a = 1
                        while a != 0:
                            try:
                                new_quantity = int(input("Enter the new quantity: "))
                                record[3] = new_quantity
                                a = 0
                            except ValueError:
                                print("Enter integer quantity only!!")
                        print("Updated success!!")
                    case 2:
                        b = 1
                        while b != 0:
                            try:
                                new_price = float(input("Enter the new price: "))
                                record[4] = new_price
                                b = 0
                            except ValueError:
                                print("Enter float prices only!!")
                        print("Updated success!!")
                    case 3:
                        print("Exiting updating menu...")
                        d = 0
                    case _:
                        print("invalid choice!! Re enter Again!")
        else:
            print("The Record not found, so cannot be updated!!")
    


    def delete_product(self,productID_key):
        record = self.search_product(productID_key)
        if record != []:
            self.products.remove(record)
            print("The product got deleted!!")
        else:
            print("The revord not found, so cannot be deleted!!")
    


    def low_stock_report(self):
        z = 1
        while z != 0:
            try:
                threshold = int(input("Enter the Threshold: "))
                z = 0
            except ValueError:
                print("Enter Only Integer threshold!!")
        print("LOW STOCKS FOR: ")
        for record in self.products:
            if record[3] <= threshold:
                print(f"ID: {record[0]} Name: {record[1]} Qty: {record[3]}")
    


    def total_inventory_value(self):
        total = 0
        for record in self.products:
            cost = record[3] * record[4]
            total += cost
        print(f"TOTAL INVENTORY VALUE : ₹{total}")
    


    def sort_products(self):

        print('''
                1. Sort By Name
                2. Sort By Price
                3. Sort By Quantity
            ''')
        e = 1
        while e != 0:
            try:
                choice = int(input("Enter your choice: "))
                e = 0
            except ValueError:
                print("Enter integer choices please!!")

        match choice:
            case 1:
                g = 1
                while g != 0:
                    r = 1
                    while r != 0:
                        try:
                            option = int(input("Enter 1 for ASC / 0 for DESC: "))
                            r = 0
                        except ValueError:
                            print("Enter integer option only!!")
                    
                    if option == 1:
                        self.products.sort(key = lambda record: record[1])
                        self.display_products()
                        g = 0
                    elif option == 0:
                        self.products.sort(key = lambda record: record[1], reverse = True)
                        self.display_products()
                        g = 0
                    else:
                        print("WRONG Choice !!")

            case 2:
                f = 1
                while f != 0:
                    v = 1
                    while v != 0:
                        try:
                            option = int(input("Enter 1 for ASC / 0 for DESC: "))
                            v = 0
                        except ValueError:
                            print("Enter integer option only!!")

                    if option == 1:
                        self.products.sort(key = lambda record: record[4])
                        self.display_products()
                        f = 0
                    elif option == 0:
                        self.products.sort(key = lambda record: record[4], reverse = True)
                        self.display_products()
                        f = 0
                    else:
                        print("WRONG Choice !!")
                
            case 3:
                h = 1
                while h != 0:
                    t = 1
                    while t != 0:
                        try:
                            option = int(input("Enter 1 for ASC / 0 for DESC: "))
                            t = 0
                        except ValueError:
                            print("Enter integer option only!!")
                
                    if option == 1:
                        self.products.sort(key = lambda record: record[3])
                        self.display_products()
                        h = 0
                    elif option == 0:
                        self.products.sort(key = lambda record: record[3],reverse = True)
                        self.display_products()
                        h = 0
                    else:
                        print("WRONG Choice !!")
                
            case _:
                print("invalid choice!!")
        


    def stock_value(self,productID_key):
        record = self.search_product(productID_key)
        if record != []:
            stock_cost = record[3] * record[4]
            print(f"Product ID: {productID_key}")
            print(f"Product Name: {record[1]}")
            print(f"Stock Value: ₹{stock_cost}")
        else:
            print("The product not found, so stock value cant be calculated!!")


    def save_file(self):
        with open(file_path, 'w') as wf:
            for record in self.products:
                wf.write(str(record))
                wf.write("\n")
        print(''' 
                Data Saved Successfully
                THANK YOU FOR USING INVENTORY MANAGEMENT SYSTEM''')
    

    def load_file(self):
        try:
            with open(file_path, 'r') as rf:
                for line in rf:
                    if line.strip() != '':
                        self.products.append(ast.literal_eval(line))
        except FileNotFoundError:
            print("File Not found!!")



