# Step 1: Create two fruit baskets as sets, each holding some repeated fruit names.
basket1={"orange","apple","apple","kiwi","orange","kiwi"}
basket2={"orange","strawberry"}
print(basket1,basket2)
# Step 2: Add a new fruit into the first basket using add().
basket1.add("sugar cane")
# Step 3: Find the fruits shared between both baskets using intersection().
print(basket1)
# Step 4: Create an array of fruit counts using the array module.
common_fruits=basket1.intersection(basket2)
print(common_fruits)
import array as arr
fruit=arr.array("i", [3,7,1])

# Step 5: Add new fruit counts into the array using insert() and append().
fruit.insert(2,5)
fruit.append(8)
print(fruit)
counts=fruit.count(7)
print(counts)
# Step 6: Count how many times a chosen number appears in the array.
fruit.reverse()
print(fruit)
# Step 7: Reverse the order of the fruit counts array and print the final organizer summary.
print(basket1)