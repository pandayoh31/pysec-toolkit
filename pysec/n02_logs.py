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
    if "Failed password" in line:
        status = "failed"
    elif "Accepted password" in line:
        status = "accepted"
    else:
        return None
    
    mots = line.split() 
    pos = mots.index("from") 
    user = mots[pos - 1] 
    ip = mots[pos + 1] 
    parse = {"status": status, "user": user, "ip": ip}
    return parse


def count_failures(lines: list[str]) -> dict[str, int]:
    """Compte les échecs de connexion par IP. Ex : {"203.0.113.66": 23, ...}"""
    ip_counts = {}
    for line in lines:
        event = parse_line(line)
        if event is None:
            continue
        if event["status"] == "failed":
            ip = event["ip"]
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

    return ip_counts



def detect_bruteforce(lines: list[str], threshold: int = 5) -> list[str]:
    """Liste TRIÉE des IP ayant au moins `threshold` échecs."""
    ip_counts = count_failures(lines)
    bruteforce_ips = [ip for ip, count in ip_counts.items() if count >= threshold]
    return sorted(bruteforce_ips)

    

def top_users(lines: list[str], n: int = 3) -> list[tuple[str, int]]:
    """Les n comptes les plus ciblés par des échecs : [("root", 29), ...]

    Tri : nombre décroissant, puis nom alphabétique en cas d'égalité.
    """
    user_counts = {}
    for line in lines:
        event = parse_line(line)
        if event is None:
            continue
        if event["status"] == "failed":
            user = event["user"]
            user_counts[user] = user_counts.get(user, 0) + 1
    return sorted(user_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]
