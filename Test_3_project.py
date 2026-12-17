marks = {"Ronav" : 98 , "Aadhya" : 55 , "Aviraj" : 98.5 , "Viransh" : 95 , "Cody" : 89}

overall_marks = input("Search a student :  ")
student_marks = marks.get()

if overall_marks == "Ronav":
    print("Ronav's Marks are 98")
elif overall_marks == "Aviraj":
    print("Aviraj's marks are 98.5")
elif overall_marks == "Viransh":
    print("Viransh's marks are 95")
elif overall_marks == "Cody":
    print("Cody's marks are 89")
elif overall_marks == "Aadhya":
    print("Aadhya's marks are 55")
else : 
    print("No student")
                    
total = sum(marks.values())
average = total / len(marks)

print(f"class average {average}")

Topper_of_the_class = max(marks, key=marks.get)
lowest_marks = min(marks, key = marks.get)

print(f"Topper's name is {Topper_of_the_class}")
print(f"Lowest marks  is of  {lowest_marks}")



                                         