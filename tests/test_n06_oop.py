import pytest
from conftest import DATA
from pysec.n06_oop import Alert, Detector, BruteForceDetector, UserEnumDetector


def lines():
    return DATA.joinpath("auth.log").read_text().splitlines()


def test_alert_severite():
    assert Alert("1.1.1.1", 5).severity == "moyenne"
    assert Alert("1.1.1.1", 10).severity == "haute"
    assert Alert("1.1.1.1", 20).severity == "critique"


def test_alert_str_et_dict():
    a = Alert("203.0.113.66", 23)
    assert str(a) == "[CRITIQUE] bruteforce 203.0.113.66 (23)"
    assert a.to_dict() == {"ip": "203.0.113.66", "count": 23, "kind": "bruteforce", "severity": "critique"}
    assert a == Alert("203.0.113.66", 23)


def test_detector_abstrait():
    with pytest.raises(NotImplementedError):
        Detector().feed("x")


def test_bruteforce_detector():
    d = BruteForceDetector(threshold=5)
    alerts = d.feed_all(lines())
    assert [(a.ip, a.count, a.severity) for a in alerts] == [
        ("203.0.113.66", 23, "critique"), ("198.51.100.23", 12, "haute")]
    assert d.lines_seen == len(lines())


def test_user_enum_detector():
    d = UserEnumDetector(threshold=3)
    alerts = d.feed_all(lines())
    assert [(a.ip, a.count, a.kind) for a in alerts] == [("198.51.100.23", 6, "user_enum")]


def test_polymorphisme():
    detecteurs = [BruteForceDetector(), UserEnumDetector()]
    toutes = []
    for d in detecteurs:
        assert isinstance(d, Detector)
        toutes += d.feed_all(lines())
    assert {a.kind for a in toutes} == {"bruteforce", "user_enum"}
