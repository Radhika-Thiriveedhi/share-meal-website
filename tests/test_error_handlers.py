import pytest
from app import create_app


@pytest.fixture
def client(test_data_dir):
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()


def test_404_and_auth_redirect(client):
    res_404 = client.get('/missing-sharemeal-page')
    assert res_404.status_code == 404

    for protected in ['/admin/dashboard', '/donor/dashboard', '/org/dashboard', '/volunteer/dashboard']:
        res = client.get(protected, follow_redirects=False)
        assert res.status_code == 302



def test_role_required_blocks_wrong_role(client):
    with client.session_transaction() as sess:
        sess['user_id'] = 'donor_1'
        sess['role'] = 'donor'
        sess['name'] = 'Donor User'

    res = client.get('/admin/dashboard', follow_redirects=False)
    assert res.status_code in (302, 403)
