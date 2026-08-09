from models import Book, Reader
from library import Library

book1 = Book("1965","David")
book2 = Book("Изумруд","Olex")
reader1 = Reader("Данил")
reader2 = Reader("Катя")
library = Library()

library.add_book(book1)
library.add_book(book2)

print(library.add_reader(reader1))
print(library.add_reader(reader2))
print(library.borrow_book("Данил","Изумруд"))
print(reader1.show_books())
print(reader1.borrowed_books)
print(library.borrow_book("Катя","Изумруд"))
print(library.return_book("Данил","Изумруд"))
print(library.borrow_book("Катя","Изумруд"))




