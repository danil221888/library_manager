from models import Book, Reader

class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []
        self.readers: list[Reader] = []

    def add_book(self,book:Book)-> None:
        self.books.append(book)

    def add_reader(self,reader:Reader) -> None:
        self.readers.append(reader)

    def borrow_book(self, reader_name: str, book_title: str) -> dict:

        now_reader = [now_reader for now_reader in self.readers if now_reader.name == reader_name]
        now_book = [title for title in self.books if title.title == book_title]

        if not now_reader:
            return {
                     "success": False,
                     "message": "Читателя не существует"
                    }

        if not now_book:
            return {
                "success": False,
                "message": "Книги не существует"
            }
        if now_book[0].is_available != True:
            return {
                "success": False,
                "message": "Книга уже выдана"
            }
        now_reader[0].borrowed_books.append(now_book[0])
        now_book[0].is_available=False
        return {
    "success": True,
    "message": "Книга успешно выдана"
}

    def return_book(self, reader_name: str, book_title: str):
        now_reader = [now_reader for now_reader in self.readers if now_reader.name == reader_name]
        if not now_reader:
            return {
                     "success": False,
                     "message": "Читателя не существует"
                    }
        now_book = [title for title in now_reader[0].borrowed_books if title.title == book_title]



        if not now_book:
            return {
                "success": False,
                "message": "Книги не существует"
            }

        now_reader[0].borrowed_books.remove(now_book[0])
        now_book[0].is_available = True
        return {
                "success": True,
                "message": "Книга успешно сдана"
                }