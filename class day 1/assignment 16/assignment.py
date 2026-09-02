student_data={
    "id1":{"name":"Mohammed", "age":16, "main_subject":"English"},
    "id2":{"name":"Ahmad","age": 15, "main_subject":"math"}, 
    "id3":{"name":"malik", "age":17, "main_subject":"Science"}, 
    "id4":{"name":"Ahmad","age": 15, "main_subject":"math"}}
print(student_data)
print("")
print(student_data.get("id1",))
print(student_data.get("id4"))
student_data["id4"]={
    "name":"Issa"
                     ,"age":14,
                       "main_subject": "Math"}
print("")
print(student_data["id4"])
print("")
removed_students=student_data.pop("id4")
print(len(student_data))