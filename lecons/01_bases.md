# Leçon 1 — Les bases : variables, types, conditions, boucles, fonctions

> À lire avant `pysec/n01_password.py`. Durée : 45 min de lecture + essais.
> Ouvre un terminal Python interactif (`python3`) et tape chaque exemple toi-même.

## 1. Variables et types

Une variable est une étiquette posée sur une valeur. Python devine le type tout seul.

```python
nom = "Rocket"        # str  : texte
age = 32              # int  : entier
ratio = 0.75          # float: nombre à virgule
admin = False         # bool : True / False
rien = None           # absence de valeur

print(type(nom), type(age), type(admin))
```

`type(x)` te donne le type de n'importe quoi. C'est ton premier réflexe de débogage.

### Conversions

```python
port = int("22")      # "22" -> 22
texte = str(443)      # 443 -> "443"
print(port + 1, texte + "/tcp")
```

`"22" + 1` provoque une `TypeError` : Python ne mélange pas texte et nombre sans conversion explicite.

## 2. Les chaînes (str)

Une chaîne est une **séquence** de caractères : on peut mesurer sa longueur, l'indexer et la parcourir.

```python
s = "Tactical31!"
print(len(s))         # 11
print(s[0], s[-1])    # premier et dernier caractère : T !
print(s[0:8])         # découpage (slicing) : "Tactical"
print(s.lower(), s.upper())
print("31" in s)      # test d'appartenance : True
```

Méthodes de test très utiles (elles s'appliquent à **un** caractère comme à une chaîne entière) :

| Méthode | Vrai si… |
|---|---|
| `c.islower()` | minuscule |
| `c.isupper()` | majuscule |
| `c.isdigit()` | chiffre |
| `c.isalpha()` | lettre |
| `c.isspace()` | espace, tabulation… |

Les chaînes sont **immuables** : `s.lower()` ne modifie pas `s`, elle renvoie une nouvelle chaîne.

### f-strings (affichage propre)

```python
ip, essais = "203.0.113.66", 23
print(f"{ip} a fait {essais} tentatives")
print(f"{ip:<16}|{essais:>4}")   # alignement : utile pour les rapports
```

## 3. Booléens et conditions

```python
longueur = 9
if longueur >= 12:
    print("long")
elif longueur >= 8:
    print("correct")
else:
    print("court")
```

- L'**indentation** (4 espaces) définit les blocs. Pas d'accolades.
- Opérateurs : `==  !=  <  <=  >  >=`, et logiques `and`, `or`, `not`.
- Une valeur « vide » est considérée fausse : `""`, `0`, `[]`, `{}`, `None`.

Détail clé pour l'exercice : **un booléen est un entier**.

```python
print(True + True + False)   # 2
print(sum([True, False, True, True]))  # 3
```

## 4. Boucles

### for : parcourir une séquence

```python
for c in "ab1":
    print(c, c.isdigit())

for i in range(3):        # 0, 1, 2
    print(i)
```

### while : répéter tant qu'une condition est vraie

```python
tentatives = 0
while tentatives < 3:
    tentatives += 1
print(tentatives)
```

`break` sort de la boucle, `continue` passe au tour suivant.

### any() et all() : la façon « pythonique »

Au lieu de boucler avec un drapeau, on pose la question directement :

```python
mot = "porte42"
contient_chiffre = any(c.isdigit() for c in mot)     # au moins un ?
que_des_lettres = all(c.isalpha() for c in mot)      # tous ?
print(contient_chiffre, que_des_lettres)             # True False
```

`(c.isdigit() for c in mot)` est une **expression génératrice** : elle produit un booléen par caractère.

## 5. Fonctions

```python
def niveau_risque(nb_echecs: int, seuil: int = 5) -> str:
    """Retourne 'alerte' si le nombre d'échecs atteint le seuil."""
    if nb_echecs >= seuil:
        return "alerte"
    return "ok"

print(niveau_risque(7))           # utilise le seuil par défaut
print(niveau_risque(7, seuil=10)) # argument nommé
```

- `seuil: int = 5` : valeur par défaut ; `-> str` : annotation du type de retour (informative).
- La **docstring** (texte entre `"""`) documente la fonction : `help(niveau_risque)` l'affiche.
- `return` arrête la fonction immédiatement. Sans `return`, la fonction renvoie `None`.
- `raise NotImplementedError` dans le squelette : c'est la ligne que tu dois **remplacer** par ton code.

## 6. Les ensembles (set) et les dictionnaires, en aperçu

```python
interdits = {"admin", "root", "test"}    # set : test d'appartenance très rapide
print("root" in interdits)

profil = {"nom": "yohan", "admin": False}   # dict : clé -> valeur
print(profil["nom"])
```

Tu verras les dictionnaires en détail à la leçon 2. Au niveau 1, il suffit de savoir en **construire** un et en **renvoyer** un.

## Pièges fréquents

- `=` affecte, `==` compare.
- Oublier `return` : la fonction renvoie `None` et le test échoue avec `None != ...`.
- Comparer sans normaliser la casse : `"Azerty" in {"azerty"}` vaut `False`.
- Mal indenter un `return` : il se retrouve dans la boucle et sort au premier tour.

## Mini-exercices d'échauffement (dans le terminal)

1. Compte les voyelles de `"cybersecurite"` avec une boucle, puis avec `sum(...)`.
2. Écris `est_port_valide(p)` qui renvoie `True` si `1 <= p <= 65535`.
3. Avec `any()`, vérifie si `"P@ss"` contient un caractère de `"!@#$"`.

## Lien cyber

Les politiques de mots de passe (recommandations ANSSI, NIST SP 800-63B) combinent longueur, diversité des caractères et
**liste noire** de mots de passe connus. La liste noire compte plus que la complexité : `Azerty123!` coche
toutes les cases mais figure dans tous les dictionnaires d'attaque.

➡️ Tu peux attaquer le niveau 1.
