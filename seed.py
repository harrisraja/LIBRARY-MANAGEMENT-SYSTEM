
import random
import sys
from datetime import date, timedelta

from database import get_db, init_db


BOOKS = [
    ("Clean Code", "Robert C. Martin", "Programming", "Prentice Hall", 4),
    ("The Pragmatic Programmer", "Andrew Hunt", "Programming", "Addison-Wesley", 3),
    ("Introduction to Algorithms", "Thomas H. Cormen", "Computer Science", "MIT Press", 5),
    ("Python Crash Course", "Eric Matthes", "Programming", "No Starch Press", 4),
    ("Fluent Python", "Luciano Ramalho", "Programming", "O'Reilly", 2),
    ("Designing Data-Intensive Applications", "Martin Kleppmann", "Computer Science", "O'Reilly", 3),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "Artificial Intelligence", "Pearson", 3),
    ("Hands-On Machine Learning", "Aurelien Geron", "Artificial Intelligence", "O'Reilly", 4),
    ("Deep Learning", "Ian Goodfellow", "Artificial Intelligence", "MIT Press", 2),
    ("Operating System Concepts", "Abraham Silberschatz", "Computer Science", "Wiley", 4),
    ("Computer Networks", "Andrew S. Tanenbaum", "Computer Science", "Pearson", 3),
    ("Database System Concepts", "Abraham Silberschatz", "Computer Science", "McGraw-Hill", 3),
    ("Atomic Habits", "James Clear", "Self Help", "Avery", 5),
    ("Ikigai", "Hector Garcia", "Self Help", "Penguin", 3),
    ("Deep Work", "Cal Newport", "Self Help", "Grand Central", 3),
    ("The Power of Habit", "Charles Duhigg", "Self Help", "Random House", 2),
    ("Sapiens", "Yuval Noah Harari", "History", "Harper", 4),
    ("Guns, Germs, and Steel", "Jared Diamond", "History", "W. W. Norton", 2),
    ("The Discovery of India", "Jawaharlal Nehru", "History", "Penguin", 3),
    ("Wings of Fire", "A. P. J. Abdul Kalam", "Biography", "Universities Press", 5),
    ("Steve Jobs", "Walter Isaacson", "Biography", "Simon & Schuster", 2),
    ("The Alchemist", "Paulo Coelho", "Fiction", "HarperOne", 4),
    ("1984", "George Orwell", "Fiction", "Secker & Warburg", 3),
    ("To Kill a Mockingbird", "Harper Lee", "Fiction", "J. B. Lippincott", 3),
    ("The Great Gatsby", "F. Scott Fitzgerald", "Fiction", "Scribner", 2),
    ("Pride and Prejudice", "Jane Austen", "Classic", "T. Egerton", 2),
    ("A Brief History of Time", "Stephen Hawking", "Science", "Bantam", 3),
    ("Cosmos", "Carl Sagan", "Science", "Random House", 2),
    ("Rich Dad Poor Dad", "Robert Kiyosaki", "Finance", "Warner Books", 4),
    ("The Psychology of Money", "Morgan Housel", "Finance", "Harriman House", 3),
]

STUDENTS = [
    ("S1001", "Aarav Sharma", "aarav@example.com", "9876500001", "Computer Science"),
    ("S1002", "Priya Nair", "priya@example.com", "9876500002", "Information Technology"),
    ("S1003", "Karthik Raja", "karthik@example.com", "9876500003", "Electronics"),
    ("S1004", "Divya Menon", "divya@example.com", "9876500004", "Computer Science"),
    ("S1005", "Rahul Verma", "rahul@example.com", "9876500005", "Mechanical"),
    ("S1006", "Sneha Iyer", "sneha@example.com", "9876500006", "Civil"),
    ("S1007", "Mohammed Faris", "faris@example.com", "9876500007", "Information Technology"),
    ("S1008", "Ananya Das", "ananya@example.com", "9876500008", "Computer Science"),
    ("S1009", "Vikram Singh", "vikram@example.com", "9876500009", "Electrical"),
    ("S1010", "Lakshmi Priya", "lakshmi@example.com", "9876500010", "Electronics"),
    ("S1011", "Arjun Reddy", "arjun@example.com", "9876500011", "Mechanical"),
    ("S1012", "Meera Pillai", "meera@example.com", "9876500012", "Information Technology"),
]


def _insert_all(conn):
    rng = random.Random(42)  # same data every run
    today = date.today()

    for i, (title, author, category, publisher, qty) in enumerate(BOOKS, start=1):
        # ISBNs are placeholders, not real ones
        conn.execute(
            "insert into books(title, author, category, isbn, quantity, available, publisher) "
            "values (?, ?, ?, ?, ?, ?, ?)",
            (title, author, category, f"978-0-00-{i:06d}-0", qty, qty, publisher),
        )

    conn.executemany(
        "insert into students(student_id, name, email, phone, department) values (?, ?, ?, ?, ?)",
        STUDENTS,
    )

    book_ids = [r[0] for r in conn.execute("select id from books").fetchall()]
    student_ids = [s[0] for s in STUDENTS]
    rng.shuffle(book_ids)

    def add(book_id, issued_days_ago, loan_days, returned_after=None):
        issue = today - timedelta(days=issued_days_ago)
        due = issue + timedelta(days=loan_days)
        status, actual = "Issued", None
        if returned_after is not None:
            status, actual = "Returned", (issue + timedelta(days=returned_after)).isoformat()
        conn.execute(
            "insert into transactions(student_id, book_id, issue_date, return_date, actual_return_date, status) "
            "values (?, ?, ?, ?, ?, ?)",
            (rng.choice(student_ids), book_id, issue.isoformat(), due.isoformat(), actual, status),
        )


    for _ in range(14):
        add(rng.choice(book_ids), rng.randint(20, 90), 14, returned_after=rng.randint(5, 14))
    # 8 issued, still on time (distinct books)
    for b in book_ids[:8]:
        add(b, rng.randint(1, 8), 14)
    # 5 overdue (distinct books)
    for b in book_ids[8:13]:
        add(b, rng.randint(25, 40), 14)

  
    conn.execute(
        "update books set available = quantity - "
        "(select count(*) from transactions t where t.book_id = books.id and t.status = 'Issued')"
    )


def seed_if_empty():
    init_db()
    conn = get_db()
    try:
        if conn.execute("select count(*) from books").fetchone()[0] == 0:
            _insert_all(conn)
            conn.commit()
            return True
        return False
    finally:
        conn.close()


def reset():
    init_db()
    conn = get_db()
    try:
        conn.execute("delete from transactions")
        conn.execute("delete from students")
        conn.execute("delete from books")
        conn.execute("delete from sqlite_sequence where name in ('books','transactions')")
        _insert_all(conn)
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    if "--reset" in sys.argv:
        reset()
        print("Database wiped and reseeded.")
    else:
        print("Seeded sample data." if seed_if_empty() else "Database already has data. Use --reset to replace it.")
