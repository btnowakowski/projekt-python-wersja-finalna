"""Formularze WTForms (warstwa prezentacji - walidacja danych wejściowych)."""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError, Regexp

from .repositories.user_repository import UserRepository

WYMAGANE = 'To pole jest wymagane.'


class LoginForm(FlaskForm):
    username = StringField('Nazwa użytkownika', validators=[DataRequired(message=WYMAGANE)])
    password = PasswordField('Hasło', validators=[DataRequired(message=WYMAGANE)])
    submit = SubmitField('Zaloguj się')


class RegisterForm(FlaskForm):
    username = StringField(
        'Nazwa użytkownika',
        validators=[
            DataRequired(message=WYMAGANE),
            Length(min=3, max=80, message='Nazwa musi mieć od 3 do 80 znaków.'),
            Regexp(
                r'^[A-Za-z0-9_]+$',
                message='Dozwolone tylko litery, cyfry i znak _.',
            ),
        ],
    )
    password = PasswordField(
        'Hasło',
        validators=[
            DataRequired(message=WYMAGANE),
            Length(min=6, message='Hasło musi mieć co najmniej 6 znaków.'),
        ],
    )
    confirm_password = PasswordField(
        'Potwierdź hasło',
        validators=[
            DataRequired(message=WYMAGANE),
            EqualTo('password', message='Hasła muszą się zgadzać.'),
        ],
    )
    submit = SubmitField('Zarejestruj się')

    def validate_username(self, username):
        if UserRepository.get_by_username(username.data):
            raise ValidationError('Ta nazwa użytkownika jest już zajęta.')
