class Vehicle:
    def __init__(self, brand, max_speed):
        self.brand = brand
        self.max_speed = max_speed
    def show_details(self):
        print (self.brand)
        print (self.max_speed)
class Car(Vehicle):
    def __init__(self, model, seats, brand, max_speed):
        self.model = model
        self.seats = seats
        super().__init__(brand, max_speed)
    def show_details(self):
        print("Model:", self.model)
        print("Seats:", self.seats)
        super().show_details()