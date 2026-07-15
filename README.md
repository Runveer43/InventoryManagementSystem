# 📦 Inventory Management System

A comprehensive console-based Inventory Management System developed using **Python**, **Object-Oriented Programming (OOP)**, **File Handling**, **Exception Handling**, **Searching**, and **Sorting** concepts.

The system allows users to manage inventory records efficiently through a menu-driven interface. Product information is stored permanently in a text file, ensuring that data remains available even after the program is closed and restarted.

---

# 🚀 Project Features

### Product Management

* Add New Products
* Display All Products
* Search Product by Product ID
* Update Product Quantity
* Update Product Price
* Delete Existing Products

### Inventory Analysis

* Generate Low Stock Reports
* Calculate Individual Product Stock Value
* Calculate Total Inventory Value

### Data Organization

* Sort Products by Name
* Sort Products by Price
* Sort Products by Quantity
* Ascending and Descending Sorting Options

### Data Persistence

* Save Inventory Records to File
* Load Existing Records Automatically

### Reliability

* Exception Handling for Invalid Inputs
* Duplicate Product ID Prevention
* Menu Validation
* Safe File Loading

---

# 🏗️ Project Structure

```text
Inventory-Management-System/
│
├── main.py
├── inventory.txt
│
└── src/
    ├── __init__.py
    ├── product.py
    └── inventory.py
```

---

# 📚 Object-Oriented Programming Concepts Used

## 1. Class

Two classes are used in this project:

* Product
* Inventory

---

## 2. Object

Objects created in the system:

```python
product_obj
inventory_obj
```

---

## 3. Encapsulation

Private attributes are used inside the Product class:

```python
self.__productID
self.__productName
```

These attributes cannot be accessed directly from outside the class and are accessed through getter and setter methods.

---

## 4. Abstraction

The user interacts with inventory operations through methods without needing to know how the internal logic is implemented.

Example:

```python
inventory_obj.add_product()
inventory_obj.delete_product()
inventory_obj.sort_products()
```

---

## 5. Modularity

The project is divided into separate files:

* product.py → Product Class
* inventory.py → Inventory Operations
* main.py → User Interface & Program Flow

This makes the code easier to maintain and understand.

---

# 📄 File Descriptions

---

# 1️⃣ main.py

This file acts as the entry point of the application.

It is responsible for:

* Creating the Inventory object
* Loading inventory records
* Displaying the menu
* Accepting user choices
* Calling Inventory methods
* Saving inventory data before exiting

---

## Program Flow

```text
Program Starts
       ↓
Create Inventory Object
       ↓
Load Existing Data
       ↓
Display Menu
       ↓
Perform Operations
       ↓
Save Data
       ↓
Exit Program
```

---

## Menu Options

```text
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
```

---

# 2️⃣ product.py

This file contains the Product class.

The Product class represents a single product inside the inventory.

Every product contains:

* Product ID
* Product Name
* Category
* Quantity
* Price

---

## Constructor

### **init**()

Initializes a Product object.

### Parameters

| Parameter   | Description       |
| ----------- | ----------------- |
| productID   | Unique Product ID |
| productName | Product Name      |
| category    | Product Category  |
| quantity    | Available Stock   |
| price       | Product Price     |

---

## Product Class Attributes

### Private Attributes

```python
self.__productID
self.__productName
```

### Public Attributes

```python
self.category
self.quantity
self.price
```

---

# Product Class Methods

---

## get_productID()

Returns the Product ID.

### Return Type

```python
int
```

---

## get_productName()

Returns the Product Name.

### Return Type

```python
str
```

---

## get_category()

Returns the Product Category.

### Return Type

```python
str
```

---

## get_quantity()

Returns the Product Quantity.

### Return Type

```python
int
```

---

## get_price()

Returns the Product Price.

### Return Type

```python
float
```

---

## set_productID(new_productID)

Updates the Product ID.

### Parameter

```python
new_productID
```

---

## set_productName(new_productName)

Updates the Product Name.

### Parameter

```python
new_productName
```

---

# 3️⃣ inventory.py

This file contains the Inventory class.

The Inventory class is responsible for managing all inventory operations.

---

## Constructor

### **init**()

Creates an empty product list.

```python
self.products = []
```

This list stores all product records.

---

# Inventory Class Methods

---

## add_product()

Adds a new product into the inventory.

### Functionality

* Accepts Product ID
* Checks for duplicate Product IDs
* Accepts Product Name
* Accepts Category
* Accepts Quantity
* Accepts Price
* Creates Product Object
* Stores Product Record

### Example

```text
Product ID: 101
Product Name: Laptop
Category: Electronics
Quantity: 10
Price: 50000
```

### Output

```text
Product Added Successfully!!
```

---

## display_products()

Displays all products in a formatted tabular structure.

### Example Output

```text
ID      Name           Category       Qty     Price
--------------------------------------------------------
101     Laptop         Electronics    10      50000
102     Mouse          Accessories    25      500
103     Keyboard       Accessories    15      1200
```

---

## search_product(productID_key)

Searches for a product using Product ID.

### Parameter

```python
productID_key
```

### Returns

If found:

```python
[101, 'Laptop', 'Electronics', 10, 50000]
```

If not found:

```python
[]
```

### Searching Technique

Linear Search

### Time Complexity

```text
O(n)
```

---

## update_product(productID_key)

Updates product information.

### Available Options

```text
1. Update Quantity
2. Update Price
3. Exit
```

### Example

```text
Old Quantity = 10
New Quantity = 25
```

Output:

```text
Updated success!!
```

---

## delete_product(productID_key)

Deletes a product from inventory.

### Functionality

* Searches product
* Removes record from inventory list

### Output

```text
The product got deleted!!
```

---

## low_stock_report()

Displays products whose quantity is less than or equal to a threshold value.

### Example

Threshold:

```text
5
```

Output:

```text
LOW STOCKS FOR:
ID: 102 Name: Mouse Qty: 2
ID: 104 Name: Printer Qty: 5
```

---

## stock_value(productID_key)

Calculates stock value for a specific product.

### Formula

```text
Stock Value = Quantity × Price
```

### Example

```text
Quantity = 10
Price = 50000

Stock Value = 500000
```

---

## total_inventory_value()

Calculates total inventory worth.

### Formula

```text
Total Inventory Value =
Σ (Quantity × Price)
```

### Example

```text
Laptop   = 500000
Mouse    = 12500
Keyboard = 18000

Total Inventory Value = 530500
```

---

## sort_products()

Sorts inventory records.

### Sorting Options

#### Sort by Name

```text
A → Z
Z → A
```

#### Sort by Price

```text
Low → High
High → Low
```

#### Sort by Quantity

```text
Small → Large
Large → Small
```

### Sorting Technique

Python Built-in Sort

Example:

```python
self.products.sort(key=lambda record: record[1])
```

### Time Complexity

```text
O(n log n)
```

---

## save_file()

Stores inventory records inside:

```text
inventory.txt
```

### Example Saved Record

```text
[101, 'Laptop', 'Electronics', 10, 50000]
```

### Purpose

Provides permanent data storage.

---

## load_file()

Loads inventory records from:

```text
inventory.txt
```

### Functionality

* Opens file
* Reads each line
* Converts text back into list format
* Restores inventory data

### Exception Handling

Handles:

```python
FileNotFoundError
```

Example:

```text
File Not found!!
```

---

# 💾 Data Persistence

The project stores all records inside:

```text
inventory.txt
```

Data is automatically:

### Loaded at Startup

```python
inventory_obj.load_file()
```

### Saved at Exit

```python
inventory_obj.save_file()
```

This ensures inventory records are preserved between program executions.

---

# 🛡️ Exception Handling

The project uses try-except blocks extensively to prevent crashes caused by invalid user input.

Handled Exceptions:

* Invalid Product ID
* Invalid Quantity
* Invalid Price
* Invalid Threshold
* Invalid Menu Choice
* Missing Inventory File

This improves reliability and user experience.

---

# 🔍 Algorithms Used

| Operation      | Technique            |
| -------------- | -------------------- |
| Search Product | Linear Search        |
| Sort Products  | Python Sort + Lambda |
| Data Storage   | File Handling        |
| Data Recovery  | ast.literal_eval()   |

---

# ▶️ How to Run

Navigate to the project directory and execute:

```bash
python main.py
```

---

# 🎯 Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming
* Encapsulation
* Classes and Objects
* Getter and Setter Methods
* File Handling
* Exception Handling
* Searching Algorithms
* Sorting Algorithms
* Modular Programming
* Data Persistence
* Menu Driven Applications

---

# 👨‍💻 Author

**Runveer Rai**
B.Tech Computer Science & Engineering

A Python-based Inventory Management System developed to strengthen understanding of Object-Oriented Programming, File Handling, Searching, Sorting, and Exception Handling concepts.
