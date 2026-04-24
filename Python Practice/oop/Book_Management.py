#making a class for book Discount
class Book:
    def __init__(self, title, author, price):
        self.title=title
        self.author=author
        self.price=price
        
    #method/function for applying a discount
    def Discount(self, percent):
        discount=self.price*(percent/100)
        return self.price-discount
    
#method call
B1=Book('Miracles of Your Mind', 'Dr. Josheph Merphy', 300) #object Attributes
print("Price of the Book: ", B1.price)
print("Discounted Price: ", B1.Discount(15))