from book import book
from member import Member
from library import Library
from loan import Loan

# Georgian books catalog (from your existing main.py)
book1 = book("ჯაყოს ხიზნები/Jayos Dependents by", "მიხეილ ჯავახიშვილი/Mikhail Javakhishvili", 1924)
book2 = book("მთვარის მოტაცება/On The Moon light by", "გურამ დოჩანაშვილი/Guram Dochasvhili", 1978)
book3 = book("მგზავრის წერილები/Letters of a Traveler by", "ილია ჭავჭავაძე/Ilia Chavchavadze", 1885)
book4 = book("ვეფხისტყაოსანი/The Knight in the Panther's Skin by", "შოთა რუსთაველი/Shota Rustaveli", 1189)
book5 = book("სტუმარ-მასპინძელი/Host by", "ვაჟა ფშაველა/Vazha Pshavela", 1985)

books = [book1, book2, book3, book4, book5]

# Library members (IDs 1-4)
member1 = Member("Akaki", 1)
member2 = Member("Eka", 2)
member3 = Member("Lia", 3)
member4 = Member("Luka", 4)

members = [member1, member2, member3, member4]

# Initialize Library
library = Library(books=books, members=members)

if __name__ == "__main__":
    library.display_all_books()
    library.display_all_members()

    print("\n--- Testing Loans ---")
    loan1 = Loan(member1, book1)  # Akaki borrows Jayos Dependents
    loan1.issue_loan()

    loan2 = Loan(member4, book4)  # Luka borrows The Knight in the Panther's Skin
    loan2.issue_loan()

    # Try borrowing an already borrowed book
    loan3 = Loan(member2, book1)  # Eka tries to borrow Jayos Dependents
    loan3.issue_loan()

    library.display_all_members()

    # Return a book
    print("\n--- Testing Return ---")
    loan1.complete_return()
    library.display_all_books()
