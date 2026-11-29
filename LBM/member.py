class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def display_member_info(self):
        titles = [b.title for b in self.borrowed_books]
        print(f"ID: {self.member_id} | Name: {self.name} | Borrowed: {titles}")
