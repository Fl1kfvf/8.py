from models import db, User, Jobs, Department
from flask import Flask
import sys

def create_app(db_name):
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_name}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    return app

def query_4():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        colonists = User.query.filter(User.address == 'module_1').all()
        for colonist in colonists:
            print(colonist)

def query_5():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        colonists = User.query.filter(
            User.address == 'module_1',
            ~User.speciality.contains('engineer'),
            ~User.position.contains('engineer')
        ).all()
        for colonist in colonists:
            print(colonist.id)

def query_6():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        minors = User.query.filter(User.age < 18).all()
        for minor in minors:
            print(f"{minor.surname} {minor.name} - {minor.age} лет")

def query_7():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        colonists = User.query.filter(
            (User.position.contains('chief')) | (User.position.contains('middle'))
        ).all()
        for colonist in colonists:
            print(colonist)

def query_8():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        jobs = Jobs.query.filter(
            Jobs.work_size < 20,
            Jobs.is_finished == False
        ).all()
        for job in jobs:
            print(job)

def query_9():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        all_jobs = Jobs.query.all()
        max_collaborators = 0

        for job in all_jobs:
            if job.collaborators:
                count = len(job.collaborators.split(','))
                if count > max_collaborators:
                    max_collaborators = count

        jobs_with_max_team = []
        for job in all_jobs:
            if job.collaborators:
                count = len(job.collaborators.split(','))
                if count == max_collaborators:
                    jobs_with_max_team.append(job)

        team_leaders = set()
        for job in jobs_with_max_team:
            leader = User.query.get(job.team_leader)
            if leader:
                team_leaders.add((leader.surname, leader.name))
        for surname, name in team_leaders:
            print(f"{surname} {name}")

def query_10():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        colonists = User.query.filter(
            User.address == 'module_1',
            User.age < 21
        ).all()
        for colonist in colonists:
            colonist.address = 'module_3'
        db.session.commit()
        print(f"Изменен адрес у {len(colonists)} колонистов")

def query_12():
    db_name = input("Введите имя базы данных: ")
    app = create_app(db_name)
    with app.app_context():
        department = Department.query.get(1)
        if not department:
            print("Департамент с id=1 не найден")
            return

        member_ids = [int(id.strip()) for id in department.members.split(',')]

        for user_id in member_ids:
            user = User.query.get(user_id)
            if user:
                total_hours = db.session.query(db.func.sum(Jobs.work_size)) \
                                  .filter(Jobs.team_leader == user_id) \
                                  .scalar() or 0

                if total_hours > 25:
                    print(f"{user.surname} {user.name} - {total_hours} часов")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        query_number = sys.argv[1]

        if query_number == '4':
            query_4()
        elif query_number == '5':
            query_5()
        elif query_number == '6':
            query_6()
        elif query_number == '7':
            query_7()
        elif query_number == '8':
            query_8()
        elif query_number == '9':
            query_9()
        elif query_number == '10':
            query_10()
        elif query_number == '12':
            query_12()
        else:
            print("Неверный номер запроса. Используйте 4-10 или 12")
    else:
        print("Использование: python queries.py <номер_запроса>")
        print("Доступные запросы: 4, 5, 6, 7, 8, 9, 10, 12")