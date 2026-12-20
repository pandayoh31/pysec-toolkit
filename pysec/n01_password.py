"""NIVEAU 1 — Analyseur de mots de passe
Notions : variables, types (str, int, bool), conditions, boucles, fonctions, any().

Lance les tests :  python -m pytest tests/test_n01_password.py -v
"""

# Mots de passe courants (en minuscules). Plus tard tu chargeras rockyou.txt...
COMMON_PASSWORDS = {"123456", "password", "azerty", "qwerty", "motdepasse",
                    "admin", "letmein", "111111", "iloveyou", "soleil"}

# Caractères considérés comme "spéciaux"
SPECIALS = "!@#$%^&*()-_=+[]{};:,.?/\\|~`'\"<>"


def char_classes(pwd: str) -> dict:
    """Indique quelles classes de caractères sont présentes dans pwd.

    Retourne un dict avec 4 clés booléennes :
        {"lower": ..., "upper": ..., "digit": ..., "special": ...}

    Exemple : char_classes("aB3!") -> les 4 à True
    """
    return {
            "lower": any(c.islower() for c in pwd),
            "upper": any(c.isupper() for c in pwd),
            "digit": any(c.isdigit() for c in pwd),
            "special": any(c in SPECIALS for c in pwd),
        }

def score_password(pwd: str) -> int:
    """Calcule un score de 0 à 6 :
        +1 si longueur >= 8
        +1 si longueur >= 12
        +1 par classe de caractères présente (4 classes max)
    """
    # TODO : réutilise char_classes(). Astuce : True vaut 1 en Python.
    number_of_classes = sum(char_classes(pwd).values())
    score = number_of_classes
    if len(pwd) >= 8:
        score += 1
    if len(pwd) >= 12:
        score += 1
    
    return score

def rate_password(pwd: str) -> str:
    """Retourne "faible", "moyen" ou "fort".

    Règles :
        - si pwd (en minuscules) est dans COMMON_PASSWORDS -> "faible", quel que soit le score
        - score <= 2 -> "faible"
        - score 3 ou 4 -> "moyen"
        - score >= 5 -> "fort"
    """
    if pwd.lower() in COMMON_PASSWORDS:
        return "faible"
    score = score_password(pwd)
    if score <= 2:
        return "faible"
    elif score == 3 or score == 4:
        return "moyen"
    else:
        return "fort"


if __name__ == "__main__":
    # Petit mode interactif une fois que les tests passent
    import getpass
    pwd = getpass.getpass("Mot de passe à tester : ")
    print(rate_password(pwd), "-", score_password(pwd), "/ 6")
