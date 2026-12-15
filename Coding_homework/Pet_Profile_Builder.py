print("0==================================Pet Profile Builder==================================0")


#Part 1 : Create the simple Class

class pet:
    print("This is a pet class")

#Part 2 : Create an object 

pet_animal = pet()

#Part 3 : Create the PetProfile class

class PetProfile:
    
#Part 4 : Add a class attribute

  category = "pet"    
  
#Part 5 : Use the __init__ method 

def __init__ (self,name,animal_type,favourite_food,age):  
 
#Part 6 : Use self for instance attributes 

 self.name = name
 self.animal_type = animal_type
 self.favourite_food = favourite_food
 self.age = age
 
#Part 7 : Create pet obect

dog =  PetProfile("Fateh","Dog","savory, meaty foods with strong aromas.",6)
print(f"The name of the dog is {dog.name}")
print(f"The type is  {dog.animal_type}")
print(f"The age of the dog is {dog.age}")
print(f"What the dog likes to eat is {dog.favourite_food}")

dog =  PetProfile("Kesari","Dog","savory, meaty foods with strong aromas.",9)
print(f"The name of the dog is {dog.name}")
print(f"The type is  {dog.animal_type}")
print(f"The age of the dog is {dog.age}")
print(f"What the dog likes to eat is {dog.favourite_food}")

#Part 8 : Acces and printes attributes
#Already done in Part 7
#Part 9 : Run and Explore
#End of homework

#The End
#Bye-Bye