import time
from fastapi.testclient import TestClient
import backend.server as server

client = TestClient(server.app)


def test_security_headers_present():
    # Use a public endpoint
    r = client.get('/docs')
    assert r.status_code == 200
    # Check common headers set by middleware
    assert 'Content-Security-Policy' in r.headers
    assert r.headers.get('X-Content-Type-Options') == 'nosniff'
    assert r.headers.get('X-Frame-Options') == 'DENY'


def test_rate_limiter_blocks():
    # Make rate limiter small and clear store
    server.BACKEND_RATE_LIMIT_WINDOW_SECONDS = 1
    server.BACKEND_RATE_LIMIT_MAX_REQUESTS = 2
    server.RATE_LIMIT_STORE.clear()

    # Two requests should pass
    r1 = client.get('/docs')
    r2 = client.get('/docs')
    assert r1.status_code == 200
    assert r2.status_code == 200

    # Third should be blocked
    r3 = client.get('/docs')
    assert r3.status_code == 429

    # Wait for window to expire
    time.sleep(1.2)
    r4 = client.get('/docs')
    assert r4.status_code == 200
