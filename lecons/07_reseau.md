# Leçon 7 — Réseau : sockets, timeouts et concurrence

> À lire avant `pysec/n07_network.py`.
> ⚠️ Cible autorisée uniquement : 127.0.0.1, ton homelab, ou une machine de lab THM/HTB.

## 1. Rappel : TCP et le « three-way handshake »

Une connexion TCP s'établit en trois temps : `SYN` → `SYN/ACK` → `ACK`.
- Port **ouvert** : un service écoute, la poignée de main aboutit.
- Port **fermé** : la machine répond `RST`, d'où une erreur « connection refused » immédiate.
- Port **filtré** : un pare-feu jette le paquet, aucune réponse. Sans **timeout**, on attendrait très longtemps.

Un scan « connect » (`nmap -sT`) fait la poignée de main complète. C'est ce que tu vas coder.

## 2. Le module socket

Un socket est une extrémité de communication réseau.

```python
import socket

# Côté serveur (ton propre service de test sur la boucle locale)
serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   # IPv4 + TCP
serveur.bind(("127.0.0.1", 0))          # port 0 = le système en choisit un libre
serveur.listen()
port = serveur.getsockname()[1]
print("serveur sur le port", port)

# Côté client
client = socket.create_connection(("127.0.0.1", port), timeout=1)
conn, adresse = serveur.accept()        # le serveur accepte la connexion
conn.sendall(b"Bienvenue\r\n")          # on envoie des BYTES
print(client.recv(1024))                # on reçoit des BYTES (max 1024 octets)

for s in (client, conn, serveur):
    s.close()
```

- `socket.create_connection((hote, port), timeout=...)` : la façon simple de se connecter en client.
- `send`/`recv` manipulent des **bytes** : pense à `.decode()` (leçon 4). `errors="replace"` évite un plantage sur des octets non UTF-8.
- Un socket s'utilise avec `with` : il est fermé automatiquement.

## 3. Les timeouts et les erreurs réseau

```python
import socket
try:
    with socket.create_connection(("127.0.0.1", 1), timeout=0.5) as s:
        print("connecté")
except ConnectionRefusedError:
    print("refusé : port fermé")
except socket.timeout:
    print("pas de réponse : filtré ?")
except OSError as e:
    print("autre erreur réseau :", e)
```

`ConnectionRefusedError`, `TimeoutError` (dont `socket.timeout` est un alias) et les erreurs de résolution DNS héritent toutes d'**`OSError`**.
Pour un scanner, attraper `OSError` suffit à dire « pas ouvert ».

Le timeout s'applique aussi à `recv` : un service qui n'envoie aucune bannière (HTTP attend que le client parle en premier) déclenchera un timeout,
qu'il faut gérer comme « pas de bannière ».

## 4. Le banner grabbing

Beaucoup de services s'annoncent dès la connexion : `SSH-2.0-OpenSSH_9.6`, `220 ProFTPD`, `+OK POP3`.
Lire les premiers octets révèle souvent logiciel et version, donc des CVE potentielles. `.strip()` retire le `\r\n` final.

## 5. Analyser une spécification de ports

`"22,80,8000-8002"` est le format qu'on tape dans `nmap -p`. Pour le transformer en liste :
découpe sur `,`, puis pour chaque morceau regarde s'il contient `-`.

Rappels utiles :

```python
print(list(range(5, 8)))        # [5, 6, 7] : la borne de fin est EXCLUE
a, b = "10-12".split("-")       # déballage
print(int(a), int(b))
s = {3, 1, 3}
s.update([5, 6])                # un set dédoublonne tout seul
print(sorted(s))
```

`int("abc")` lève déjà `ValueError` : tu n'as rien à faire de spécial pour ce cas. Pense en revanche aux autres cas invalides.

## 6. Pourquoi paralléliser

Scanner 1 024 ports filtrés un par un avec 0,5 s de timeout : 512 secondes. Le programme passe son temps à **attendre** le réseau.
Pendant ce temps, rien n'empêche de lancer d'autres tentatives. Les **threads** sont faits pour ce type de travail limité par les entrées/sorties.

```python
import time
from concurrent.futures import ThreadPoolExecutor

def tache(n):
    time.sleep(0.2)                     # simule une attente réseau
    return n, n * n

debut = time.perf_counter()
with ThreadPoolExecutor(max_workers=10) as ex:
    resultats = list(ex.map(tache, range(10)))
print(resultats)
print(f"{time.perf_counter() - debut:.2f} s")   # ~0.2 s au lieu de 2 s
```

- `ex.map(fonction, iterable)` applique la fonction à chaque élément en parallèle et renvoie les résultats **dans l'ordre**.
- Si ta fonction a plusieurs paramètres, enveloppe-la : `ex.map(lambda p: verifier(hote, p), ports)`.
- Renvoyer un tuple `(entree, resultat)` permet de savoir à quelle entrée correspond chaque résultat.
- Trop de threads saturent la machine ou la cible : 50 à 200 est raisonnable.

> Pour des milliers de connexions, on passe ensuite à `asyncio`. Les threads suffisent largement ici.

## Pièges fréquents

- Pas de timeout : le scan reste bloqué sur un port filtré.
- Envoyer un `str` sur un socket au lieu de bytes.
- Oublier de fermer les sockets (sans `with`) : fuite de descripteurs pendant un gros scan.
- Plages inversées (`"90-80"`) ou ports hors de 1 à 65535 acceptés sans erreur.

## Mini-exercices d'échauffement

1. Lance `python3 -m http.server 8000` dans un terminal, puis connecte-toi en Python sur `127.0.0.1:8000` et envoie `b"GET / HTTP/1.0\r\n\r\n"`. Affiche la réponse.
2. Mesure le temps d'une connexion vers un port fermé de 127.0.0.1.
3. Avec `ThreadPoolExecutor`, exécute 20 fois une fonction qui dort 0,1 s et mesure la durée totale.

## Lien cyber

La reconnaissance (MITRE ATT&CK T1046, *Network Service Discovery*) est la première étape d'un pentest. Côté défense,
savoir à quoi ressemble un scan aide à le détecter : beaucoup de connexions courtes d'une même source vers de nombreux ports.
C'est d'ailleurs une bonne règle à écrire pour ton Wazuh.

➡️ Tu peux attaquer le niveau 7.
