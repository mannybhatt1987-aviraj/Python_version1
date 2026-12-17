marks = {"Ronav" : 98 , "Aadhya" : 55 , "Aviraj" : 98.5 , "Viransh" : 95 , "Cody" : 89}

overall_marks = input("Search a student :  ")
student_marks = marks.get(overall_marks)                    
total = sum(marks.values())
average = total / len(marks)

print(f"class average {average}")

Topper_of_the_class = max(marks, key=marks.get)
lowest_marks = min(marks, key = marks.get)

print(f"Topper's name is {Topper_of_the_class}")
print(f"Lowest marks  is of  {lowest_marks}")


if student_marks is not None:

    print(overall_marks, "Marks are" , student_marks)
else:
    print("Student not found")    
                                         