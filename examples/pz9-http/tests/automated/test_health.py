from http.server import HTTPServer
from threading import Thread
from urllib.request import urlopen
from urllib.error import HTTPError
import pytest
from projects.src.app import Handler


@pytest.fixture
def base_url():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        worker.join(timeout=3)
        server.server_close()


@pytest.mark.smoke
def test_health(base_url):
    with urlopen(base_url + "/health", timeout=3) as r:
        assert r.status == 200 and r.read() == b"ok"


def test_unknown(base_url):
    with pytest.raises(HTTPError) as err:
        urlopen(base_url + "/unknown", timeout=3)
    assert err.value.code == 404
    assert err.value.read() == b"not found"
    err.value.close()
