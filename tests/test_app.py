import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    return app.test_client()

def test_shorten_and_redirect(client):
    response = client.post('/api/shorten', json={'url': 'https://www.example.com'})
    assert response.status_code == 201
    data = response.get_json()
    short_code = data['short_code']

    stats_before = client.get(f'/api/stats/{short_code}').get_json()
    assert stats_before['clicks'] == 0

    response = client.get(f'/{short_code}', follow_redirects=False)
    assert response.status_code == 302

    stats_after = client.get(f'/api/stats/{short_code}').get_json()
    assert stats_after['clicks'] == 1

def test_invalid_url(client):
    response = client.post('/api/shorten', json={'url': 'bad_url'})
    assert response.status_code == 400

def test_missing_url_field(client):
    response = client.post('/api/shorten', json={})
    assert response.status_code == 400

def test_404_redirect(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404

def test_404_stats(client):
    response = client.get('/api/stats/nonexistent')
    assert response.status_code == 404