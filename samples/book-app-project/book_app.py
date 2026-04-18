import sys
from books import BookCollection


# Global collection instance
collection = BookCollection()


def show_books(books):
    """Display books in a user-friendly format."""
    if not books:
        print("No books found.")
        return

    print("\nYour Book Collection:\n")

    for index, book in enumerate(books, start=1):
        status = "✓" if book.read else " "
        print(f"{index}. [{status}] {book.title} by {book.author} ({book.year})")

    print()


def handle_list():
    books = collection.list_books()
    show_books(books)


def handle_add():
    print("\nAdd a New Book\n")

    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year_str = input("Year: ").strip()

    try:
        year = int(year_str) if year_str else 0
        collection.add_book(title, author, year)
        print("\nBook added successfully.\n")
    except ValueError as e:
        print(f"\nError: {e}\n")


def handle_remove():
    print("\nRemove a Book\n")

    title = input("Enter the title of the book to remove: ").strip()
    collection.remove_book(title)

    print("\nBook removed if it existed.\n")


def handle_mark():
    """Interactive handler to mark a book as read by its list number."""
    print("\nMark a Book as Read\n")

    books = collection.list_books()
    if not books:
        print("No books to mark.\n")
        return

    show_books(books)

    try:
        index_str = input("Enter the number of the book to mark as read: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted. Returning to menu.\n")
        return

    try:
        index = int(index_str)
        if index < 1 or index > len(books):
            print("\nInvalid selection.\n")
            return
        success = collection.mark_as_read_by_index(index - 1)
        if success:
            print("\nBook marked as read.\n")
        else:
            print("\nFailed to mark book as read.\n")
    except ValueError:
        print("\nPlease enter a valid number.\n")


def handle_find():
    print("\nFind Books by Author\n")

    author = input("Author name: ").strip()
    books = collection.find_by_author(author)

    show_books(books)


def handle_search():
    """Interactive search: title substring and read-status filter."""
    print("\nSearch Books\n")

    try:
        query = input("Search query (title substring, leave empty for all): ").strip()
        status = input("Filter by status ('all', 'read', 'unread') [all]: ").strip() or "all"
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted. Returning to menu.\n")
        return

    # Start with title search
    books = collection.search_by_title(query)

    # Apply read/unread filter locally
    s = status.lower()
    if s == "read":
        books = [b for b in books if b.read]
    elif s == "unread":
        books = [b for b in books if not b.read]

    show_books(books)


def show_help():
    print("""
Book Collection Helper

Commands:
  list     - Show all books
  add      - Add a new book
  remove   - Remove a book by title
  find     - Find books by author
  mark     - Mark a book as read by number
  search   - Search books by title and filter by read status
  help     - Show this help message
""")


def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    if command == "list":
        handle_list()
    elif command == "add":
        handle_add()
    elif command == "remove":
        handle_remove()
    elif command == "find":
        handle_find()
    elif command == "search":
        handle_search()
    elif command == "mark":
        handle_mark()
    elif command == "help":
        show_help()
    else:
        print("Unknown command.\n")
        show_help()


if __name__ == "__main__":
    main()
