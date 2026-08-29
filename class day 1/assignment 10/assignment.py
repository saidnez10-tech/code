valid=False
while not valid:
    try:
        bill_amount=int(input("enter a number"))
        discount_percent=int(input("enter a number"))
        people=int(input("enter a number"))
        bill_amount=float(bill_amount)
        discount_percent=float(discount_percent)
        people=int(people)
        if bill_amount <= 0 or discount_percent < 0 or people < 0:
            raise ValueError
        discount_amount=bill_amount*discount_percent/100
        final_amount=bill_amount-discount_percent
        amount_person=final_amount/people
    except ValueError:
        print("Invalid input")
    except ZeroDivisionError:
        print("invalid you cant enter zero")
    else:
        round(amount_person, 2)
        valid=True
    finally:
        print("hi")

