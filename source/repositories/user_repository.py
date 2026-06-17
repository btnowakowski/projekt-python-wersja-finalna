"""Repozytorium użytkowników - jedyne miejsce, w którym czytamy/zapisujemy User w DB."""

from ..extensions import db
from ..models import User


class UserRepository:
    """Operacje CRUD na encji User (wzorzec Repository)."""

    @staticmethod
    def get_by_id(user_id):
        return db.session.get(User, int(user_id))

    @staticmethod
    def get_by_username(username):
        return User.query.filter_by(username=username).first()

    @staticmethod
    def create(username, password):
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user
