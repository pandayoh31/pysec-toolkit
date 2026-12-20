import socket
import threading
import pytest
from pysec.n07_network import parse_ports, is_port_open, grab_banner, scan

BANNER = b"SSH-2.0-PySecLab_1.0\r\n"


@pytest.fixture
def serveur():
    """Faux service TCP sur 127.0.0.1 qui envoie une bannière (ton propre lab)."""
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 0))
    s.listen()
    stop = threading.Event()

    def boucle():
        s.settimeout(0.2)
        while not stop.is_set():
            try:
                c, _ = s.accept()
                c.sendall(BANNER)
                c.close()
            except OSError:
                pass

    t = threading.Thread(target=boucle, daemon=True)
    t.start()
    yield s.getsockname()[1]
    stop.set()
    t.join()
    s.close()


def port_ferme():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def test_parse_ports():
    assert parse_ports("22") == [22]
    assert parse_ports("80,22,443") == [22, 80, 443]
    assert parse_ports("8000-8003,22,8001") == [22, 8000, 8001, 8002, 8003]


@pytest.mark.parametrize("spec", ["0", "70000", "abc", "90-80", ""])
def test_parse_ports_invalide(spec):
    with pytest.raises(ValueError):
        parse_ports(spec)


def test_is_port_open(serveur):
    assert is_port_open("127.0.0.1", serveur) is True
    assert is_port_open("127.0.0.1", port_ferme()) is False


def test_grab_banner(serveur):
    assert grab_banner("127.0.0.1", serveur) == "SSH-2.0-PySecLab_1.0"
    assert grab_banner("127.0.0.1", port_ferme()) is None


def test_scan(serveur):
    ferme = port_ferme()
    assert scan("127.0.0.1", [ferme, serveur]) == [serveur]
