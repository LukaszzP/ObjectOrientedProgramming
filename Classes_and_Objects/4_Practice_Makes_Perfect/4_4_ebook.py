class EBook:
    def __init__(self, title, author, total_pages):
        self.title = title
        self.author = author
        self.total_pages = total_pages
        self.current_page = 1
        self.is_open = False

    def open_book(self):
        self.is_open = True

    def close_book(self):
        self.is_open = False

    def next_page(self):
        if not self.is_open:
            print("The book is closed. Cannot turn to the next page.")
        elif self.current_page < self.total_pages:
            self.current_page += 1
        else:
            print("You are already on the last page.")

    def previous_page(self):
        if not self.is_open:
            print("The book is closed. Cannot turn to the previous page.")
        elif self.current_page > 1:
            self.current_page -= 1
        else:
            print("You are already on the first page.")

    def show_status(self):
        status = "Open" if self.is_open else "Closed"
        print(f"Title: {self.title} | Author: {self.author} | Pages: {self.total_pages} | Current page: {self.current_page} | Status: {status}")
