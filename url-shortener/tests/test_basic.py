import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert data['service'] == 'URL Shortener API'

def test_shorten_and_redirect(client):
    url = 'https://www.example.com/test'
    resp = client.post('/api/shorten', json={'url': url})
    assert resp.status_code == 200
    data = resp.get_json()
    assert 'short_code' in data
    code = data['short_code']
    # Test redirect
    resp2 = client.get(f'/{code}', follow_redirects=False)
    assert resp2.status_code == 302
    assert resp2.headers['Location'] == url

def test_invalid_url(client):
    resp = client.post('/api/shorten', json={'url': 'not_a_url'})
    assert resp.status_code == 400
    data = resp.get_json()
    assert 'error' in data

def test_analytics(client):
    url = 'https://www.example.com/analytics'
    resp = client.post('/api/shorten', json={'url': url})
    code = resp.get_json()['short_code']
    # Click the link 3 times
    for _ in range(3):
        client.get(f'/{code}')
    stats = client.get(f'/api/stats/{code}')
    assert stats.status_code == 200
    data = stats.get_json()
    assert data['url'] == url
    assert data['clicks'] == 3
    assert 'created_at' in data

def test_redirect_404(client):
    resp = client.get('/zzzzzz')
    assert resp.status_code == 404

def test_stats_404(client):
    resp = client.get('/api/stats/zzzzzz')
    assert resp.status_code == 404