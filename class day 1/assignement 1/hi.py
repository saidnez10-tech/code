def calculate_change(paid, price):
    change=paid-price
    return change
ticket_price=30
print("This ticket costs", ticket_price)
total_inserted=0
coins_inserted=0
while True:
    coin=int(input("insert a coin :"))
    if coin!=1 or coin!=5 or coin!=10 or coin!=25:
        print("Invalid coin")
        continue
    elif coin==1 or coin==5 or coin==10 or coin==25:
        print("Valid")
        total_inserted+=coin
    coins_inserted+=1
    print(coins_inserted, "inserted")
    if total_inserted>=ticket_price:
        print("enough money")
        break
    change_due=calculate_change(total_inserted,ticket_price)
    if change_due==0:
        pass
    else:
        print("Here is your change:", change_due)
        
