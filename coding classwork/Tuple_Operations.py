tuple = ("Aviraj",True,600,"Yuvraj")
print(tuple)

tuple2 = ("Aviraj","Yuvraj","Gunveer","Gunreet")
print(tuple2)

tuple2 = tuple2 + ("Noor",)
print(tuple2)

print(tuple2.count(4))
 
 
 
weather = (0,1,0,0,0,0,1)

sunny = 0
winter = 0
 
for i in weather:
    if i == 1:
        sunny +=1
    else : 
        winter += 1
    if sunny > 1:
        print("Good Weather")
    else :
        print("Bad Weather")        
             