from datetime import datetime, timedelta
from app import create_app


def _login(client, email, password):
    return client.post('/login', data={'email': email, 'password': password}, follow_redirects=False)


def test_auth_login_logout_and_profile_routes(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    assert client.get('/login').status_code == 200
    assert client.get('/register').status_code == 200
    assert client.get('/register/donor').status_code == 200

    res = _login(client, 'greenbites@restaurant.com', 'Donor@123')
    assert res.status_code == 302
    assert '/donor/dashboard' in res.headers['Location']

    assert client.get('/profile').status_code == 200
    assert client.get('/logout', follow_redirects=False).status_code == 302
