import pytest
from conftest import DATA
from pysec.n04_crypto import b64_encode, b64_decode, hash_text, identify_hash, crack_hash, xor_bytes, caesar


def test_base64_aller_retour():
    assert b64_encode("Rocket") == "Um9ja2V0"
    assert b64_decode("Um9ja2V0") == "Rocket"
    assert b64_decode(b64_encode("é à ç")) == "é à ç"


def test_hash_text():
    assert hash_text("hello", "md5") == "5d41402abc4b2a76b9719d911017c592"
    assert hash_text("test") == "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"


def test_hash_text_algo_refuse():
    with pytest.raises(ValueError):
        hash_text("x", "crc32")


def test_identify_hash():
    assert identify_hash("5d41402abc4b2a76b9719d911017c592") == "md5"
    assert identify_hash("A" * 40) == "sha1"
    assert identify_hash(hash_text("x", "sha256")) == "sha256"
    assert identify_hash(hash_text("x", "sha512")) == "sha512"
    assert identify_hash("z" * 32) is None
    assert identify_hash("abc") is None


def test_crack_hash():
    wl = DATA / "wordlist.txt"
    assert crack_hash(hash_text("rocket31", "md5"), wl) == "rocket31"
    assert crack_hash(hash_text("toulouse2026", "sha256").upper(), wl) == "toulouse2026"
    assert crack_hash(hash_text("introuvable", "sha1"), wl) is None


def test_crack_hash_format_inconnu():
    with pytest.raises(ValueError):
        crack_hash("pas-un-hash", DATA / "wordlist.txt")


def test_xor():
    data = b"attaque a l'aube"
    chiffre = xor_bytes(data, b"K3y")
    assert chiffre != data
    assert xor_bytes(chiffre, b"K3y") == data
    assert xor_bytes(b"\x00\x00", b"\x41") == b"AA"
    with pytest.raises(ValueError):
        xor_bytes(b"abc", b"")


def test_caesar():
    assert caesar("abc xyz", 3) == "def abc"
    assert caesar("Hello, World!", 13) == "Uryyb, Jbeyq!"
    assert caesar(caesar("Tactical31", 7), -7) == "Tactical31"
