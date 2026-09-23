class Dailymessage:
    def __init__(self,message):
        self.message=message
    def get_message(self):
        self.message=input("enter a message")
    def print_message(self):
        print(self.message)
obj=Dailymessage("")
obj.get_message()
obj.print_message()