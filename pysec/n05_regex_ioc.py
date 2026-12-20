"""NIVEAU 5 — Expressions régulières : extracteur d'IOC (indicateurs de compromission)
Notions : module re, compile, findall, groupes non capturants (?:...), \\b,
          quantificateurs, dédoublonnage en gardant l'ordre.

Cas d'usage SOC : coller un rapport d'incident / un mail et en sortir les IOC
à mettre dans le SIEM (Wazuh) ou une blocklist.
Lance les tests :  python -m pytest tests/test_n05_regex_ioc.py -v
Outil conseillé pour tester tes regex : regex101.com (mode Python)
"""
import re

# TODO : écris tes patterns compilés ici, par ex. :
# IP = re.compile(r"...")


def extract_ipv4(text: str) -> list[str]:
    """IPv4 VALIDES uniquement (chaque octet 0-255), sans doublon, dans l'ordre d'apparition.
    '999.1.1.1' et '10.0.0.256' doivent être ignorées."""
    raise NotImplementedError


def extract_emails(text: str) -> list[str]:
    raise NotImplementedError


def extract_urls(text: str) -> list[str]:
    """URL http/https. Retire la ponctuation finale parasite (. , ; ))."""
    raise NotImplementedError


def extract_hashes(text: str) -> list[str]:
    """Hash MD5 / SHA1 / SHA256 (hexa de 32, 40 ou 64 caractères), renvoyés en minuscules.
    Attention : un MD5 ne doit pas être détecté À L'INTÉRIEUR d'un SHA256 (\\b !)."""
    raise NotImplementedError


def extract_iocs(text: str) -> dict:
    """{"ips": [...], "emails": [...], "urls": [...], "hashes": [...]}"""
    raise NotImplementedError


def defang(ioc: str) -> str:
    """Neutralise un IOC pour le partager sans lien cliquable :
        http://evil.com -> hxxp://evil[.]com
        https://...     -> hxxps://...
        1.2.3.4         -> 1[.]2[.]3[.]4
    """
    raise NotImplementedError
