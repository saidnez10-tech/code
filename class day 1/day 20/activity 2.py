# Step 1: Define a function palind(r) that checks whether a tuple is a palindrome.
def palind(r):
    
# Step 2: Set e to the tuple's last index, and s to its first index, 0.
    end=len(r)-1
    start=0
# Step 3: Use a while loop that keeps comparing r[s] and r[e] as long as s is less than e.
    while start < end:
# Step 4: Return False immediately the moment two compared items do not match.
        if r[start]!=r[end]:
            return False
        start+=1
        end-=1
    return True
# Step 5: Move s forward by one and e backward by one after every successful match.
tuple1=("4","2","3","8","6")
if palind(tuple1):
    print("it is a flip flop")
else:
    print("it is not a flip flop")
# Step 6: Return True once the loop finishes without finding any mismatch.

# Step 7: Call palind(r) on r = (1, 2, 3, 3, 2, 1) and print whether it is Flip-Flop or not.