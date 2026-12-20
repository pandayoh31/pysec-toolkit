# Leçon 3 — Fichiers, exceptions, modules et ligne de commande

> À lire avant `pysec/n03_files_cli.py`.

## 1. Lire et écrire un fichier

```python
from pathlib import Path
Path("demo.txt").write_text("alpha\n\nbeta\n", encoding="utf-8")   # préparation

with open("demo.txt", encoding="utf-8") as f:   # "r" (lecture) par défaut
    for ligne in f:                             # ligne par ligne, économe en mémoire
        print(repr(ligne))                      # repr montre les '\n' cachés
```

- `with` ferme automatiquement le fichier, même en cas d'erreur. Utilise-le toujours.
- Chaque ligne lue **garde son `\n` final**. Pour l'enlever : `ligne.rstrip("\n")`, ou `ligne.strip()` (qui enlève aussi les espaces aux deux bouts).
- Précise toujours `encoding="utf-8"` : sous Windows (ton ThinkPad), l'encodage par défaut n'est pas UTF-8.

Modes d'ouverture : `"r"` lire, `"w"` écrire (écrase), `"a"` ajouter, `"rb"`/`"wb"` binaire.

```python
with open("sortie.txt", "w", encoding="utf-8") as f:
    f.write("première ligne\n")
    print("deuxième ligne", file=f)    # print peut écrire dans un fichier
```

`pathlib.Path` est l'outil moderne pour les chemins : `Path("data") / "auth.log"` fonctionne sous Linux comme sous Windows.

## 2. Les exceptions

Quand quelque chose tourne mal, Python **lève** une exception. Sans traitement, le programme s'arrête avec un traceback.

```python
try:
    with open("nexiste_pas.txt") as f:
        contenu = f.read()
except FileNotFoundError as e:
    print("Fichier absent :", e)
except PermissionError:
    print("Accès refusé")
else:
    print("lu sans erreur")       # seulement si aucune exception
finally:
    print("toujours exécuté")
```

Exceptions courantes : `ValueError` (valeur incorrecte, ex. `int("abc")`), `KeyError`, `IndexError`, `TypeError`,
`FileNotFoundError`, `OSError` (famille des erreurs système et réseau).

### Lever ses propres erreurs

```python
def lire_port(texte):
    p = int(texte)                 # peut déjà lever ValueError
    if not 1 <= p <= 65535:
        raise ValueError(f"port hors plage : {p}")
    return p
```

### Créer une exception personnalisée

```python
class ConfigError(Exception):
    """Erreur de configuration de l'outil."""

def charger(chemin):
    try:
        return open(chemin).read()
    except FileNotFoundError:
        raise ConfigError(f"config introuvable : {chemin}")

try:
    charger("absent.conf")
except ConfigError as e:
    print("Erreur :", e)
```

Pourquoi ? Le code appelant n'a pas à connaître les détails internes. Il attrape **une** erreur métier claire.

> Règle : n'écris jamais `except:` tout seul (il avale tout, même Ctrl+C). Attrape l'exception précise que tu attends.

## 3. Le module csv

```python
import csv

lignes = [["port", "service"], [22, "ssh"], [443, "https"]]
with open("services.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for l in lignes:
        w.writerow(l)

with open("services.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)                 # tout revient en str : ['22', 'ssh']
```

`newline=""` évite les lignes vides parasites sous Windows. `csv` gère aussi les virgules à l'intérieur des valeurs, ce qu'un `",".join()` ne fait pas.

## 4. Modules et imports

Chaque fichier `.py` est un **module**. Un dossier avec un `__init__.py` est un **paquet**.

```text
pysec/
  __init__.py
  n02_logs.py        -> contient count_failures
  n03_files_cli.py   -> fait : from pysec.n02_logs import count_failures
```

Tu réutilises ainsi ton travail du niveau 2 sans le recopier. Lance les scripts depuis la racine du projet,
de préférence avec `python -m pysec.n03_files_cli`, pour que l'import `pysec.` fonctionne.

### `if __name__ == "__main__":`

Ce bloc ne s'exécute que si le fichier est lancé directement, pas quand il est importé (par les tests par exemple).

## 5. Écrire un outil en ligne de commande avec argparse

```python
import argparse

def main(argv=None):
    parser = argparse.ArgumentParser(description="Ping de démonstration")
    parser.add_argument("host")                                  # positionnel, obligatoire
    parser.add_argument("-c", "--count", type=int, default=4)    # option avec valeur
    parser.add_argument("-v", "--verbose", action="store_true")  # drapeau True/False
    args = parser.parse_args(argv)
    print(args.host, args.count, args.verbose)
    return 0

main(["8.8.8.8", "--count", "2", "-v"])   # simule la ligne de commande
```

- `parse_args(argv)` : si `argv` vaut `None`, argparse lit les vrais arguments du terminal (`sys.argv`) ;
  si on lui passe une liste, il l'utilise. C'est ce qui rend `main` **testable**.
- `--help` est généré automatiquement.
- Le nom d'attribut vient de l'option longue : `--count` → `args.count`.

### Sorties et codes de retour

```python
import sys
print("résultat normal")                       # stdout : les données
print("Erreur : fichier absent", file=sys.stderr)  # stderr : les messages d'erreur
```

Convention Unix : un programme renvoie **0 si tout va bien**, autre chose en cas d'erreur.
`raise SystemExit(main())` transmet ce code au shell (`echo $?` pour le voir).
Séparer stdout et stderr permet de faire `outil log > resultats.txt` sans polluer le fichier avec les erreurs.

## Pièges fréquents

- Appeler `parse_args()` sans `argv` : les tests ne peuvent plus injecter leurs arguments.
- Attraper `FileNotFoundError` mais le laisser remonter tel quel alors qu'on attend une exception perso.
- Oublier que `csv.reader` renvoie des chaînes (`"10"`, pas `10`).

## Mini-exercices d'échauffement

1. Écris un script qui compte les lignes non vides d'un fichier passé en argument, et affiche une erreur propre s'il n'existe pas.
2. Ajoute une option `--min-length` qui ignore les lignes plus courtes.
3. Vérifie avec `echo $?` que ton script renvoie 1 en cas d'erreur.

## Lien cyber

Un analyste écrit sans arrêt des petits outils jetables : extraire, filtrer, exporter en CSV pour Excel ou pour un ticket.
Un outil qui gère ses erreurs, a un `--help` et respecte stdout/stderr peut s'enchaîner avec `grep`, `jq`, cron ou n8n.

➡️ Tu peux attaquer le niveau 3.
