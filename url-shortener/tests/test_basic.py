import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    res = client.get('/')
    assert res.status_code == 200
    assert res.get_json()['status'] == 'healthy'

def test_shorten_valid_url(client):
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    assert res.status_code == 201
    data = res.get_json()
    assert 'short_code' in data

def test_shorten_invalid_url(client):
    res = client.post('/api/shorten', json={"url": "bad_url"})
    assert res.status_code == 400

def test_redirect_and_stats(client):
    # Create short url
    res = client.post('/api/shorten', json={"url": "https://google.com"})
    short_code = res.get_json()['short_code']

    # Redirect
    redirect_res = client.get(f'/{short_code}')
    assert redirect_res.status_code == 302

    # Stats
    stats_res = client.get(f'/api/stats/{short_code}')
    stats = stats_res.get_json()
    assert stats['clicks'] == 1
    assert stats['url'] == "https://google.com"

def test_redirect_invalid_code(client):
    res = client.get('/notexist123')
    assert res.status_code == 404
