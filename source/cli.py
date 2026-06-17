"""Polecenia CLI Flask (np. seed danych testowych)."""

import click

from .extensions import db
from .repositories.user_repository import UserRepository


def register_cli(app):
    @app.cli.command('seed-user')
    @click.option('--username', default='demo', help='Nazwa użytkownika.')
    @click.option('--password', default='demo123', help='Hasło.')
    def seed_user(username, password):
        """Tworzy konto testowe (idempotentne)."""
        existing = UserRepository.get_by_username(username)
        if existing:
            click.echo(f'Użytkownik {username!r} już istnieje (id={existing.id}).')
            return
        user = UserRepository.create(username, password)
        click.echo(f'Utworzono użytkownika {user.username!r} (id={user.id}).')

    @app.cli.command('init-db')
    def init_db():
        """Tworzy wszystkie tabele wg modeli."""
        db.create_all()
        click.echo('Baza danych zainicjalizowana.')
