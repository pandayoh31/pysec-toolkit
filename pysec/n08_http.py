"""NIVEAU 8 — HTTP : audit des en-têtes de sécurité
Notions : bibliothèque requests (pip), en-têtes HTTP, cookies, timeouts,
          gestion d'erreurs réseau, "mock" en test (monkeypatch).

Cible conseillée : ton Juice Shop du homelab (http://<ip-vm>:3000) ou tes propres sites.
Lance les tests :  python -m pytest tests/test_n08_http.py -v
"""
import requests

SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]


def missing_security_headers(headers) -> list[str]:
    """Liste (dans l'ordre de SECURITY_HEADERS) des en-têtes absents.
    La comparaison doit ignorer la casse."""
    raise NotImplementedError


def cookie_flag_issues(set_cookie: str) -> list[str]:
    """Pour une valeur Set-Cookie, renvoie les attributs manquants parmi
    ["Secure", "HttpOnly", "SameSite"] (dans cet ordre), en ignorant la casse.
    Ex : "sid=1; Path=/" -> ["Secure", "HttpOnly", "SameSite"]"""
    raise NotImplementedError


def leaks_version(server: str | None) -> bool:
    """True si l'en-tête Server divulgue une version (contient un chiffre)."""
    raise NotImplementedError


def audit_url(url: str, timeout: float = 5) -> dict:
    """Fait un GET (avec timeout !) et renvoie :
        {"url", "status", "https" (URL finale en https ?), "missing_headers",
         "server", "leaks_version", "cookie_issues" ([] si pas de cookie)}
    ValueError si l'URL ne commence pas par http:// ou https://."""
    raise NotImplementedError


if __name__ == "__main__":
    import json, sys
    print(json.dumps(audit_url(sys.argv[1]), indent=2, ensure_ascii=False))
