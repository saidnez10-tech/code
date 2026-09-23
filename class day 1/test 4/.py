class Book:
    def __init__(self,book_name,author,is_borrowed=False):
        self.book_name=book_name
        self.author=author
        self.is_borrowed=is_borrowed
    def borrow(self):
        self.is_borrowed=True
        print(self.author)
        print(self.book_name)

obj=Book(book_name="harry potter",author="random author")
obj.borrow()
    