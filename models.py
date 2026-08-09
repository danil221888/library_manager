class Book:
    def __init__(self,title: str,author: str) -> None:
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self) -> str:
        return f"{self.title} — {self.author}, доступна" if self.is_available  else f"{self.title} — {self.author}, выдана"


class Reader:
    def __init__(self,name: str) -> None:
        self.name = name
        self.borrowed_books: list[Book] = []

    def show_books(self) -> list[str]:
        titles: list[str] = []
        for books in self.borrowed_books:
            titles.append(books.title)
        return titles