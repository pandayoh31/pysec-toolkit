from conftest import DATA
from pysec.n02_logs import parse_line, count_failures, detect_bruteforce, top_users

FAILED = "Dec 18 08:01:02 srv sshd[1234]: Failed password for root from 203.0.113.66 port 4242 ssh2"
INVALID = "Dec 18 08:01:03 srv sshd[1235]: Failed password for invalid user admin from 198.51.100.23 port 4243 ssh2"
OK = "Dec 18 08:01:04 srv sshd[1236]: Accepted password for yohan from 192.168.1.20 port 51234 ssh2"
OTHER = "Dec 18 08:01:05 srv sshd[1237]: Connection closed by 10.0.0.5 port 50022"


def lines():
    return DATA.joinpath("auth.log").read_text().splitlines()


def test_parse_failed():
    assert parse_line(FAILED) == {"status": "failed", "user": "root", "ip": "203.0.113.66"}


def test_parse_invalid_user():
    assert parse_line(INVALID) == {"status": "failed", "user": "admin", "ip": "198.51.100.23"}


def test_parse_accepted():
    assert parse_line(OK) == {"status": "accepted", "user": "yohan", "ip": "192.168.1.20"}


def test_parse_ligne_ignoree():
    assert parse_line(OTHER) is None
    assert parse_line("") is None


def test_count_failures_mini():
    assert count_failures([FAILED, FAILED, INVALID, OK, OTHER]) == {"203.0.113.66": 2, "198.51.100.23": 1}


def test_count_failures_fichier():
    c = count_failures(lines())
    assert c["203.0.113.66"] == 23
    assert c["198.51.100.23"] == 12
    assert c["192.168.1.20"] == 3
    assert "10.0.0.5" not in c


def test_detect_bruteforce():
    assert detect_bruteforce(lines()) == ["198.51.100.23", "203.0.113.66"]
    assert detect_bruteforce(lines(), threshold=20) == ["203.0.113.66"]
    assert detect_bruteforce(lines(), threshold=100) == []


def test_top_users():
    assert top_users(lines()) == [("root", 29), ("deploy", 4), ("yohan", 3)]
    assert top_users(lines(), n=1) == [("root", 29)]
