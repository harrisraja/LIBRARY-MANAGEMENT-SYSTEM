# BookNest - Library Management System
 
This is a library management system I made using Flask and SQLite. You can add books, register students, issue books to them and mark them as returned. There is also a history page to see who took which book.
 
I made this as a project to learn how Flask works with a database.
 
<img width="100%" alt="dashboard" src="https://github.com/user-attachments/assets/fee8da4d-4480-4ea5-abca-52dc8714075b" />
 
## Try it
 
Live demo: https://library-management-system-o96e.onrender.com/
 
The first load can take about a minute because the free server goes to sleep when nobody is using it. Data you add may be reset when the server restarts.
 
## What it can do
 
- Add new books (title, author, category, quantity)
- Register students
- Issue a book to a student with issue date and return date
- Return a book from the history page
- See all issued and returned books in history
- Search books, students and history
- Dashboard shows total books, available books, issued books and total students
 
A book can't be issued if no copies are left, and the return date can't be before the issue date.
 
## Tech used
 
- Python (Flask)
- SQLite
- HTML, CSS, JavaScript
- Gunicorn
- Deployed on Render
 
## How to run it
 
You need Python installed.
 
```
git clone https://github.com/harrisraja/LIBRARY-MANAGEMENT-SYSTEM.git
cd LIBRARY-MANAGEMENT-SYSTEM
pip install -r requirements.txt
python app.py
```
 
Then open http://127.0.0.1:5000 in your browser.
 
Some sample books and students are added automatically the first time you run it. If you want to reset them, run `python seed.py --reset`.
 
## Folder structure
 
```
app.py          - all the routes
database.py     - creates the database and tables
seed.py         - sample data
templates/      - html pages (base.html is the common layout)
static/         - css and js files
```
 
## Problems I faced
 
- The page content was getting hidden behind the sidebar. It was a missing bracket in my CSS media query.
- Every page had its own copy of the sidebar so they all looked different. I fixed it by making a base.html and using it in all pages.
- Got a lot of Jinja errors because of small typos in the `{% %}` tags.
 
## Things I want to add later
 
- Login for admin
- Edit and delete option for books and students
- Fine for late returns
 
## Made by
 
Harris Raja - [GitHub](https://github.com/harrisraja)
 
