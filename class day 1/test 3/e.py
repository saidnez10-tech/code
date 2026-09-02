grade_book={"student_1":{"name":"ahmad","marks_earned":99.5},
            "student_2":{"name": "greg","marks_earned":100},
            "student_3":{"name":"mohammad", "marks_earned":96},
            "student_4":{"name":"omar","marks_earned":97},
            "student_5":{"name": "ali","marks_earned":100}}
print(grade_book)
total=0
for i in grade_book:
    total+=grade_book[i]["marks_earned"]
print(total)
average=total/len(grade_book)
print(average)
def get_marks(abc):
    return grade_book[abc]["marks_earned"]
print(max(grade_book,key=get_marks))
print(min(grade_book,key=get_marks))
name=input("whats your name")
for i in grade_book:
    if grade_book[i].get("name")==name:
        print(name)
        break
    else:
        print("not found")