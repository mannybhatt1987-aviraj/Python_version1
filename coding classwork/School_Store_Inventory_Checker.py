print("School Store Inventory Checker")

stationary = ["pencil","sharpener","eraser","penil colours"]
stationary_counts = [0,4,1,2]

inventry = {item:count for item,count in zip(stationary,stationary_counts)}
print(f"The inventry is : {inventry}")

#Next thing : Check the items that are in and out of stock

items_in_stock = [item for item in stationary if inventry[item] > 0]
print(f"Items left : {items_in_stock}")

#Ask the user for thier wanted stationary 

user_wanted_stationary = input("Which stationary you want to buy?")

if user_wanted_stationary not in inventry or inventry["pencil"] == 0:
    print("Out of stock")
    exit()
    
prices = [20,10,80,30,40]
markup = int(input("Enter the markup amount : "))

new_price = list(map(lambda p : p+markup , prices))
print(new_price)  

 