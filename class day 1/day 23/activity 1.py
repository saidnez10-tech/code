# Step 1: Create a list of store item names and a list of matching stock counts.
store_items=["pencil","ice cream","chips","book"]
stock_count=[20, 30, 15, 28]
# Step 2: Pair items with stock counts into a dictionary using zip() and dictionary comprehension.
inventory={key:value for key,value in zip(store_items,stock_count)}
print("Item in stock:",inventory)
# Step 3: Filter out only the items that are still in stock using list comprehension.
list_comprehension=[key for key in store_items if inventory[key]>0]
# Step 4: Ask which item the shopper wants to buy.
print(list_comprehension)
# Step 5: Stop the checker immediately using exit() if that item has run out.
item=input("enter an item")
# Step 6: Apply a markup to every price using map().
if item not in inventory or inventory[item]==0:
    print("The item is not available")
    exit()
# Step 7: Print the final price paid and the updated inventory.
prices=[0.5,2,3,9]
mark_up=float(input("enter the amount add to every price"))
added_prices=list(map(lambda p:p+mark_up,prices))
print(added_prices)
inventory[item]=inventory[item]-1
print(item,"purchase, remaining stock",inventory[item])