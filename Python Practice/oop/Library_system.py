#Making a class that stores a info about book. 
#Basically we make a library system

class Books:     #class of book
    def __init__(self, name, author, ID):
        self.name = name
        self.author = author
        self.ID = ID

    def display_info(self):
        print(f"Title: {self.name}, Author: {self.author}, Book Id: {self.ID}")


class Library:    #class of library
    def __init__(self):
        self.books = []

    def addBook(self, book):  #method for add a book to the library
        self.books.append(book)
        print("\nBook added successfully.")

    def removeBook(self, book_id): #method to remove the book
        for book in self.books:
            if book.ID == book_id:
                self.books.remove(book)
                print("\nBook removed successfully.")
                return
        print("Book not found.")

    def display_Books(self):  #method to display the book
        if not self.books:
            print("\nLibrary is empty.")
        else:
            print("\nList of books in library:")
            for book in self.books:
                book.display_info()

#method calling and object making 
library=Library()

b1=Books("The Miracle of your mind", "joseph merphy", 101)
b2=Books("The Metamorphosis", "Fraz kafka", 102)
b3=Books("The Essential Rumi", "Rumi", 103)

library.addBook(b1)
library.addBook(b2)
library.addBook(b3)

library.display_Books()

library.removeBook(103)

library.display_Books()