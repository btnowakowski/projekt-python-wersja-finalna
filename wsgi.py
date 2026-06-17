"""Punkt wejścia WSGI dla aplikacji Flask."""

import os

from werkzeug.middleware.proxy_fix import ProxyFix

from source import create_app

app = create_app()

app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)


if __name__ == '__main__':
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    app.run(debug=debug)
