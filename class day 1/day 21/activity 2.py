# Step 1: Create test_dict, a dictionary of five words, each holding a number value.
test_dict={"age":92, "money": 1000,"juice":20,"age1":92}
# Step 2: Print the original dictionary before counting anything.
print(test_dict)
# Step 3: Store the target value K that you want to search for.
K=92
# Step 4: Set a counter, res, to zero before the loop begins.
result=0
# Step 5: Loop through every key in test_dict and compare its value to K.
for i in test_dict:
    if test_dict[i]==K:
        result+=1
print(result)
# Step 6: Add one to res every time a value matches K.

# Step 7: Print the final frequency count once the loop finishes.