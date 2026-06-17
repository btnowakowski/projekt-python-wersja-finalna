"""Testy widoków publicznych i autoryzacji."""


def test_index_loads(client):
    r = client.get('/')
    assert r.status_code == 200
    assert 'Radar Płac'.encode('utf-8') in r.data


def test_healthz(client):
    r = client.get('/healthz')
    assert r.status_code == 200
    assert r.is_json
    assert r.get_json() == {'status': 'ok'}


def test_404_renders(client):
    r = client.get('/no-such-page')
    assert r.status_code == 404
    assert b'404' in r.data


def test_register_login_flow(client):
    # Rejestracja
    r = client.post('/register', data={
        'username': 'alice', 'password': 'secret123', 'confirm_password': 'secret123'
    }, follow_redirects=True)
    assert r.status_code == 200

    # Logowanie
    r = client.post('/login', data={
        'username': 'alice', 'password': 'secret123'
    }, follow_redirects=False)
    assert r.status_code == 302  # przekierowanie do /report

    # Po zalogowaniu mamy dostęp do raportu
    r = client.get('/report')
    assert r.status_code == 200


def test_register_validates_username_chars(client):
    r = client.post('/register', data={
        'username': 'al ice', 'password': 'secret123', 'confirm_password': 'secret123'
    })
    assert r.status_code == 200
    assert 'litery'.encode('utf-8') in r.data


def test_register_password_mismatch(client):
    r = client.post('/register', data={
        'username': 'bob', 'password': 'secret123', 'confirm_password': 'other'
    })
    assert r.status_code == 200
    assert 'zgadza'.encode('utf-8') in r.data


def test_api_report_requires_login(client):
    r = client.get('/api/report', follow_redirects=False)
    assert r.status_code == 302


def test_api_report_returns_json_when_logged_in(client):
    client.post('/register', data={
        'username': 'carol', 'password': 'secret123', 'confirm_password': 'secret123'
    }, follow_redirects=True)
    client.post('/login', data={'username': 'carol', 'password': 'secret123'},
                follow_redirects=True)
    r = client.get('/api/report')
    assert r.status_code == 200
    assert r.is_json
    payload = r.get_json()
    assert 'statistics' in payload
    assert 'sector_data' in payload
    assert 'yearly_data' in payload
