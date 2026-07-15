

class Product:

    def __init__(self,productID,productName,category,quantity,price):
        self.__productID = productID
        self.__productName = productName
        self.category = category
        self.quantity = quantity
        self.price = price
    
    def get_productID(self):
        return self.__productID
    
    def get_productName(self):
        return self.__productName
    
    def get_category(self):
        return self.category
    
    def get_quantity(self):
        return self.quantity
    
    def get_price(self):
        return self.price
    
    def set_productID(self,new_productID):
        self.__productID = new_productID

    def set_productName(self,new_productName):
        self.__productName = new_productName

    
    

        