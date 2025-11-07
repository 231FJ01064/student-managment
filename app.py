from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model Definition
class Students(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll = db.Column(db.String(100), nullable=False)
    student_class = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)


# Home Route - Display all students
@app.route('/')
def home():
    std = Students.query.all()
    return render_template('index.html', stdnt=std)


# About Page
@app.route('/about/')
def about():
    return render_template('about.html')


# Add Student
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        student_class = request.form['class']
        email = request.form['email']

        new_student = Students(name=name, roll=roll, student_class=student_class, email=email)
        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for('home'))
    return render_template('add.html')


# Update Student
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_student(id):
    student = Students.query.get_or_404(id)

    if request.method == 'POST':
        student.name = request.form['name']
        student.roll = request.form['roll']
        student.student_class = request.form['class']
        student.email = request.form['email']

        # new_student =
        db.session.commit()
        return redirect(url_for('home'))

    return render_template('update.html', student=student)


# Delete Student
@app.route('/delete/<int:id>', methods=['POST', 'GET'])
def delete_student(id):
    student = Students.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('home'))


# Contact Page
@app.route('/contact/')
def contact():
    return render_template('contact.html')


# Run App
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, use_reloader=False)
