"""Widoki autoryzacji - logowanie, rejestracja, wylogowanie."""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user

from ..forms import LoginForm, RegisterForm
from ..repositories.user_repository import UserRepository

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.report'))

    form = LoginForm()
    if form.validate_on_submit():
        user = UserRepository.get_by_username(form.username.data)
        if user and user.check_password(form.password.data):
            login_user(user)
            flash('Zalogowano pomyślnie!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.report'))
        flash('Nieprawidłowa nazwa użytkownika lub hasło.', 'danger')
    return render_template('login.html', form=form)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.report'))

    form = RegisterForm()
    if form.validate_on_submit():
        UserRepository.create(form.username.data, form.password.data)
        flash('Konto zostało utworzone. Możesz się teraz zalogować.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('register.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Wylogowano.', 'info')
    return redirect(url_for('main.index'))
