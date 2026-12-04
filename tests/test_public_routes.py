import pytest
from app import create_app


@pytest.fixture
def client(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()


def test_public_pages_and_health(client):
    for path in ['/', '/about', '/how-it-works', '/food-safety', '/impact', '/contact', '/terms']:
        assert client.get(path).status_code == 200

    res_health = client.get('/health')
    assert res_health.status_code == 200
    assert res_health.get_json()['status'] == 'ok'

    res_impact = client.get('/api/impact')
    assert res_impact.status_code == 200
    assert 'co2_saved_kg' in res_impact.get_json()



def test_contact_form_submission(client):
    res = client.post('/contact', data={
        'name': 'Jane Helper',
        'email': 'jane@example.com',
        'message': 'Interested in volunteering for weekend pickups.'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b'Thank you for reaching out' in res.data


def test_index_renders_for_signed_in_organization(client):
    with client.session_transaction() as sess:
        sess['user_id'] = 'org_1'
        sess['role'] = 'organization'
        sess['verification_status'] = 'verified'
        sess['name'] = 'Hope Haven'

    res = client.get('/')
    assert res.status_code == 200
    assert b'Request Portions' in res.data
