from flask import Flask, render_template, request
import sqlite3
app = Flask(__name__)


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
# Admin Results Page
@app.route('/admin-results')
def admin_results():

    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template('admin.html', students=students)
if __name__ == '__main__':
    app.run(debug=True)