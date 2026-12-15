class parrot:
    speices = "bird"
    def __init__(self,name,age):
        self.name = name
        self.age =  age
        
        
#Print paragraph

blue = parrot("Chess",8)
print(f"The name of parrot is {blue.name}")
print(f"The age of Chess is {blue.age}")
print(f"The speices is {blue.speices}")
print("")       
woo = parrot("Woo",10)
print(f"The name of parrot is {woo.name}")
print(f"The age of Chess is {woo.age}")
print(f"The speices is {woo.speices}")
  