from models import Role


def test_authors_list(client):
    r = client.get('/api/authors')
    assert r.status_code == 200


def test_create_author_as_admin(client, admin_user):
    token = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Mark Twen"},
                    headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 201


def test_update_author_requires_admin(client, admin_user):
    token = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Mark Twen"},
                    headers={'Authorization': f'Bearer {token}'})

    r = client.patch('/api/authors/1', json={"name": "Elchin Aliyev"},
                     headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200

def test_delete_author_as_admin(client, admin_user):
    token = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Mark Twen"},
                    headers={'Authorization': f'Bearer {token}'})

    r = client.delete('/api/authors/1', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 204
