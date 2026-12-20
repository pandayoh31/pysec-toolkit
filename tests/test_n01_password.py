from pysec.n01_password import char_classes, score_password, rate_password


def test_char_classes_vide():
    assert char_classes("") == {"lower": False, "upper": False, "digit": False, "special": False}


def test_char_classes_complet():
    assert char_classes("aB3!") == {"lower": True, "upper": True, "digit": True, "special": True}


def test_char_classes_partiel():
    assert char_classes("rocket31") == {"lower": True, "upper": False, "digit": True, "special": False}


def test_score_court():
    assert score_password("abc") == 1


def test_score_8_caracteres():
    assert score_password("abcdefgh") == 2


def test_score_max():
    assert score_password("Rocket31!Toulouse") == 6


def test_rate_faible():
    assert rate_password("abc") == "faible"


def test_rate_moyen():
    assert rate_password("Rocket31") == "moyen"


def test_rate_fort():
    assert rate_password("Rocket31!Toulouse") == "fort"


def test_rate_mot_de_passe_courant_toujours_faible():
    assert rate_password("Azerty") == "faible"
    assert rate_password("PASSWORD") == "faible"
