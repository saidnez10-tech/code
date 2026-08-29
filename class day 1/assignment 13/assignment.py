name = input("Enter member's full name: ")
club = input("Enter club name: ")
member_amount=15
points_earned=9.5
active=True
print("Name:", name)
print("Club:", club)
print("Amount of members", member_amount, type(member_amount))
print("Amount of points", points_earned, type(points_earned))
print("Available?:", active, type(active))
member_text=str(member_amount)
points_text=str(points_earned)
active_text=str(active)
print(member_text)
print(points_text)
print(active_text)
first_three=name[0:3]
last_letter=name[-1:]
badge_code=first_three+last_letter
print(first_three)
print(last_letter)
print("The badge code is ", badge_code)
reverse_club=club[::-1]
print(reverse_club)