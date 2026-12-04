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


def test_donor_portal_routes_and_create_donation(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    _login(client, 'greenbites@restaurant.com', 'Donor@123')
    for path in ['/donor/dashboard', '/donor/donations', '/donor/donations/create', '/donor/requests', '/donor/history']:
        assert client.get(path).status_code == 200

    now = datetime.utcnow()
    res = client.post('/donor/donations/create', data={
        'food_name': 'Roasted Vegetable Soup',
        'food_category': 'cooked_meals',
        'quantity_published': '20',
        'unit': 'portions',
        'preparation_datetime': (now - timedelta(hours=1)).isoformat()[:16],
        'collection_deadline': (now + timedelta(hours=5)).isoformat()[:16],
        'storage_conditions': 'hot_held',
        'packaging_condition': 'food_grade_containers',
        'pickup_address': '120 Market St, Loading Bay 1',
    }, follow_redirects=False)
    assert res.status_code == 302
    assert '/donor/donations' in res.headers['Location']

def test_organization_portal_routes(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    res = _login(client, 'hopehaven@shelter.org', 'Org@123')
    assert res.status_code == 302
    assert '/org/dashboard' in res.headers['Location']

    for path in ['/org/dashboard', '/org/browse', '/org/requests', '/org/history']:
        assert client.get(path).status_code == 200

def test_volunteer_portal_routes(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    res = _login(client, 'alex.v@volunteer.org', 'Vol@123')
    assert res.status_code == 302
    assert '/volunteer/dashboard' in res.headers['Location']

    for path in ['/volunteer/dashboard', '/volunteer/tasks', '/volunteer/history']:
        assert client.get(path).status_code == 200

def test_donor_api_my_donations_requires_donor_and_returns_json(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    assert client.get('/donor/api/my-donations', follow_redirects=False).status_code == 302

    _login(client, 'greenbites@restaurant.com', 'Donor@123')
    res = client.get('/donor/api/my-donations')
    assert res.status_code == 200
    body = res.get_json()
    assert 'count' in body and 'donations' in body
    assert body['count'] == len(body['donations'])
