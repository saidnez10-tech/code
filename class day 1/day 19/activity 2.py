# Step 1: Define a function match_words(words) that takes a list of words.
def match_words(words):
# Step 2: Set a counter ctr to 0 and an empty list lst to store matching words.
    ctr=0
    empty_list=[]
# Step 3: Loop through every word in the words list.
    for i in words:
        if i[0]==i[-1]:
            ctr+=1
            empty_list.append(i)
    print(empty_list)
    return ctr
print(match_words(["zain","hi","abc","313","aba"]))


# Step 4: Check whether the word's length is greater than 1 and its first character equals its last character.

# Step 5: If true, add 1 to ctr and append the word to lst.

# Step 6: Print the list of matching words once the loop finishes.

# Step 7: Return ctr, call match_words() with a sample list, and print the final count.