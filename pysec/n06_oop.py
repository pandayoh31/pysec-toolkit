"""NIVEAU 6 — Programmation orientée objet : moteur de détection
Notions : classes, __init__, attributs, méthodes, @property, __str__, __eq__,
          héritage, super(), classe "abstraite", polymorphisme.

Idée : chaque détecteur reçoit les lignes une par une (comme un flux de logs dans
un SIEM) et produit des objets Alert.
Lance les tests :  python -m pytest tests/test_n06_oop.py -v
"""
from pysec.n02_logs import parse_line


class Alert:
    """Une alerte : ip, count, kind (défaut "bruteforce").

    - severity (propriété calculée) : >= 20 "critique", >= 10 "haute", sinon "moyenne"
    - to_dict() -> {"ip", "count", "kind", "severity"}
    - str(alert) -> "[CRITIQUE] bruteforce 203.0.113.66 (23)"
    - deux alertes sont égales si leurs to_dict() sont égaux
    """
    # TODO : __init__, @property severity, to_dict, __str__, __eq__


class Detector:
    """Classe de base. Attributs : threshold (défaut 5), lines_seen (compteur, 0 au départ).

    - feed(line)  -> à redéfinir dans les classes filles (lève NotImplementedError ici)
    - alerts()    -> à redéfinir (lève NotImplementedError ici)
    - feed_all(lines) -> appelle feed() sur chaque ligne puis retourne self.alerts()
    """
    kind = "generic"
    # TODO


class BruteForceDetector(Detector):
    """Compte les échecs par IP. alerts() : une Alert par IP >= threshold,
    triées par count décroissant puis IP. kind = "bruteforce".
    N'oublie pas d'incrémenter lines_seen à chaque ligne reçue."""
    kind = "bruteforce"
    # TODO : __init__ avec super().__init__(threshold), feed, alerts


class UserEnumDetector(Detector):
    """Détecte l'énumération d'utilisateurs : pour chaque IP, compte le nombre
    d'utilisateurs DIFFÉRENTS tentés via "invalid user". Seuil par défaut : 3.
    kind = "user_enum". Indice : un dict d'ensembles (set)."""
    kind = "user_enum"
    # TODO
