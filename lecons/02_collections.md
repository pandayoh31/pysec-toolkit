# Leçon 2 — Listes, dictionnaires, tuples et tri

> À lire avant `pysec/n02_logs.py`.

## 1. Découper du texte avec split()

```python
ligne = "2026-12-18 GET /admin 403 10.0.0.7"
mots = ligne.split()          # découpe sur les espaces
print(mots)                   # ['2026-12-18', 'GET', '/admin', '403', '10.0.0.7']
print(mots[1], mots[-1])      # GET 10.0.0.7

print("a,b,,c".split(","))    # ['a', 'b', '', 'c']  séparateur choisi
```

Pour trouver un élément **par rapport à un mot repère** plutôt qu'à une position fixe :

```python
mots = "user bob logged in from 10.1.1.1".split()
pos = mots.index("from")      # position du mot "from"
print(mots[pos + 1])          # le mot juste après : 10.1.1.1
```

C'est plus robuste que `mots[5]` : si le format change un peu avant le repère, ça marche encore.
`index()` lève `ValueError` si le mot n'existe pas : vérifie avec `in` avant si besoin.

## 2. Listes

Collection **ordonnée** et **modifiable**.

```python
ports = [22, 80]
ports.append(443)             # ajout à la fin
ports.extend([8080, 8443])
print(len(ports), ports[0], ports[-1])
print(ports[1:3])             # slicing : [80, 443]
print(22 in ports)

for i, p in enumerate(ports): # index + valeur
    print(i, p)
```

### Compréhensions de liste

Construire une liste filtrée/transformée en une ligne :

```python
codes = [200, 403, 404, 200, 500]
erreurs = [c for c in codes if c >= 400]       # filtrer
en_texte = [str(c) for c in codes]             # transformer
print(erreurs, en_texte)
```

## 3. Dictionnaires : le cœur de l'analyse de logs

Un dict associe une **clé** à une **valeur**. Recherche instantanée par clé.

```python
d = {"GET": 3, "POST": 1}
print(d["GET"])               # 3
d["PUT"] = 1                  # ajout
print(d.get("DELETE"))        # None (pas d'erreur)
print(d.get("DELETE", 0))     # 0 : valeur par défaut
print(d["DELETE"] if "DELETE" in d else "absent")

for cle, val in d.items():    # parcourir les paires
    print(cle, val)
print(list(d.keys()), list(d.values()))
```

### Le motif « compteur »

À retenir par cœur, tu vas l'utiliser partout en SOC :

```python
methodes = ["GET", "POST", "GET", "GET", "DELETE"]
compte = {}
for m in methodes:
    compte[m] = compte.get(m, 0) + 1
print(compte)                 # {'GET': 3, 'POST': 1, 'DELETE': 1}
```

`d[m] += 1` planterait (`KeyError`) au premier passage, car la clé n'existe pas encore. `get(m, 0)` règle ça.

> Plus tard : `collections.Counter` fait la même chose en une ligne. Écris d'abord la version à la main.

### Filtrer un dictionnaire

```python
compte = {"GET": 3, "POST": 1, "DELETE": 1}
frequents = [m for m, n in compte.items() if n >= 2]
print(frequents)
```

## 4. Tuples

Comme une liste, mais **non modifiable**. Idéal pour un petit groupe de valeurs liées.

```python
paire = ("root", 29)
user, nb = paire              # déballage (unpacking)
print(user, nb)
```

`dict.items()` produit justement des tuples `(clé, valeur)`.

## 5. Trier

```python
print(sorted([3, 1, 2]))                  # nouvelle liste triée
print(sorted([3, 1, 2], reverse=True))
print(sorted(["10.0.0.9", "10.0.0.10"]))  # tri alphabétique ! "10" < "9"
```

### Trier avec une clé : key= et lambda

`key` est une fonction appliquée à chaque élément ; Python trie selon son résultat.

```python
scores = [("alice", 5), ("bob", 9), ("carl", 5)]
print(sorted(scores, key=lambda t: t[1]))          # par score croissant
print(sorted(scores, key=lambda t: t[1], reverse=True))
```

`lambda t: t[1]` est une mini-fonction anonyme : « prends t, renvoie t[1] ».

**Tri sur plusieurs critères** : la clé renvoie un tuple, comparé élément par élément.
Astuce pour mélanger décroissant et croissant : le signe moins sur un nombre.

```python
scores = [("carl", 5), ("bob", 9), ("alice", 5)]
print(sorted(scores, key=lambda t: (-t[1], t[0])))
# [('bob', 9), ('alice', 5), ('carl', 5)]  -> score décroissant, puis nom A→Z
```

Puis `[:n]` pour garder les n premiers.

## 6. Renvoyer None proprement

Une fonction de parsing doit souvent dire « cette ligne ne m'intéresse pas » :

```python
def parse_code(ligne):
    mots = ligne.split()
    if len(mots) < 4:
        return None
    return int(mots[3])

r = parse_code("x")
if r is not None:             # on teste None avec `is`
    print(r)
```

## Pièges fréquents

- `mots.index("for") + 1` peut dépasser la liste si la ligne est tronquée.
- Modifier une liste pendant qu'on la parcourt : évite.
- `sorted()` renvoie une nouvelle liste ; `liste.sort()` trie sur place et renvoie `None`.
- Le tri d'IP sous forme de texte est alphabétique, pas numérique (c'est ce que demandent les tests ici).

## Mini-exercices d'échauffement

1. À partir de `"GET /a 200|POST /b 403|GET /c 403"`, découpe sur `|`, puis compte les codes HTTP.
ligne = "GET /a 200|POST /b 403|GET /c 403"
requetes = ligne.split("|")
codes = [int(requete.split()[-1]) for requete in requetes]
compte = {}
for element in codes:
    compte[element] = compte.get(element, 0) + 1
print(compte)

2. Trie `{"a": 3, "b": 7, "c": 3}` par valeur décroissante puis clé.
dictionnaire = {"a": 3, "b": 7, "c": 3}
classement = sorted(dictionnaire.items(), key=lambda t:(-t[1], t[0]))
print(classement)
3. Donne la liste des clés dont la valeur est ≥ 3.
dictionnaire = {"a": 3, "b": 7, "c": 3}
frequents = [m for m, n in dictionnaire.items() if n >= 3]
print(frequents)

## Lien cyber

Ce que tu codes au niveau 2, c'est exactement ce que fait une règle Wazuh de type `frequency` ou `fail2ban` :
compter des événements par source et déclencher au-delà d'un seuil. Savoir le faire en Python te permet d'analyser
un log que ton SIEM ne connaît pas, ou de prototyper une règle avant de la déployer.

➡️ Tu peux attaquer le niveau 2.
