import pytest
from pysec import n08_http
from pysec.n08_http import SECURITY_HEADERS, missing_security_headers, cookie_flag_issues, leaks_version, audit_url


def test_headers_manquants_tous():
    assert missing_security_headers({}) == SECURITY_HEADERS


def test_headers_insensible_casse():
    h = {"strict-transport-security": "max-age=31536000", "X-FRAME-OPTIONS": "DENY"}
    manquants = missing_security_headers(h)
    assert "Strict-Transport-Security" not in manquants
    assert "X-Frame-Options" not in manquants
    assert "Content-Security-Policy" in manquants


def test_cookie_flags():
    assert cookie_flag_issues("session=abc; Path=/") == ["Secure", "HttpOnly", "SameSite"]
    assert cookie_flag_issues("session=abc; Secure; HttpOnly; SameSite=Strict") == []
    assert cookie_flag_issues("sid=1; secure; samesite=Lax") == ["HttpOnly"]


def test_leaks_version():
    assert leaks_version("Apache/2.4.49 (Unix)") is True
    assert leaks_version("nginx") is False
    assert leaks_version(None) is False


class FakeResponse:
    status_code = 200
    url = "https://lab.local/"
    headers = {"Server": "nginx/1.18.0", "Set-Cookie": "sid=1; Path=/", "X-Frame-Options": "DENY"}


def test_audit_url(monkeypatch):
    appels = {}

    def fake_get(url, **kwargs):
        appels.update(kwargs)
        return FakeResponse()

    monkeypatch.setattr(n08_http.requests, "get", fake_get)
    r = audit_url("http://lab.local")
    assert "timeout" in appels, "Toujours mettre un timeout sur une requête réseau"
    assert r["status"] == 200
    assert r["https"] is True
    assert r["server"] == "nginx/1.18.0"
    assert r["leaks_version"] is True
    assert "X-Frame-Options" not in r["missing_headers"]
    assert r["cookie_issues"] == ["Secure", "HttpOnly", "SameSite"]


def test_audit_url_schema_invalide():
    with pytest.raises(ValueError):
        audit_url("ftp://lab.local")
