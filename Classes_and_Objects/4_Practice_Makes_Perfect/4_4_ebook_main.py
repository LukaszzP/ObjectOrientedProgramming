import importlib
EBook = importlib.import_module("4_4_ebook").EBook


def main():
    book = EBook("The Witcher: The Last Wish", "Andrzej Sapkowski", 288)
    book.open_book()
    book.show_status()

    book.next_page()
    book.next_page()
    book.next_page()
    book.show_status()

    book.close_book()
    book.next_page()


if __name__ == "__main__":
    main()
