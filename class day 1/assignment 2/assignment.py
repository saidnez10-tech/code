def total_bill(bill_amount, tip_perc):
    tip=(bill_amount+tip_perc)/100
    total_cost=bill_amount+tip
    print("Please pay $",total_cost)
total_bill(150,20)
def seating_arrangements(guests):
    if guests==0 or guests==1:
        return 1
    else:
        return guests*seating_arrangements(guests-1)
print(seating_arrangements.__doc__)
print("Seat arrangement for 1 guest")
seating_arrangements(1)
print("Seating arrangement for 2 people")
seating_arrangements(2)
print("Seating arrangement for 3 people")
seating_arrangements(3)
print("Seating arrangement for 4 people")
seating_arrangements(4)
print("Seating arrangement for 5 people")
seating_arrangements(5)