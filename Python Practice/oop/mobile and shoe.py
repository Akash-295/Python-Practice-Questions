def purchase_shoe(price, material):
    if material=='lether':
        tax=5
    else:
        tax=2
    total_price=price+price*2/100
    
    print(f"Total Price of Shoe {total_price}")
    
def purchase_mobile(price, brand):
    if brand=='Apple':
        discount=10
    else:
        discount=5
    total_price=price-price*discount/100
    print(f"Total price of the Mobile is {total_price}")

purchase_shoe(1000,"lether")
purchase_mobile(100000,'Apple')
    
