# Indices — à n'ouvrir qu'après 20 min de blocage

Lis un seul indice à la fois. Les indices 🟢 orientent, 🟡 précisent, 🔴 donnent presque la méthode.

## Niveau 1 — Mots de passe
- 🟢 `any()` prend un itérable de booléens : `any(<condition> for c in pwd)`.
- 🟡 `True + True == 2`. `sum(dict.values())` additionne des booléens.
- 🔴 Dans `rate_password`, teste d'abord la liste des mots courants (avec `.lower()`) et retourne tout de suite ; calcule le score seulement ensuite.

## Niveau 2 — Logs SSH
- 🟢 Affiche `line.split()` dans un terminal Python (`python -i`) pour visualiser les positions.
- 🟡 `liste.index("from")` donne la position du mot ; l'élément suivant est à `+ 1`.
- 🔴 Compteur : `c[ip] = c.get(ip, 0) + 1`. Pour le tri, `sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))`.

## Niveau 3 — Fichiers & CLI
- 🟢 `l.strip()` est une chaîne vide (donc « fausse ») pour une ligne blanche.
- 🟡 `raise LogFileError(...)` dans un `except FileNotFoundError:`. Dans `main`, attrape `LogFileError`, puis `print(..., file=sys.stderr)` et `return 1`.
- 🔴 `parse_args(argv)` : passer `argv` (et pas rien) est ce qui permet aux tests d'appeler `main([...])`.

## Niveau 4 — Crypto
- 🟢 Base64 travaille sur des **bytes** : `.encode()` avant, `.decode()` après.
- 🟡 Pour tester si c'est de l'hexa : `all(c in "0123456789abcdef" for c in h.lower())`. Un dict `{32: "md5", ...}.get(len(h))` évite une cascade de `if`.
- 🔴 XOR : `bytes(b ^ key[i % len(key)] for i, b in enumerate(data))`. César : `(ord(c) - ord("a") + shift) % 26 + ord("a")`.

## Niveau 5 — Regex & IOC
- 🟢 Un octet valide de 0 à 255 se découpe en cas : `25[0-5]`, `2[0-4]\d`, `1\d\d`, `[1-9]?\d`.
- 🟡 Utilise des groupes **non capturants** `(?:...)`, sinon `findall` te renvoie les groupes au lieu du match complet. Encadre l'IP avec `\b`.
- 🔴 Hash : mets la plus longue alternative en premier, `[a-fA-F0-9]{64}|...{40}|...{32}`, entourée de `\b`. Dédoublonnage ordonné : `list(dict.fromkeys(liste))`.

## Niveau 6 — POO
- 🟢 `@property` au-dessus de `def severity(self):` permet d'écrire `alert.severity` sans parenthèses.
- 🟡 Dans une classe fille : `super().__init__(threshold)` puis tes propres attributs.
- 🔴 `UserEnumDetector` : `self.users.setdefault(ip, set()).add(user)`, puis `len(...)` comme count.

## Niveau 7 — Réseau
- 🟢 `socket.create_connection((host, port), timeout=...)` s'utilise avec `with`.
- 🟡 Connexion refusée et timeout héritent tous les deux de `OSError`.
- 🔴 `with ThreadPoolExecutor(max_workers=workers) as ex: résultats = ex.map(fonction, ports)` (la fonction peut renvoyer un tuple `(port, ouvert)`).

## Niveau 8 — HTTP
- 🟢 Construis un `set` des noms d'en-têtes en minuscules, puis compare.
- 🟡 Cookie : `split(";")`, ignore le 1er morceau (`nom=valeur`), et pour chaque attribut garde ce qui précède un éventuel `=`.
- 🔴 `requests.get(url, timeout=timeout)` ; `r.url` est l'URL finale (après redirections).
