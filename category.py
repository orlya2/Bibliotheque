class Category:
    def __init__(self, name, books=None):
        self.name = name
        self.books = books if books is not None else []

    def add_book(self, book):
        self.books.append(book)

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        raise Exception(f"Le livre '{title}' n'existe pas dans la catégorie {self.name}")

    def count_available(self):
        return sum(1 for b in self.books if b.available)
