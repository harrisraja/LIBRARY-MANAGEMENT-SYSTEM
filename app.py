from flask import Flask, render_template,request, redirect,url_for,flash
from database import get_db, init_db
from datetime import date

app=Flask(__name__)
app.secret_key = "booknest_secret_key"
init_db()

#dashboard

@app.route("/")
def dashboard():
    conn = get_db()

    total_books =conn.execute("select count(*) from books").fetchone()[0]

    available_books = conn.execute("select coalesce(sum(available), 0) from books").fetchone()[0]

    total_students = conn.execute("select count(*) from students").fetchone()[0]

    issued_books = conn.execute("select count(*) from transactions where status = 'Issued'").fetchone()[0]

    recent_books = conn.execute("select * from books order by id desc limit 5").fetchall()

    conn.close()

    return render_template("index.html",
                           total_books=total_books,
                           available_books=available_books,
                           issued_books=issued_books,
                           total_students=total_students,
                           recent_books=recent_books)

#books

@app.route("/books")
def books():
    conn = get_db()
    books = conn.execute("select * from books order by id desc").fetchall()
    conn.close()

    return render_template("books.html",books=books)

#add books
@app.route("/add_book",methods = ["post"])
def add_book():
    title =  request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    category = request.form.get("category", "").strip()
    isbn =  request.form.get("isbn", "").strip()
    publisher = request.form.get("publisher", "").strip()

    try:

        quantity =  int(request.form.get("quantity", 0))

        if not title or not author or quantity <0:
            raise ValueError

        conn = get_db()

        conn.execute("""insert into books(title, author, category, isbn, quantity, available, publisher)
        values(?, ?, ?, ?,  ?, ?, ?)""" ,( title, author, category, isbn, quantity,quantity,publisher))
        
        conn.commit()
        conn.close()
        flash("Book added successfully!")
    except ValueError:
        flash("Pleasse enter valid book details.")
    return redirect(url_for("books"))

#students

@app.route("/students")
def students():
    conn = get_db()
    students = conn.execute("select* from students order by name").fetchall()
    conn.close()
    return render_template("students.html", students = students)

#add student
@app.route("/add_student",methods=["POST"])
def add_student():
    student_id = request.form.get("student_id", "").strip()
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    department = request.form.get("department", "").strip()

    if not student_id or not name:
        flash("Student ID and name are required.")
        return redirect(url_for("students"))

    conn = get_db()

    try:

        conn.execute(""" insert into students (student_id, name,email, phone,department)values(?, ?, ?, ?, ?)""",(
            student_id,name,email,phone,department))

        conn.commit()
        flash("Student registered successfully!")

    except Exception:
        flash("student ID already exists or details are invalid")

    finally:
        conn.close()

    return redirect(url_for("students"))

#issue
@app.route("/issue")
def issue():
    conn = get_db()
    students = conn.execute("select * from students order by name").fetchall()

    books = conn.execute("select * from books where available > 0 order by title").fetchall()
    conn.close()

    return render_template(
        "issue.html",
        students = students,
        books = books
    )

#issue book
@app.route("/issue_book", methods = ["POST"])
def issue_book():
    student_id = request.form.get("student_id")
    book_id = request.form.get("book_id")
    issue_date = request.form.get("issue_date")
    return_date = request.form.get("return_date")

    if not all ([student_id, book_id, issue_date,return_date]):
       flash("Please fill in all issue details.")
       return redirect(url_for("issue"))

    try:
        issue_day = date.fromisoformat(issue_date)
        return_day = date.fromisoformat(return_date)
