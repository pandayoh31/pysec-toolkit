# Leçon 8 — HTTP avec requests et en-têtes de sécurité

> À lire avant `pysec/n08_http.py`. Cible : ton Juice Shop (homelab) ou tes propres sites.

## 1. HTTP en bref

Une requête : une **méthode** (GET, POST…), une **URL**, des **en-têtes**, parfois un **corps**.
Une réponse : un **code de statut**, des **en-têtes**, un **corps**.

| Code | Sens |
|---|---|
| 2xx | succès (200 OK) |
| 3xx | redirection (301, 302) |
| 4xx | erreur client (401 non authentifié, 403 interdit, 404 introuvable) |
| 5xx | erreur serveur |

## 2. La bibliothèque requests

`requests` n'est pas dans la bibliothèque standard : elle s'installe avec `pip` (c'est fait via `requirements.txt`).

```text
>>> import requests
>>> r = requests.get("http://127.0.0.1:8000/", timeout=5)
>>> r.status_code
200
>>> r.headers["Content-Type"]
'text/html; charset=utf-8'
>>> r.text[:80]          # le corps en texte ; r.content en bytes ; r.json() si c'est du JSON
>>> r.url                # URL FINALE, après d'éventuelles redirections
>>> r.history            # la liste des redirections suivies
```

Autres usages courants :

```text
requests.get(url, params={"q": "test"}, timeout=5)        # ?q=test
requests.post(url, data={"login": "a"}, timeout=5)         # formulaire
requests.post(url, json={"login": "a"}, timeout=5)         # JSON
requests.get(url, headers={"User-Agent": "pysec"}, timeout=5)
s = requests.Session()                                     # garde les cookies entre requêtes
```

**Toujours un `timeout`** : sans lui, une requête peut rester bloquée indéfiniment. Les tests le vérifient.

Erreurs à attraper : `requests.exceptions.Timeout`, `ConnectionError`, et leur mère commune `requests.exceptions.RequestException`.

## 3. Les en-têtes sont insensibles à la casse

Selon la RFC, `Content-Type` et `content-type` sont le même en-tête. `r.headers` de requests le gère déjà, mais un simple `dict` Python non :

```python
h = {"content-type": "text/html"}
print("Content-Type" in h)                              # False !
print("content-type" in {k.lower() for k in h})         # True : on normalise
```

Normaliser en minuscules dans un **set** puis tester l'appartenance est le bon réflexe.

## 4. Les en-têtes de sécurité à connaître

| En-tête | Protège contre |
|---|---|
| `Strict-Transport-Security` (HSTS) | rétrogradation vers HTTP, interception |
| `Content-Security-Policy` (CSP) | XSS, injection de scripts |
| `X-Content-Type-Options: nosniff` | interprétation abusive du type MIME |
| `X-Frame-Options` / CSP `frame-ancestors` | clickjacking |
| `Referrer-Policy` | fuite d'URL vers des sites tiers |
| `Permissions-Policy` | accès abusif caméra, micro, géolocalisation |

Et l'en-tête `Server: Apache/2.4.49` qui **divulgue une version** : un attaquant n'a plus qu'à chercher les CVE correspondantes
(Apache 2.4.49 a justement une faille de path traversal célèbre, CVE-2021-41773).

## 5. Les attributs de cookies

```text
Set-Cookie: session=ab12cd; Path=/; Secure; HttpOnly; SameSite=Strict
            └ nom=valeur ┘  └──────────── attributs ─────────────┘
```

| Attribut | Effet |
|---|---|
| `Secure` | cookie envoyé seulement en HTTPS |
| `HttpOnly` | illisible depuis JavaScript : limite le vol de session par XSS |
| `SameSite` | limite l'envoi depuis d'autres sites : protège du CSRF |

Pour analyser la chaîne : `split(";")`, `strip()` chaque morceau, et rappelle-toi qu'un attribut peut avoir une valeur (`SameSite=Lax`)
ou non (`Secure`). `"SameSite=Lax".split("=")[0]` donne le nom seul.

## 6. Tester du code réseau sans réseau : le « mock »

Un test ne doit pas dépendre d'Internet. On remplace temporairement `requests.get` par une fausse fonction :

```python
class FausseReponse:
    status_code = 418
    headers = {"Server": "teapot"}

def faux_get(url, **kwargs):
    print("appel intercepté :", url, kwargs)
    return FausseReponse()

# Dans un test pytest : monkeypatch.setattr(module.requests, "get", faux_get)
r = faux_get("http://lab", timeout=3)
print(r.status_code)
```

Regarde `tests/test_n08_http.py` : la fausse réponse définit exactement ce que ta fonction `audit_url` va recevoir.
Ton code doit donc lire `r.status_code`, `r.url` et `r.headers` comme il le ferait avec une vraie réponse.

## 7. Valider une entrée avant de l'utiliser

```python
url = "ftp://x"
print(url.startswith(("http://", "https://")))   # startswith accepte un tuple
```

Valider le schéma évite de transmettre n'importe quoi à la bibliothèque (et c'est une première défense contre les SSRF quand l'URL vient d'un utilisateur).

## Pièges fréquents

- Pas de timeout.
- Comparer les noms d'en-têtes sans normaliser la casse.
- Oublier qu'il peut ne pas y avoir de `Set-Cookie` ni de `Server` : `headers.get(...)` renvoie alors `None`.
- Conclure « HTTPS » à partir de l'URL de départ au lieu de l'URL finale.

## Mini-exercices d'échauffement

1. Lance `python3 -m http.server 8000`, fais un GET dessus et affiche tous les en-têtes.
2. Affiche uniquement les noms d'en-têtes, en minuscules et triés.
3. Fais un GET vers un port fermé et attrape proprement l'exception.

## Lien cyber

C'est la base de tout scanner web (Nikto, ZAP, observatory de Mozilla) et de la catégorie OWASP A05 *Security Misconfiguration*.
Un audit d'en-têtes est souvent un premier livrable concret et rapide à vendre à une PME, à côté de ta maintenance WordPress.

➡️ Tu peux attaquer le niveau 8, puis le projet final (niveau 9, voir le README).
