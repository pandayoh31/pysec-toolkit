"""NIVEAU 4 — Encodage, hachage et crypto "jouet"
Notions : str vs bytes (.encode/.decode), base64, hashlib, hexadécimal,
          opérateur XOR (^), ord()/chr(), modulo, lecture de wordlist.

⚠️ Le cassage de hash ne se fait que sur TES propres hash (labs, CTF, Root-Me...).
Lance les tests :  python -m pytest tests/test_n04_crypto.py -v
"""
import base64
import hashlib

ALGOS = {"md5", "sha1", "sha256", "sha512"}


def b64_encode(text: str) -> str:
    """'Rocket' -> 'Um9ja2V0'  (str -> bytes -> base64 -> str)"""
    raise NotImplementedError


def b64_decode(s: str) -> str:
    """'Um9ja2V0' -> 'Rocket'"""
    raise NotImplementedError


def hash_text(text: str, algo: str = "sha256") -> str:
    """Retourne le hash hexadécimal de text. ValueError si algo pas dans ALGOS."""
    # Indice : hashlib.new(algo, données_en_bytes).hexdigest()
    raise NotImplementedError


def identify_hash(h: str) -> str | None:
    """Devine l'algorithme d'après la longueur d'une chaîne hexadécimale :
        32 -> md5, 40 -> sha1, 64 -> sha256, 128 -> sha512
    Retourne None si ce n'est pas de l'hexa ou si la longueur ne correspond pas.
    Doit accepter les majuscules.
    """
    raise NotImplementedError


def crack_hash(target: str, wordlist_path) -> str | None:
    """Attaque par dictionnaire : retourne le mot dont le hash == target, sinon None.
    - identifie l'algo avec identify_hash (ValueError si inconnu)
    - target peut être en majuscules
    """
    raise NotImplementedError


def xor_bytes(data: bytes, key: bytes) -> bytes:
    """XOR de data avec une clé répétée (key[i % len(key)]). ValueError si clé vide.
    Propriété : xor_bytes(xor_bytes(d, k), k) == d
    """
    raise NotImplementedError


def caesar(text: str, shift: int) -> str:
    """Chiffre de César : décale uniquement les lettres a-z / A-Z, garde la casse,
    laisse le reste intact. shift peut être négatif."""
    raise NotImplementedError
