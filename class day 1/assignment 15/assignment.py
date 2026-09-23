snack_1={"banana","orange","orange", "apple","banana"}
snack_2={"orange","apple","kiwi","durian"}
print(snack_1)
print(snack_2)
snack_1.add("Peach")
print("")
print(snack_1)
snacks=snack_1.intersection(snack_2)
print(snacks)
import array as arr
counts=arr.array("i",[3,2,6,7])
print(counts)
counts.insert(4, 2)
counts.append(7)
print(counts)
fruit_count=snacks.count(5)
print(fruit_count)
fruit_count.reverse()
print(fruit_count)