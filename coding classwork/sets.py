my_set = {"apple","mango","mango","kiwi"}
my_set2 = {"mango","strawberry","Raspberry","plum"}

print(my_set)
print("")
print(my_set2)
print("")

my_set.add("Watermelon")
print(my_set)
print("")

my_set3 = my_set.intersection(my_set2)
print(f"common fruits in both the basket is {my_set3}")
print("")

import array as arr

fruit_count = arr.array("i",[1,2,3,4,5,6,7,8,9])
print(f"fruit count is {fruit_count}")

fruit_count.insert(0,8)
fruit_count.append(9)
print(f"after insertion , fruit count : {fruit_count}")

print("number 2 occerence is ",fruit_count.count(2))
fruit_count.reverse()
print(f"reverse array is {fruit_count}")


