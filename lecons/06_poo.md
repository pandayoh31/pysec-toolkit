# Leçon 6 — La programmation orientée objet (POO)

> À lire avant `pysec/n06_oop.py`.

Jusqu'ici, tu as manipulé des données (dicts) avec des fonctions séparées. La POO **regroupe les données et le code qui les
manipule** dans un même objet. Elle devient utile quand un élément a un **état** qui évolue (un détecteur qui accumule des compteurs).

## 1. Classe et instance

```python
class Machine:
    """Un hôte du réseau."""

    def __init__(self, nom, ip):
        self.nom = nom            # attributs d'instance
        self.ip = ip
        self.ports = []

    def ouvrir(self, port):       # méthode
        self.ports.append(port)

srv = Machine("srv-web", "10.0.0.5")    # instance
srv.ouvrir(443)
print(srv.nom, srv.ports)
```

- La **classe** est le plan ; l'**instance** est l'objet construit.
- `__init__` est appelé à la création, il initialise l'état.
- `self` désigne l'instance courante. C'est le premier paramètre de chaque méthode, mais on ne le passe pas à l'appel.

## 2. Attributs de classe et valeurs par défaut

```python
class Scanner:
    outil = "pysec"                     # attribut de CLASSE : partagé par toutes les instances

    def __init__(self, timeout=0.5):    # valeur par défaut
        self.timeout = timeout
        self.cibles_vues = 0

a, b = Scanner(), Scanner(timeout=2)
print(a.outil, a.timeout, b.timeout)
```

> Piège : ne mets jamais un objet modifiable (`[]`, `{}`) comme attribut de classe pour stocker de l'état : il serait partagé.
> Crée-le dans `__init__`.

## 3. Propriété calculée : @property

Une valeur qui **dépend** d'autres attributs se calcule à la demande plutôt que d'être stockée :

```python
class Disque:
    def __init__(self, utilise, total):
        self.utilise, self.total = utilise, total

    @property
    def etat(self):
        taux = self.utilise / self.total
        if taux >= 0.9:
            return "critique"
        return "ok"

d = Disque(95, 100)
print(d.etat)          # sans parenthèses, comme un attribut
d.utilise = 10
print(d.etat)          # toujours à jour
```

## 4. Méthodes spéciales (« dunder »)

Elles définissent le comportement de l'objet avec les opérations de Python.

```python
class Port:
    def __init__(self, numero, proto="tcp"):
        self.numero, self.proto = numero, proto

    def __str__(self):                  # appelé par print() et str()
        return f"{self.numero}/{self.proto}"

    def __repr__(self):                 # affichage technique (console, listes)
        return f"Port({self.numero!r}, {self.proto!r})"

    def __eq__(self, autre):            # comportement de ==
        return isinstance(autre, Port) and (self.numero, self.proto) == (autre.numero, autre.proto)

p = Port(22)
print(p, [p], p == Port(22), p == Port(22, "udp"))
```

Sans `__eq__`, deux objets sont égaux seulement s'ils sont **le même objet** en mémoire. Tes tests comparent des alertes : il te faut `__eq__`.

Une méthode `to_dict()` est un bon réflexe : elle facilite l'export JSON et les comparaisons.

## 5. Héritage

Une classe fille **réutilise** et **spécialise** une classe mère.

```python
class Regle:
    nom = "generique"

    def __init__(self, seuil=1):
        self.seuil = seuil
        self.vus = 0

    def verifier(self, evenement):
        raise NotImplementedError("à définir dans la classe fille")

    def verifier_tous(self, evenements):     # méthode commune, écrite UNE fois
        return [e for e in evenements if self.verifier(e)]


class RegleMotCle(Regle):
    nom = "mot_cle"

    def __init__(self, mot, seuil=1):
        super().__init__(seuil)              # initialise la partie "Regle"
        self.mot = mot

    def verifier(self, evenement):           # redéfinition (override)
        self.vus += 1
        return self.mot in evenement


r = RegleMotCle("sudo")
print(r.verifier_tous(["ls", "sudo su", "sudo -l"]), r.vus, r.nom)
print(isinstance(r, Regle))                  # True : une RegleMotCle EST une Regle
```

- `super().__init__(...)` appelle le constructeur de la mère : oublie-le et tes attributs communs n'existent pas.
- La mère lève `NotImplementedError` : elle se comporte comme une classe **abstraite** (un contrat que les filles remplissent).
  Le module `abc` permet de formaliser ça ; ici, la version simple suffit.

## 6. Polymorphisme

Plusieurs classes offrent la **même interface** ; le code appelant ne se soucie pas du type exact.

```python
# (suite de l'exemple précédent)
class RegleLongueur(Regle):
    nom = "longueur"
    def verifier(self, evenement):
        return len(evenement) > 10

regles = [RegleMotCle("sudo"), RegleLongueur()]
for regle in regles:
    print(regle.nom, regle.verifier_tous(["sudo rm -rf /tmp/x", "ls"]))
```

C'est exactement l'architecture d'un SIEM : un moteur qui fait passer chaque événement dans une liste de règles hétérogènes.

## 7. Le dictionnaire d'ensembles

Pour compter des valeurs **distinctes** par clé :

```python
vus = {}
for ip, page in [("1.1.1.1", "/a"), ("1.1.1.1", "/b"), ("1.1.1.1", "/a")]:
    vus.setdefault(ip, set()).add(page)   # crée le set si besoin, puis ajoute
print(vus, len(vus["1.1.1.1"]))            # 2 pages distinctes
```

## Pièges fréquents

- Oublier `self` dans la signature d'une méthode, ou `self.` devant un attribut.
- Redéfinir `__init__` dans une fille sans appeler `super().__init__`.
- Mettre `@property` mais appeler `objet.etat()` avec des parenthèses.
- État partagé via un attribut de classe modifiable.

## Mini-exercices d'échauffement

1. Crée une classe `Compte` (nom, tentatives) avec une méthode `echec()` et une propriété `verrouille` (vraie à partir de 3 échecs).
2. Ajoute `__str__` pour afficher `"bob (verrouillé)"`.
3. Crée `CompteAdmin(Compte)` verrouillé dès 2 échecs.

## Lien cyber

Les outils sérieux sont structurés ainsi : Scapy (chaque couche réseau est une classe), Impacket, les parsers de Wazuh,
les détecteurs d'un EDR. Savoir lire et écrire des classes est indispensable pour adapter ces outils.

➡️ Tu peux attaquer le niveau 6.
