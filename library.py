import json
import os

class Library:
    def __init__(self, filename="storage.json"):
        self.filename = filename
        self.books = self.load_data()

    def load_data(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as f:
            return json.load(f)

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.books, f, indent=4)

    def add_book(self, title, author):
        book = {
            "id": len(self.books) + 1,
            "title": title,
            "author": author,
            "issued": False
        }
        self.books.append(book)
        self.save_data()
        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return
        for b in self.books:
            status = "Issued" if b["issued"] else "Available"
            print(f"{b['id']}. {b['title']} by {b['author']} - {status}")

    def issue_book(self, book_id):
        for b in self.books:
            if b["id"] == book_id:
                if b["issued"]:
                    print("Book already issued!")
                else:
                    b["issued"] = True
                    self.save_data()
                    print("Book issued successfully!")
                return
        print("Book not found!")

    def return_book(self, book_id):
        for b in self.books:
            if b["id"] == book_id:
                if not b["issued"]:
                    print("Book was not issued!")
                else:
                    b["issued"] = False
                    self.save_data()
                    print("Book returned successfully!")
                return
        print("Book not found!")

    def search_book(self, keyword):
        found = False
        for b in self.books:
            if keyword.lower() in b["title"].lower():
                print(f"{b['id']}. {b['title']} by {b['author']}")
                found = True
        if not found:
            print("No matching book found.")