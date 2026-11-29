from datetime import date

class Loan:
    def __init__(self, member, book_obj):
        self.member = member
        self.book = book_obj
        self.loan_date = date.today()
        self.returned = False

    def issue_loan(self):
        if self.book.available:
            self.book.borrow_book()
            self.member.borrowed_books.append(self.book)
            print(f"Loan issued: '{self.book.title}' -> {self.member.name} (Date: {self.loan_date})")
            return True
        else:
            print(f"Cannot issue loan: '{self.book.title}' is currently unavailable.")
            return False

    def complete_return(self):
        if not self.returned and self.book in self.member.borrowed_books:
            self.book.return_book()
            self.member.borrowed_books.remove(self.book)
            self.returned = True
            print(f"Return completed by {self.member.name} for '{self.book.title}'.")
        else:
            print("No active loan found for this book and member.")
