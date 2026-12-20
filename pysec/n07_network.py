"""NIVEAU 7 — Réseau : scanner de ports TCP et récupération de bannière
Notions : module socket, gestion des timeouts, OSError, context managers,
          concurrence avec concurrent.futures.ThreadPoolExecutor.

⚠️ CADRE LÉGAL : scanne UNIQUEMENT 127.0.0.1, ton homelab (Kali, Juice Shop, Wazuh)
ou une cible explicitement autorisée (THM/HTB). Scanner un système tiers sans
autorisation est une infraction (art. 323-1 et s. du Code pénal).
Lance les tests :  python -m pytest tests/test_n07_network.py -v
"""
import socket
from concurrent.futures import ThreadPoolExecutor


def parse_ports(spec: str) -> list[int]:
    """"22,80,8000-8002" -> [22, 80, 8000, 8001, 8002] (trié, sans doublon).
    ValueError si : vide, non numérique, plage inversée, port hors 1-65535."""
    raise NotImplementedError


def is_port_open(host: str, port: int, timeout: float = 0.5) -> bool:
    """True si une connexion TCP aboutit. Indice : socket.create_connection + except OSError."""
    raise NotImplementedError


def grab_banner(host: str, port: int, timeout: float = 1.0) -> str | None:
    """Se connecte, lit jusqu'à 1024 octets, renvoie le texte nettoyé (strip) ou None."""
    raise NotImplementedError


def scan(host: str, ports: list[int], workers: int = 50, timeout: float = 0.5) -> list[int]:
    """Teste les ports en parallèle et renvoie la liste triée des ports ouverts."""
    # Étape 1 : écris d'abord une version séquentielle (simple boucle) qui passe le test.
    # Étape 2 : remplace-la par ThreadPoolExecutor(max_workers=workers) et ex.map(...)
    # Étape 3 (bonus) : mesure la différence avec time.perf_counter() sur 1-1024.
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    spec = sys.argv[2] if len(sys.argv) > 2 else "1-1024"
    for p in scan(host, parse_ports(spec)):
        print(p, grab_banner(host, p) or "")
