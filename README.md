# PySec Toolkit — Python progressif orienté cybersécurité

Objectif : maîtriser les bases de Python **en construisant toi-même** une petite boîte à outils
de sécurité (analyse de logs, IOC, hash, scan, audit HTTP), pour arriver prêt au cours
« Sécurité avec Python ».

Tu ne reçois **pas les solutions** : chaque niveau contient un squelette (`pysec/nXX_*.py`)
avec des signatures, des docstrings et des `TODO`, et des **tests automatiques** (`tests/`)
qui te disent si ton code est correct. Ton but à chaque niveau : passer tous les tests au vert.

---

## 0. Installation (15 min)

```bash
cd pysec-toolkit
python3 -m venv .venv
source .venv/bin/activate          # Windows (ThinkPad) : .venv\Scripts\activate
pip install -r requirements.txt
python progression.py              # tout doit être ⬜ au départ
```

Éditeur conseillé : VS Code + extension Python. Python ≥ 3.10 requis.
Conseil : fais un `git init` et un commit à chaque niveau validé, puis pousse sur ton GitHub.

## Comment travailler un niveau

1. **Lis la leçon du niveau** dans `lecons/` (par ex. `lecons/01_bases.md`) et tape ses exemples dans un terminal Python.
   Fais les mini-exercices d'échauffement à la fin de la leçon.
2. Lis la docstring en haut du fichier `pysec/nXX_*.py` (notions + objectif).
3. Lis le fichier de test correspondant : **les tests sont ta spécification**.
4. Code une fonction à la fois, puis lance uniquement ses tests :
   `python -m pytest tests/test_n01_password.py -v`
   `python -m pytest tests/test_n01_password.py::test_score_court -v`
5. Bloqué plus de 20 min ? Ouvre `INDICES.md` : 3 indices par niveau, du plus léger au plus direct.
6. Niveau validé ? Fais le **défi bonus** ci-dessous avant de passer au suivant.

Règle d'or : pas de copier-coller de solution trouvée en ligne ou générée par une IA.
Tu peux demander une explication de notion, pas le code de la fonction.

---

## La progression

| Niv. | Outil construit | Notions Python | Lien cyber | Durée (leçon + exercice) |
|---|---|---|---|---|
| 1 | Analyseur de mots de passe | variables, str, bool, if/elif, for, fonctions | politique de mots de passe (ANSSI) | 2–3 h |
| 2 | Analyseur de logs SSH | split, listes, dict, compteurs, sorted/lambda, tuples | détection brute force (SOC) | 3–4 h |
| 3 | CLI d'analyse + rapport CSV | fichiers, with, exceptions perso, csv, argparse, codes retour | outillage d'analyste | 2–3 h |
| 4 | Boîte crypto | str vs bytes, base64, hashlib, hexa, XOR, ord/chr | hachage, attaque dictionnaire, CTF | 2–3 h |
| 5 | Extracteur d'IOC | regex (re), \b, groupes, dédoublonnage | threat intel, défanging | 3–4 h |
| 6 | Moteur de détection | classes, @property, héritage, polymorphisme | logique de règles SIEM | 3–4 h |
| 7 | Scanner de ports + bannières | socket, timeouts, threads | reconnaissance réseau | 2–3 h |
| 8 | Audit des en-têtes HTTP | requests, headers, cookies, mock | sécurité web / OWASP | 2–3 h |
| 9 | Projet final `pysec` | intégration, sous-commandes, JSON | outil de portfolio | libre |

Total indicatif : 30 à 40 h, soit 4 à 6 semaines à raison d'une heure par jour.

### Défis bonus (sans tests, pour aller plus loin)

- **N1** : charge une vraie wordlist (`rockyou.txt` de Kali) au lieu de `COMMON_PASSWORDS`, et calcule l'entropie en bits.
- **N2** : récupère le `auth.log` de ta VM Kali ou de ton agent Wazuh et lance ton analyseur dessus.
- **N3** : ajoute une option `--json` et une option `--since "Dec 18 09:00"`.
- **N4** : mesure le nombre de hash/s de `crack_hash` ; compare MD5 et SHA512 ; ajoute un sel (salt).
- **N5** : ajoute les domaines et les CVE (`CVE-2024-12345`) ; exporte les IOC défangés dans un fichier.
- **N6** : ajoute un `TimeWindowDetector` (N échecs en moins de 60 s : utilise `datetime.strptime`).
- **N7** : scanne ta VM Juice Shop / Kali dans ton homelab et compare ton résultat avec `nmap -sT`.
- **N8** : audite ton Juice Shop et un de tes propres sites (TFT, portfolio), puis corrige ce qui manque.

### Niveau 9 — Projet final (libre, pour ton GitHub)

Crée `pysec/cli.py` avec `argparse` et des sous-commandes :

```
python -m pysec.cli password
python -m pysec.cli logs data/auth.log --threshold 10 --json
python -m pysec.cli iocs data/rapport_incident.txt --defang
python -m pysec.cli hash crack <hash> data/wordlist.txt
python -m pysec.cli scan 127.0.0.1 -p 1-1024
python -m pysec.cli http https://mon-site.fr
```

Critères « portfolio » : README avec captures, `--help` propre, gestion d'erreurs sans traceback,
sortie JSON réutilisable (par exemple envoyée à Wazuh ou à n8n), et tes propres tests pour la CLI.

---

## Cadre éthique et légal

Les niveaux 4, 7 et 8 manipulent des techniques offensives. Tu ne les utilises **que** sur :
ta machine (127.0.0.1), ton homelab, tes propres sites ou des plateformes autorisées
(TryHackMe, HackTheBox, Root-Me). Un accès ou un scan non autorisé est un délit
(articles 323-1 et suivants du Code pénal). Les IP des données d'exemple appartiennent
aux plages réservées à la documentation (RFC 5737).

## Ce que tu sauras faire à la fin

Lire et écrire des fichiers, parser du texte (split puis regex), manipuler bytes et encodages,
structurer du code en fonctions, modules et classes, gérer les erreurs, écrire une CLI,
utiliser socket et requests, tester ton code avec pytest. C'est le socle attendu
pour le scripting SOC, l'automatisation et les outils offensifs de base.
