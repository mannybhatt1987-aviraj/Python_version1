student_data = {"Roll no." : 8 , "Name" : "Aviraj " , "Subject Details" : "E.V.S (Enviormentical science),maths and Punjabi (lanuage)"}
print(student_data)
print("")

student_data.get("Roll no.5" , "Not found ")
print("")

student_data ["Name"] = "Divya"
print("")
student_data ["Roll no."] = 1
print("")
student_data ["Subject Details"] = "Pakistani and Afghanistani "
print(student_data)
print("")


cleaned_data_dictionary = {}
seen_records_list = []

details = {"name": "Aviraj", "roll no.": 8, "subject details": "Maths"}
student_id = 1  
unique_key = (details["name"], details ["roll no."] , details ["subject details"]) 
 
if unique_key not in seen_records_list:
         seen_records_list.append(unique_key)
         cleaned_data_dictionary[student_id] = details
         
student_data = cleaned_data_dictionary

print(student_data) 

student_data.pop("Roll no. 5 ", "not found")     

len(student_data)

for student_id, details in student_data.items():
    unique_key = (details["name"], details ["roll no."] , details ["subject details"])
   