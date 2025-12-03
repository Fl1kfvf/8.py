from models import db, User, Jobs, Department
from flask import Flask
from datetime import datetime, timedelta
import sys

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mars_explorer.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    return app

def create_tables(app):
    with app.app_context():
        db.create_all()

def add_initial_data(app):
    with app.app_context():
        db.session.query(User).delete()
        db.session.query(Jobs).delete()
        db.session.query(Department).delete()
        db.session.commit()

        captain = User(
            surname='Лопата',
            name='Эдуард',
            age=21,
            position='captain',
            speciality='research engineer',
            address='module_1',
            email='scott_chief@mars.org',
            hashed_password=''
        )
        captain.set_password('captain123')

        colonists = [
            User(
                surname='Иванов',
                name='Иван',
                age=25,
                position='engineer',
                speciality='mechanical engineer',
                address='module_2',
                email='john.smith@mars.org',
                hashed_password=''
            ),
            User(
                surname='Петрова',
                name='Мария',
                age=22,
                position='scientist',
                speciality='biologist',
                address='module_1',
                email='emma.johnson@mars.org',
                hashed_password=''
            ),
            User(
                surname='Сидоров',
                name='Леха',
                age=19,
                position='technician',
                speciality='electrical engineer',
                address='module_3',
                email='michael.brown@mars.org',
                hashed_password=''
            ),
            User(
                surname='Воробей',
                name='Анна',
                age=17,
                position='assistant',
                speciality='geologist',
                address='module_1',
                email='sarah.davis@mars.org',
                hashed_password=''
            ),
            User(
                surname='Голубь',
                name='Дима',
                age=30,
                position='chief engineer',
                speciality='civil engineer',
                address='module_2',
                email='david.wilson@mars.org',
                hashed_password=''
            ),
            User(
                surname='Речка',
                name='Ольга',
                age=16,
                position='junior engineer',
                speciality='software engineer',
                address='module_1',
                email='lisa.taylor@mars.org',
                hashed_password=''
            ),
            User(
                surname='Крокодил',
                name='Генадий',
                age=28,
                position='middle developer',
                speciality='software developer',
                address='module_3',
                email='robert.anderson@mars.org',
                hashed_password=''
            ),
            User(
                surname='Кот',
                name='Борис',
                age=24,
                position='doctor',
                speciality='medical doctor',
                address='module_1',
                email='jennifer.thomas@mars.org',
                hashed_password=''
            ),
            User(
                surname='Попугай',
                name='Кеша',
                age=20,
                position='chief medical officer',
                speciality='surgeon',
                address='module_2',
                email='william.jackson@mars.org',
                hashed_password=''
            )
        ]

        for colonist in colonists:
            colonist.set_password('password123')
        db.session.add(captain)
        for colonist in colonists:
            db.session.add(colonist)
        db.session.commit()

        job = Jobs(
            team_leader=1,  # капитан
            job='Развертывание жилых модулей 1 и 2',
            work_size=15,
            collaborators='2, 3',
            start_date=datetime.utcnow(),
            is_finished=False
        )

        jobs = [
            Jobs(
                team_leader=2,
                job='Обслуживание систем жизнеобеспечения',
                work_size=8,
                collaborators='1, 4',
                start_date=datetime.utcnow(),
                end_date=datetime.utcnow() + timedelta(days=2),
                is_finished=True
            ),
            Jobs(
                team_leader=5,
                job='Геологическая разведка сектора А',
                work_size=25,
                collaborators='3, 6, 7',
                start_date=datetime.utcnow() - timedelta(days=1),
                is_finished=False
            ),
            Jobs(
                team_leader=9,
                job='Калибровка медицинского оборудования',
                work_size=12,
                collaborators='8, 10',
                start_date=datetime.utcnow(),
                is_finished=False
            ),
            Jobs(
                team_leader=4,
                job='Ботанические эксперименты',
                work_size=30,
                collaborators='2, 5, 9',
                start_date=datetime.utcnow() - timedelta(days=3),
                is_finished=False
            )
        ]

        db.session.add(job)
        for j in jobs:
            db.session.add(j)
        db.session.commit()

        departments = [
            Department(
                title='Геологическая разведка',
                chief=1,
                members='1, 4, 6',
                email='geology@mars.org'
            ),
            Department(
                title='Медицинский департамент',
                chief=9,
                members='8, 9, 10',
                email='medical@mars.org'
            ),
            Department(
                title='Инженерный отдел',
                chief=5,
                members='2, 5, 7',
                email='engineering@mars.org'
            )
        ]

        for dept in departments:
            db.session.add(dept)
        db.session.commit()

        print("База данных создана и заполнена")

if __name__ == '__main__':
    app = create_app()
    create_tables(app)
    add_initial_data(app)