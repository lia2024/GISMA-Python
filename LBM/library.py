class Library:
    def __init__(self, books=None, members=None):
        self.books = books if books is not None else []
        self.members = members if members is not None else []

    def add_book(self, book_obj):
        self.books.append(book_obj)

    def add_member(self, member_obj):
        self.members.append(member_obj)

    def find_book(self, title):
        for b in self.books:
            if title.lower() in b.title.lower():
                return b
        return None

    def find_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def display_all_books(self):
        print("\n--- Library Books ---")
        for b in self.books:
            b.display_book_info()

    def display_all_members(self):
        print("\n--- Library Members ---")
        for m in self.members:
            m.display_member_info()
