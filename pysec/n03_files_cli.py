"""NIVEAU 3 — Fichiers, exceptions et outil en ligne de commande
Notions : open() / with, encodage, exceptions (try/except/raise, exception perso),
          module csv, argparse, sys.stderr, codes de retour, imports entre modules.

Une fois fini, tu pourras lancer :
  python -m pysec.n03_files_cli data/auth.log --threshold 10 --output rapport.csv
Lance les tests :  python -m pytest tests/test_n03_files_cli.py -v
"""
import argparse
import csv
import sys

from pysec.n02_logs import count_failures


class LogFileError(Exception):
    """Erreur levée quand le fichier de logs est illisible."""


def read_lines(path) -> list[str]:
    """Lit le fichier et retourne ses lignes SANS le '\\n' final, en ignorant
    les lignes vides (ou ne contenant que des espaces).

    Si le fichier n'existe pas : lève LogFileError (et pas FileNotFoundError).
    """
    # TODO 1 : with open(path, encoding="utf-8") as f:
    # TODO 2 : try / except FileNotFoundError -> raise LogFileError("...")
    raise NotImplementedError


def write_report(path, counts: dict[str, int]) -> None:
    """Écrit un CSV :
        ip,failures
        2.2.2.2,10
        ...
    Trié par nombre décroissant, puis IP alphabétique.
    """
    # TODO : csv.writer, writerow pour l'en-tête puis pour chaque ligne
    # Attention : open(..., "w", newline="") pour éviter les lignes vides sous Windows
    raise NotImplementedError


def main(argv=None) -> int:
    """Point d'entrée CLI.

    Arguments :
        logfile               (positionnel)
        -t / --threshold INT  (défaut 5)
        -o / --output CHEMIN  (optionnel : écrit le CSV)

    Comportement :
        - affiche sur stdout une ligne "IP NOMBRE" par IP >= seuil (tri décroissant)
        - si --output : écrit le rapport CSV avec ces mêmes IP
        - retourne 0 si tout va bien
        - si le fichier est absent : message contenant "Erreur" sur stderr, retourne 1
    """
    # TODO : argparse.ArgumentParser(), add_argument, parse_args(argv)
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
