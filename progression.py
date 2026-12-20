"""Affiche ta progression niveau par niveau :  python progression.py"""
import subprocess
import sys
from pathlib import Path

NIVEAUX = [
    ("01", "Mots de passe", "bases, conditions, boucles"),
    ("02", "Logs SSH", "listes, dicts, tri"),
    ("03", "Fichiers & CLI", "exceptions, csv, argparse"),
    ("04", "Crypto", "bytes, base64, hashlib, XOR"),
    ("05", "Regex & IOC", "module re"),
    ("06", "POO", "classes, héritage"),
    ("07", "Réseau", "socket, threads"),
    ("08", "HTTP", "requests, en-têtes"),
]

root = Path(__file__).parent
for num, titre, notions in NIVEAUX:
    test = next(root.glob(f"tests/test_n{num}_*.py"))
    r = subprocess.run([sys.executable, "-m", "pytest", str(test), "-q", "--no-header", "-p", "no:cacheprovider"],
                       capture_output=True, text=True, cwd=root)
    last = (r.stdout.strip().splitlines() or ["?"])[-1]
    statut = "✅" if r.returncode == 0 else "⬜"
    print(f"{statut} Niveau {num} — {titre:<15} ({notions})  ->  {last}")
