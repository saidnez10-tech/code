empty_list=[]
print()
student_marks=[18, 19,20, 20, 17.5]
print("Student marks:",student_marks)
print("Amount of marks",len(student_marks))
print("First mark is",student_marks[0])
print("Last marks is",student_marks[-1])
student_marks=student_marks[0:5]
print("First 5 marks", student_marks)
student_marks=student_marks[::-1]
print(student_marks)
def match_marks(marks_list):
    count=0
    matched_marks=[]
    for mark in marks_list:
        mark_text=str(mark)
        if len(mark_text) > 1 and mark_text[0]==mark_text[-1]:
            count+=1
            matched_marks.append(mark)
            print(matched_marks)
            return count
        total=0
        for mark in student_marks:
            total+=mark
            average=total/len(student_marks)
            print("total is", total)
            print("The average is", average)
            print("smallest mark is",student_marks[0])
            print("the largest mark is",student_marks[-1])