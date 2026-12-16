import requests

from bluesky_httpserver.tests.conftest import fastapi_server_fs  # noqa: F401


def test_healthz_without_queue_server(fastapi_server_fs, monkeypatch, unused_tcp_port):  # noqa: F811
    monkeypatch.delenv("QSERVER_HTTP_SERVER_CONFIG", raising=False)
    monkeypatch.setenv("QSERVER_ZMQ_CONTROL_ADDRESS", "tcp://127.0.0.1:1")
    fastapi_server_fs(http_server_host="127.0.0.1", http_server_port=str(unused_tcp_port))

    base_url = f"http://127.0.0.1:{unused_tcp_port}"
    response = requests.get(f"{base_url}/healthz", timeout=2)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["Cache-Control"] == "no-store"
    assert requests.get(f"{base_url}/api/status", timeout=2).status_code == 401
