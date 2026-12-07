import sqlite3

database = "booknest.db"

def get_db():
    conn = sqlite3.connect(database)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(""" create table if not exists books(
    id integer primary key autoincrement,
    title text not null,
    author text not null,
    category text,
    isbn text,
    quantity integer not null,
    available integer not null,
    publisher text)""")

    cursor.execute("""
    create table if not exists students (
    student_id text primary key,
    name text not null,
    email text,
    phone text,
    department text)""")

    cursor.execute("""
    create table if not exists transactions(
    id integer primary key autoincrement,
    student_id text not null,
    book_id integer not null,
    issue_date text not null,
    return_date text not null,
    actual_return_date text,
    status text default 'Issued',
    foreign key (student_id) references students(student_id),
    foreign key (book_id) references books(id))""")

    conn.commit()
    conn.close()