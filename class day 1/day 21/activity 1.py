# Step 1: Create student_data, a dictionary holding four students, each with their own nested details.
student_data={"id1": {"name": "Ahmad", "grade": 7, "subjects":"Math and Arabic"},
        "id2": {"name": "Hamza", "grade": 9, "subjects":"Math and English"}, 
              "id3": {"name": "Mohammad", "grade": 8, "subjects":"Science and Arabic"},  "id4": {"name": "Ahmad", "grade": 7, "subjects":"Math and Arabic"}}
# Step 2: Create two empty containers - a result dictionary and a seen_keys list.
result_dictionary={}
seen_keys=[]
# Step 3: Loop through every student ID and its details inside student_data.
for id,details in student_data.items():
# Step 4: Build a unique_key from each student's name, class, and subjects.
    unique_key=(details["name"],details["grade"],details["subjects"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result_dictionary[id]=details
for i,j in result_dictionary.items():
    print(i,j)
# Step 5: Check whether that unique_key has already been seen before.

# Step 6: If it is new, remember it and keep that student in result; if not, skip it as a duplicate.

# Step 7: Loop through result and print every unique student, one at a time.