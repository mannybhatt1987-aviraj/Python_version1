print("====================school snack counter====================")

#Part 1 : Create snack boxes as Sets 

snack_box1 = {"chips","pie","juice","juice"}
snack_box2 = {"popcorn","pie","corn","ice-cream chocolate flavour"}
print(snack_box1)
print(snack_box2)

#Part 2 : Add a new snack to a Set

snack_box1.add("biscuits")
print(snack_box1)

#Part 3 : Find common snacks

common_snacks =  snack_box1.intersection(snack_box2)
print(f"Common snacks are {common_snacks}")

#Part 4 : Create an Array of Snack counts

import array as arr
snack_counts = arr.array("i" ,[1,4,5,7])

#Part 5 : Add items to the Array 

snack_counts.insert(0,6)
snack_counts.append(7)
print(snack_counts)

#Part 6 : count a reverse the Array 

print("number 2 occerence is ",snack_counts.count(2)) 
snack_counts.reverse()
print(f"reverse array {snack_counts}")

#Part 7 : summary
 
print("")
print("===== SCHOOL SNACK COUNTER =====")
print("Snack Box 1:", snack_box1)
print("Snack Box 2:", snack_box2)
print("Shared snacks:", common_snacks)
print("Snack counts:", snack_counts)
print("================================")

#The end 