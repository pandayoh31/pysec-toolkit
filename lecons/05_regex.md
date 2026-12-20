# Leçon 5 — Les expressions régulières (regex)

> À lire avant `pysec/n05_regex_ioc.py`. Garde [regex101.com](https://regex101.com) ouvert (choisis « Python »).

Une regex est un **motif** qui décrit une famille de chaînes. Là où `split()` dépend d'un format fixe, une regex retrouve
une IP, un mail ou un hash **n'importe où** dans un texte libre (rapport, mail, page web).

## 1. Premiers pas avec le module re

```python
import re
texte = "Alerte 4625 à 09:14, puis 4624 à 09:15"
print(re.findall(r"\d+", texte))        # toutes les suites de chiffres
print(re.search(r"\d\d:\d\d", texte).group())   # première correspondance : '09:14'
print(re.sub(r"\d", "#", "pin 1234"))   # remplacement : 'pin ####'
```

Toujours écrire les motifs en **chaîne brute** `r"..."`, sinon Python interprète les `\` avant `re`.

| Fonction | Rôle |
|---|---|
| `re.findall(motif, texte)` | liste de toutes les correspondances |
| `re.search(motif, texte)` | première correspondance (objet) ou `None` |
| `re.fullmatch(motif, texte)` | la chaîne **entière** correspond-elle ? |
| `re.sub(motif, rempl, texte)` | remplacer |
| `re.compile(motif)` | pré-compiler un motif réutilisé |

## 2. Le vocabulaire de base

| Élément | Signification | Exemple |
|---|---|---|
| `.` | n'importe quel caractère (sauf `\n`) | `a.c` → abc, a-c |
| `\d` `\w` `\s` | chiffre, caractère de mot (lettre, chiffre, `_`), espace | |
| `\D` `\W` `\S` | le contraire | |
| `[abc]` `[a-f0-9]` | un caractère parmi un ensemble | `[A-Fa-f0-9]` = hexa |
| `[^...]` | un caractère **hors** de l'ensemble | `[^\s]` = pas un espace |
| `\.` | un vrai point (échappé) | |
| `^` `$` | début / fin de chaîne | |
| `\b` | frontière de mot (entre `\w` et non-`\w`) | |

### Quantificateurs

| Quantificateur | Nombre de répétitions |
|---|---|
| `?` | 0 ou 1 |
| `*` | 0 ou plus |
| `+` | 1 ou plus |
| `{3}` | exactement 3 |
| `{2,4}` | de 2 à 4 |

```python
import re
print(re.findall(r"[A-Z]{2,4}-\d{3}", "ref FR-123 et ABCDE-1 et USA-999"))  # ['FR-123', 'USA-999']
```

## 3. Alternatives et groupes

`|` signifie « ou ». Les parenthèses regroupent.

```python
import re
print(re.findall(r"chat|chien", "un chat, un chien"))
print(re.findall(r"(?:GET|POST) /\w+", "GET /login POST /api"))
```

**Piège majeur de `findall`** : s'il y a des groupes **capturants** `( )`, il renvoie le contenu des groupes, pas la correspondance complète.

```python
import re
t = "GET /login POST /api"
print(re.findall(r"(GET|POST) /\w+", t))     # ['GET', 'POST']       <- piège
print(re.findall(r"(?:GET|POST) /\w+", t))   # ['GET /login', 'POST /api']
```

`(?:...)` = groupe **non capturant** : il regroupe sans capturer. Utilise-le par défaut dans ce niveau.

Les groupes capturants restent utiles pour **extraire des morceaux** :

```python
import re
m = re.search(r"user (\w+) from (\S+)", "Failed user bob from 10.0.0.9")
print(m.group(1), m.group(2))
```

## 4. Valider une plage de nombres

Une regex ne « comprend » pas les nombres, elle voit des caractères. Pour dire « de 0 à 59 » (des minutes), on découpe en cas :

```python
import re
MINUTE = r"(?:[0-5]?\d)"                 # 0-9 ou 00-59
HEURE = r"(?:2[0-3]|[01]?\d)"            # 20-23, ou 0-19
motif = re.compile(rf"\b{HEURE}:{MINUTE}\b")
print(motif.findall("09:14 23:59 24:00 7:5"))   # ['09:14', '23:59', '7:5']
```

Même logique pour un octet d'IP de 0 à 255 : découpe en cas (« 250 à 255 », « 200 à 249 », etc.), du plus spécifique au plus général.
Et pour répéter « octet + point » trois fois, un groupe non capturant suivi de `{3}`.

## 5. L'ordre des alternatives et les frontières

Le moteur essaie les alternatives **de gauche à droite** et prend la première qui marche :

```python
import re
print(re.findall(r"\d{2}|\d{4}", "2026"))      # ['20', '26']  la courte gagne
print(re.findall(r"\d{4}|\d{2}", "2026"))      # ['2026']
```

`\b` empêche de matcher au milieu d'un mot plus long :

```python
import re
print(re.findall(r"\d{3}", "port 4443"))       # ['444']
print(re.findall(r"\b\d{3}\b", "port 4443 et 443"))   # ['443']
```

## 6. Nettoyer et dédoublonner

```python
urls = ["http://a.fr/x.", "http://b.fr)", "http://a.fr/x."]
propres = [u.rstrip(".,;)") for u in urls]     # enlève la ponctuation finale
uniques = list(dict.fromkeys(propres))          # dédoublonne en GARDANT l'ordre
print(uniques)
```

`set(...)` dédoublonne aussi, mais **perd l'ordre**.

## 7. Le « défanging »

En threat intel, on neutralise les IOC pour qu'ils ne soient pas cliquables dans un rapport ou un ticket.
L'ordre des `replace()` compte : réfléchis à ce qui se passe si tu remplaces les points avant ou après le schéma `http`.

```python
print("a.b.c".replace(".", "[.]"))
```

## Pièges fréquents

- Oublier le `r` devant le motif.
- Un `.` non échappé dans une IP ou un domaine : il matche n'importe quel caractère.
- Groupes capturants avec `findall`.
- Une regex trop gourmande : `https?://.*` avale tout jusqu'à la fin de la ligne ; préfère « tout sauf espace et guillemets ».

## Mini-exercices d'échauffement

1. Extrais tous les numéros d'événements Windows à 4 chiffres de `"4625 4624 46250 4688"` (pas 46250).
2. Extrais les noms de domaine `.fr` d'un texte.
3. Avec un groupe capturant, récupère l'utilisateur dans `"Accepted password for alice from 1.2.3.4"`.

## Lien cyber

Les regex sont partout : règles Wazuh (`<regex>`), décodeurs de logs, YARA, Sigma, filtres Splunk, `grep -E`.
Un extracteur d'IOC fait gagner un temps énorme sur le traitement des bulletins CERT-FR ou des mails de phishing remontés par les utilisateurs.

➡️ Tu peux attaquer le niveau 5.
