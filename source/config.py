import os
import secrets

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class Config:
    """Konfiguracja bazowa aplikacji."""

    # W produkcji SECRET_KEY MUSI pochodzić z otoczenia - inaczej po każdym
    # restarcie sesje użytkowników zostaną unieważnione. W trybie debug
    # dopuszczamy losową wartość dla wygody pracy lokalnej.
    SECRET_KEY = os.environ.get('SECRET_KEY')
    if not SECRET_KEY:
        if os.environ.get('FLASK_DEBUG') == '1' or os.environ.get('TESTING'):
            SECRET_KEY = secrets.token_hex(32)
        else:
            raise RuntimeError(
                'SECRET_KEY nie jest ustawiony. Uzupełnij zmienną środowiskową '
                '(zob. .env.example) lub włącz FLASK_DEBUG=1 dla trybu deweloperskiego.'
            )

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URI', 'sqlite:///database.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
