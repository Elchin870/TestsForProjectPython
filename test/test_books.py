from models import Role


def test_books_list(client):
    r = client.get('/api/books')
    assert r.status_code == 200


def test_create_book_as_admin(client, admin_user):
    token = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Elchin Aliyev"},
                    headers={'Authorization': f'Bearer {token}'})

    r = client.post('/api/books', json={'title': 'Hello World', 'pages': 300, 'author_id': 1},
                    headers={
                        'Authorization': f'Bearer {token}'
                    })
    assert r.status_code == 201


def test_create_book_as_user(client, normal_user, admin_user):
    token = client.post('/api/auth/login', json={
        'email': normal_user.email,
        'password': 'user123'
    }).json()['access_token']

    token_admin = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Tolstoy"},
                    headers={'Authorization': f'Bearer {token_admin}'})

    r = client.post('/api/books', json={'title': 'Herb ve Sulh', 'pages': 700, 'author_id': 1},
                    headers={
                        'Authorization': f'Bearer {token}'
                    })
    assert r.status_code == 201


def test_update_book_as_admin(client, admin_user):
    token = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Elxan Elatli"},
                    headers={'Authorization': f'Bearer {token}'})

    r = client.post('/api/books', json={'title': 'Xeyanet', 'pages': 350, 'author_id': 1},
                    headers={'Authorization': f'Bearer {token}'})

    r = client.patch(f'/api/books/1', json={'title': 'Betrayal', 'pages': 370, 'author_id': 1},
                     headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200


def test_update_book_as_user(client, normal_user, admin_user):
    token_user = client.post('/api/auth/login', json={
        'email': normal_user.email,
        'password': 'user123'
    }).json()['access_token']

    token_admin = client.post('/api/auth/login', json={
        'email': admin_user.email,
        'password': 'admin123'
    }).json()['access_token']

    r = client.post('/api/authors', json={"name": "Fyodor Dostoyevski"},
                    headers={'Authorization': f'Bearer {token_admin}'})

    r = client.post('/api/books', json={'title': 'Suc ve Ceza', 'pages': 900, 'author_id': 1},
                    headers={'Authorization': f'Bearer {token_admin}'})

    r = client.patch(f'/api/books/1', json={'title': 'Crime and Punishment', 'pages': 850, 'author_id': 1},
                     headers={'Authorization': f'Bearer {token_user}'})
    assert r.status_code == 200
