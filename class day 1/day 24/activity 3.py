# Step 1: Define a class named Parrot.
class Parrot:
    species="bird"
# Step 2: Inside the class, create a class variable species set to "bird".
    def __init__(self,name,age):
        self.name=name
        self.age=age
# Step 3: Define __init__(self, name, age), storing both values onto self.name and self.age.
blu=Parrot("Sigeon",2)
woo=Parrot("Pex",4)
# Step 4: Create two objects, blu and woo, passing in each parrot's own name and age.
print(blu.species)
print(woo.species)
print(blu.name)
print(blu.age)
print(woo.name)
print(woo.age)
# Step 5: Print each object's shared species value, then print each object's own name and age.