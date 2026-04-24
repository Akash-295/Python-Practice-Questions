
#making a class of items and its total price
class Cart:
    def __init__(self):    #constructor
        self.item=[]
        
    def add_item(self,price):   #method/function for add item's price
        self.item.append(price)
        
    def total_cost(self):   #method for calculate the total cost
        return sum(self.item)
    
    #method call
c1=Cart()
c1.add_item(200)
c1.add_item(150)
c1.add_item(50)

print("Items: ", c1.item)
print("total cost: ", c1.total_cost())