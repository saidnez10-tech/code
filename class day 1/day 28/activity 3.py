# Step 1: Define a class India with three methods: capital(), language(), and type(), each printing a fact about India.
class india():
    def capital(self):
        print("I am from new delhi")
    def language(self):
        print("I speak hindi")
    def type(self):
        print("I am a developing country")
class palestine():
    def capital(self):
        print("I am from jerusalem")
    def language(self):
        print("I speak arabic")
    def type(self):
        print("I am an arab country")
obj=india()
obj1=palestine()
for i in (obj,obj1):
    (i.capital())
    (i.language())
    (i.type())
# Step 2: Define a class USA with the exact same three method names, each printing a fact about the USA.

# Step 3: Create one object of each class: obj_ind and obj_usa.

# Step 4: Use a for loop to iterate through (obj_ind, obj_usa).

# Step 5: Inside the loop, call country.capital(), country.language(), and country.type() on each object - Python automatically runs each class's own version, with no inheritance needed.