class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} by {self.author} - {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, available=True):
        self.books.append(Book(title, author, available))

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if not book.available:
            return f"Error: '{book.title}' is already borrowed."
        book.available = False
        return f"You have successfully borrowed '{book.title}'."

    def return_book(self, title):
        book = self.find_book(title)
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if book.available:
            return f"Error: '{book.title}' was not borrowed."
        book.available = True
        return f"You have successfully returned '{book.title}'."

    def display_books(self):
        if not self.books:
            print("The library has no books.")
            return
        print("\n--- Library Books ---")
        for i, book in enumerate(self.books, start=1):
            print(f"{i}. {book}")


def read_text(prompt):
    """Ensure input is a non-empty string that is not purely a number."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Input cannot be empty.")
        elif value.replace(".", "", 1).isdigit():
            print("Please enter text (a string), not a number.")
        else:
            return value


def read_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Please enter a number >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_status(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("available", "a"):
            return True
        if value in ("borrowed", "b"):
            return False
        print("Enter 'available' (a) or 'borrowed' (b).")


def main():
    library = Library()

    count = read_int("How many books do you want to add? ")
    for i in range(count):
        print(f"\nBook {i + 1}:")
        title = read_text("  Title: ")
        author = read_text("  Author: ")
        available = read_status("  Availability (available/borrowed): ")
        library.add_book(title, author, available)

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Display books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            library.display_books()
        elif choice == "2":
            print(library.borrow_book(read_text("Enter the title to borrow: ")))
        elif choice == "3":
            print(library.return_book(read_text("Enter the title to return: ")))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")

main()
