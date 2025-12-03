from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, BooleanField, PasswordField, DateField, SelectField
from wtforms.validators import DataRequired, Email, Length, EqualTo, NumberRange
from datetime import datetime

class RegistrationForm(FlaskForm):
    surname = StringField('Фамилия', validators=[DataRequired(), Length(min=2, max=50)])
    name = StringField('Имя', validators=[DataRequired(), Length(min=2, max=50)])
    age = IntegerField('Возраст', validators=[DataRequired(), NumberRange(min=1, max=120)])
    position = StringField('Должность', validators=[DataRequired(), Length(max=100)])
    speciality = StringField('Специальность', validators=[DataRequired(), Length(max=100)])
    address = StringField('Адрес', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=100)])
    password = PasswordField('Пароль', validators=[
        DataRequired(),
        Length(min=6, message='Пароль должен быть не менее 6 символов')
    ])
    confirm_password = PasswordField('Подтвердите пароль', validators=[
        DataRequired(),
        EqualTo('password', message='Пароли должны совпадать')
    ])

class JobForm(FlaskForm):
    job = TextAreaField('Описание работы', validators=[DataRequired(), Length(max=500)])
    work_size = IntegerField('Объем работы (часы)', validators=[DataRequired(), NumberRange(min=1)])
    collaborators = StringField('Участники (через запятую)', validators=[DataRequired()])
    is_finished = BooleanField('Завершена')
    team_leader = SelectField('Руководитель', coerce=int, validators=[DataRequired()])

class DepartmentForm(FlaskForm):
    title = StringField('Название департамента', validators=[DataRequired(), Length(max=100)])
    chief = SelectField('Руководитель', coerce=int, validators=[DataRequired()])
    members = StringField('Члены департамента (через запятую)', validators=[DataRequired()])
    email = StringField('Email департамента', validators=[DataRequired(), Email(), Length(max=100)])