'''def show(roll,name,per):
    print()
    print()
    print()
    
show()'''

'''def caldiscount(distper=2):
    price=int(input("price of the product:"))
    dis=price*distper/100
    print("Discount per :",distper)
    print("Discount :",dis)
    fprice=price-dis
    print("Final Price:",fprice)
    
caldiscount(5)'''

def show(*args):
    print(args[3])
show(101,"MCA","Armaan",90.90)