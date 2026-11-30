
from flask import Flask, render_template, request, redirect, url_for, session, make_response
import sqlite3
import csv
from io import StringIO

app = Flask(__name__)

app.secret_key = "kairo_quiz_secret_123"


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Registration Page
@app.route('/register')
def register():
    return render_template('register.html')


# Quiz Page
@app.route('/quiz', methods=['POST'])
def quiz():

    name = request.form.get('name')
    roll = request.form.get('roll')
    email = request.form.get('email')

    return render_template(
        'quiz.html',
        name=name,
        roll=roll,
        email=email
    )


# Result Page
@app.route('/result', methods=['POST'])
def result():

    name = request.form.get('name')
    roll = request.form.get('roll')
    email = request.form.get('email')

    total = int(request.form.get('total', 10))
    score = int(request.form.get('score', 0))

    wrong = total - score
    percentage = round((score / total) * 100, 2)

    if percentage >= 40:
        status = "Passed"
    else:
        status = "Needs Improvement"

    # Database connection
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    # Save student result
    cursor.execute("""
        INSERT INTO students (name, roll, email, score, total, percentage)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, roll, email, score, total, percentage))

    conn.commit()
    conn.close()

    return render_template(
        'result.html',
        name=name,
        roll=roll,
        email=email,
        total=total,
        score=score,
        wrong=wrong,
        percentage=percentage,
        status=status
    )


# Admin Login Page
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        password = request.form.get('password')

        if password == "admin123":
            session['admin'] = True
            return redirect(url_for('admin_results'))

        else:
            return render_template(
                'admin_login.html',
                error="Wrong Password!"
            )

    return render_template('admin_login.html')



# Admin Results Page
@app.route('/admin-results')
def admin_results():

    # Check Admin Login
    if not session.get('admin'):
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    # Dashboard Summary
    total_students = len(students)

    if total_students > 0:
        average_score = round(
            sum(student[6] for student in students) / total_students, 2
        )

        highest_score = max(student[6] for student in students)
    else:
        average_score = 0
        highest_score = 0

    return render_template(
        'admin.html',
        students=students,
        total_students=total_students,
        average_score=average_score,
        highest_score=highest_score
    )


# Export Results to CSV
@app.route('/export-results')
def export_results():

    if not session.get('admin'):
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID", "Name", "Roll Number", "Email",
        "Score", "Total", "Percentage"
    ])

    writer.writerows(students)

    response = make_response(output.getvalue())

    response.headers["Content-Disposition"] = "attachment; filename=quiz_results.csv"
    response.headers["Content-Type"] = "text/csv"

    return response
# Admin Logout
@app.route('/admin-logout')
def admin_logout():

    session.pop('admin', None)

    return redirect(url_for('admin_login'))


# Run Application
if __name__ == '__main__':
    app.run(debug=True)
