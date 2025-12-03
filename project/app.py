from flask import Flask, render_template, redirect, url_for, request
from models import db, User, Jobs, Department
from forms import RegistrationForm, JobForm, DepartmentForm
from werkzeug.security import generate_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mars_explorer.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/jobs')
def jobs():
    jobs_list = Jobs.query.all()
    return render_template('jobs.html', jobs=jobs_list)

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():
        user = User(
            surname=form.surname.data,
            name=form.name.data,
            age=form.age.data,
            position=form.position.data,
            speciality=form.speciality.data,
            address=form.address.data,
            email=form.email.data,
            hashed_password=generate_password_hash(form.password.data),
            modified_date=datetime.utcnow()
        )
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('register.html', form=form)

@app.route('/add_job', methods=['GET', 'POST'])
def add_job():
    form = JobForm()
    users = User.query.all()
    form.team_leader.choices = [(user.id, f"{user.surname} {user.name}") for user in users]

    if form.validate_on_submit():
        job = Jobs(
            team_leader=form.team_leader.data,
            job=form.job.data,
            work_size=form.work_size.data,
            collaborators=form.collaborators.data,
            is_finished=form.is_finished.data,
            start_date=datetime.utcnow()
        )
        db.session.add(job)
        db.session.commit()
        return redirect(url_for('jobs'))

    return render_template('add_job.html', form=form)

@app.route('/add_department', methods=['GET', 'POST'])
def add_department():
    form = DepartmentForm()
    users = User.query.all()
    form.chief.choices = [(user.id, f"{user.surname} {user.name}") for user in users]

    if form.validate_on_submit():
        department = Department(
            title=form.title.data,
            chief=form.chief.data,
            members=form.members.data,
            email=form.email.data
        )
        db.session.add(department)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('add_department.html', form=form)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='127.0.0.1', port=8080, debug=True)