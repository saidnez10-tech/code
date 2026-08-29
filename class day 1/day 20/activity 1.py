# Step 1: Create a tuple called tuplex holding four different data types together.
tuplex=("1", "hi", "9","0","a")
# Step 2: Create a new tuple called tuplex holding six integers.
tuplex=("2","7","3","9","4")
# Step 3: Use the + operator to add a single new item, 9, onto tuplex, since tuples cannot be changed directly.
tuplex=tuplex+(6,)
print(tuplex)
# Step 4: Create tuple1 and use .count(50) to count how many times 50 appears inside it.
tuple1=(4,2,6,9,2)
print(tuple1.count(2))
# Step 5: Create a longer tuple called tuplex to practice slicing.
tuplex=(8,1,4,2,7,9,0,5,10)
# Step 6: Slice tuplex[3:5] to get a range starting from index 3.
print(tuplex[3:5])
print(tuplex[:6])
# Step 7: Slice tuplex[:6] to get every item from the very beginning through index 5.