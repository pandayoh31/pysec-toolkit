"""NIVEAU 2 — Analyse de logs SSH (détection de brute force)
Notions : str.split(), listes, dictionnaires, compteurs, tri avec key=, tuples.

Format des lignes (extrait de /var/log/auth.log) :
  Dec 18 08:01:02 srv sshd[1234]: Failed password for root from 203.0.113.66 port 4242 ssh2
  Dec 18 08:01:03 srv sshd[1235]: Failed password for invalid user admin from 198.51.100.23 port 4243 ssh2
  Dec 18 08:01:04 srv sshd[1236]: Accepted password for yohan from 192.168.1.20 port 51234 ssh2

Contrainte : PAS de regex à ce niveau (elles arrivent au niveau 5).
Lance les tests :  python -m pytest tests/test_n02_logs.py -v
"""


def parse_line(line: str) -> dict | None:
    """Transforme une ligne en dict {"status", "user", "ip"} ou None si non pertinente.

    - "Failed password"   -> status "failed"
    - "Accepted password" -> status "accepted"
    - autre ligne         -> None
    - "invalid user admin" -> user = "admin"
    """
    # TODO 1 : décide du status avec `in`, sinon return None
    # TODO 2 : mots = line.split()
    # TODO 3 : l'utilisateur est le mot après "for" (mots.index("for") + 1)
    #          ... sauf si ce mot vaut "invalid" : alors c'est le mot après "user"
    # TODO 4 : l'IP est le mot après "from"
    raise NotImplementedError


def count_failures(lines: list[str]) -> dict[str, int]:
    """Compte les échecs de connexion par IP. Ex : {"203.0.113.66": 23, ...}"""
    # TODO : dict vide, boucle, parse_line, dict.get(ip, 0) + 1
    raise NotImplementedError


def detect_bruteforce(lines: list[str], threshold: int = 5) -> list[str]:
    """Liste TRIÉE des IP ayant au moins `threshold` échecs."""
    # TODO : réutilise count_failures, .items(), sorted()
    raise NotImplementedError


def top_users(lines: list[str], n: int = 3) -> list[tuple[str, int]]:
    """Les n comptes les plus ciblés par des échecs : [("root", 29), ...]

    Tri : nombre décroissant, puis nom alphabétique en cas d'égalité.
    """
    # TODO : sorted(..., key=lambda kv: (-kv[1], kv[0])) puis slicing [:n]
    raise NotImplementedError
