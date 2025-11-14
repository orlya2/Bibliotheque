class Library:
    def __init__(self, categories):
        self.categories = categories

    def get_category(self, name):
        for c in self.categories:
            if c.name.lower() == name.lower():
                return c
        raise Exception(f"La catégorie '{name}' n'existe pas")

    def borrow_book(self, category_name, title):
        category = self.get_category(category_name)
        book = category.find_book(title)
        book.borrow()
        print(f"{title} emprunté !")

    def return_book(self, category_name, title):
        category = self.get_category(category_name)
        book = category.find_book(title)
        book.return_book()
        print(f"{title} retourné !")

    def total_available(self):
        return sum(c.count_available() for c in self.categories)
