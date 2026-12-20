# Leçon 4 — Bytes, encodages, hachage et crypto « jouet »

> À lire avant `pysec/n04_crypto.py`.

## 1. str et bytes : la distinction la plus importante en sécurité

- `str` : du **texte** (des caractères Unicode).
- `bytes` : des **octets** bruts (0 à 255). C'est ce qui circule sur le réseau, dans les fichiers binaires, dans les fonctions crypto.

```python
texte = "é"
octets = texte.encode("utf-8")    # str -> bytes
print(octets, len(texte), len(octets))   # b'\xc3\xa9' 1 2
print(octets.decode("utf-8"))     # bytes -> str : é

b = b"ABC"
print(b[0], list(b))              # un bytes indexé donne un ENTIER : 65 [65, 66, 67]
print(bytes([72, 105]))           # liste d'entiers -> bytes : b'Hi'
```

Retiens : **encode = vers bytes, decode = vers str**. La plupart des erreurs `TypeError: a bytes-like object is required` viennent d'un oubli d'`.encode()`.

## 2. Représentations : hexadécimal et base64

Ce sont des **encodages**, pas du chiffrement : n'importe qui peut les inverser.

```python
data = b"Hi!"
print(data.hex())                 # '486921'
print(bytes.fromhex("486921"))    # b'Hi!'
print(hex(255), int("ff", 16))    # '0xff' 255
```

```python
import base64
enc = base64.b64encode(b"admin:admin")
print(enc)                        # b'YWRtaW46YWRtaW4='
print(base64.b64decode(enc))
```

`b64encode` prend et renvoie des **bytes**. Pour manipuler du texte, il faut donc encoder avant et décoder après.
Tu croiseras base64 dans les en-têtes `Authorization: Basic`, les JWT, les pièces jointes mail et les charges PowerShell obfusquées (`-enc`).

## 3. Les fonctions de hachage

Un hash transforme n'importe quelle donnée en une empreinte de taille fixe. Il est **à sens unique** : on ne peut pas « déhacher ».

```python
import hashlib
h = hashlib.sha256(b"bonjour")
print(h.hexdigest())              # 64 caractères hexadécimaux

print(hashlib.new("md5", "bonjour".encode()).hexdigest())   # choisir l'algo par son nom
print(hashlib.algorithms_guaranteed)
```

| Algorithme | Taille hexa | Statut |
|---|---|---|
| MD5 | 32 | cassé (collisions), encore partout dans les IOC |
| SHA-1 | 40 | déprécié |
| SHA-256 | 64 | standard actuel |
| SHA-512 | 128 | standard |

Propriétés : même entrée → même hash ; un seul caractère change → hash totalement différent.
La **longueur** d'un hash hexadécimal trahit donc souvent son algorithme.

### Pourquoi on peut quand même « casser » un hash

On ne l'inverse pas : on **devine**. On hache chaque mot d'une liste et on compare au hash cible.
C'est l'attaque par dictionnaire (John, Hashcat). Elle marche parce que les humains choisissent des mots de passe prévisibles.
Les vraies protections : **sel** (salt) aléatoire par utilisateur et algorithmes **lents** (bcrypt, Argon2), jamais un SHA-256 seul.

Pour comparer proprement, normalise : `.strip()` (le `\n` des fichiers) et `.lower()` (un hash peut être écrit en majuscules).

## 4. Tester l'appartenance à un alphabet

```python
def est_binaire(s):
    return len(s) > 0 and all(c in "01" for c in s)
print(est_binaire("0101"), est_binaire("012"))
```

Un dictionnaire peut remplacer une cascade de `if` :

```python
tailles = {1: "octet", 2: "mot", 4: "double mot"}
print(tailles.get(4), tailles.get(3))   # 'double mot' None
```

## 5. L'opérateur XOR (^)

XOR compare deux bits : 1 s'ils sont différents, 0 sinon.

```python
print(0b1010 ^ 0b0110)            # 12 (0b1100)
a, k = 77, 42
c = a ^ k
print(c, c ^ k)                   # (a ^ k) ^ k == a : XOR est réversible
```

Appliqué octet par octet avec une clé plus courte que les données, on **répète la clé** grâce au modulo :

```python
cle = b"AB"
for i in range(5):
    print(i, i % len(cle), cle[i % len(cle)])   # 0 1 0 1 0 -> 65 66 65 66 65
```

`enumerate(data)` te donne `(i, octet)` à chaque tour, et `bytes(...)` peut se construire à partir d'une expression génératrice d'entiers.

XOR à clé répétée est omniprésent dans les malwares (obfuscation de chaînes) et dans les CTF. Ce n'est **pas** un chiffrement sûr.

## 6. Caractères et codes : ord() / chr()

```python
print(ord("A"), ord("a"), chr(98))      # 65 97 'b'
print(ord("z") - ord("a"))              # 25 : position dans l'alphabet
```

Le modulo permet de « boucler » : position 27 dans un alphabet de 26 lettres → `27 % 26 == 1`.
En Python, `-1 % 26 == 25` : le modulo d'un négatif reste positif, ce qui simplifie un décalage négatif.

Pour décaler une lettre : la ramener à une position 0-25, décaler, appliquer le modulo, revenir à un caractère.
Pense à traiter majuscules et minuscules séparément, et à laisser intact tout le reste.

## Pièges fréquents

- Hacher un `str` : `hashlib.sha256("x")` lève `TypeError`.
- Comparer un hash avec le mot lu dans le fichier sans enlever le `\n`.
- Confondre encodage (base64, hex) et chiffrement.
- Diviser par zéro (`i % 0`) si la clé est vide : vérifie-le et lève une erreur explicite.

## Mini-exercices d'échauffement

1. Décode `"U2VjdXJpdHk="`, puis donne sa représentation hexadécimale.
2. Calcule le SHA-1 de `"toulouse"` et vérifie que sa longueur vaut 40.
3. Écris une fonction qui renvoie la lettre décalée de 1 (`"a"` → `"b"`, `"z"` → `"a"`).

## Lien cyber

Ce niveau couvre une bonne part des épreuves « Cryptanalyse » et « Encodage » de Root-Me et TryHackMe.
Dans un SOC, tu manipules des hash (VirusTotal, IOC), du base64 (PowerShell encodé), du XOR (analyse de malware).

➡️ Tu peux attaquer le niveau 4.
