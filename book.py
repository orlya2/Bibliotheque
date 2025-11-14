class Book:
    def __init__(self, title, author, year, available):
        if not isinstance(year, int):
            raise TypeError("L'année doit être un entier")
        if not isinstance(available, bool):
            raise TypeError("Disponible doit être un booléen")
        self.title = title.strip()
        self.author = author.strip()
        self.year = year
        self.available = available

    def borrow(self):
        if not self.available:
            raise Exception(f"Le livre '{self.title}' est déjà emprunté")
        self.available = False

    def return_book(self):
        if self.available:
            raise Exception(f"Le livre '{self.title}' est déjà disponible")
        self.available = True
