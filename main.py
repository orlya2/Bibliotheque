from book import Book
from category import Category
from library import Library

def load_books(filename):
    categories_dict = {}

    with open(filename, "r", encoding="utf-8") as f:
        next(f)  
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) != 5:
                continue
            cat, title, author, year, avail_str = [p.strip() for p in parts]
            try:
                year = int(year)
                available = True if avail_str.lower() == "yes" else False
                book = Book(title, author, year, available)
            except Exception:
                continue
            if cat not in categories_dict:
                categories_dict[cat] = Category(cat)
            categories_dict[cat].add_book(book)
    return list(categories_dict.values())

if __name__ == "__main__":
    categories = load_books("book.csv")
    library = Library(categories)

    print("Total disponible :", library.total_available())

    # Emprunter un livre
    try:
        library.borrow_book("Roman", "Madame Bovary")
    except Exception as e:
        print("Erreur :", e)

    # Tenter d’emprunter à nouveau
    try:
        library.borrow_book("Roman", "Madame Bovary")
    except Exception as e:
        print("Erreur :", e)

    # Retourner le livre
    try:
        library.return_book("Roman", "Madame Bovary")
    except Exception as e:
        print("Erreur :", e)

    print("Total disponible :", library.total_available())
