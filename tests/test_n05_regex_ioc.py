from conftest import DATA
from pysec.n05_regex_ioc import extract_ipv4, extract_emails, extract_urls, extract_hashes, extract_iocs, defang


def rapport():
    return DATA.joinpath("rapport_incident.txt").read_text(encoding="utf-8")


def test_ipv4():
    assert extract_ipv4(rapport()) == ["185.220.101.47", "192.168.10.54", "45.133.1.200"]


def test_ipv4_invalides_ignorees():
    assert extract_ipv4("999.1.1.1 et 10.0.0.256 et 10.0.0.1") == ["10.0.0.1"]


def test_emails():
    assert extract_emails(rapport()) == [
        "compta@exemple-pme.fr", "facturation@secure-paiement-update.com", "soc@exemple-pme.fr"]


def test_urls():
    assert extract_urls(rapport()) == [
        "https://secure-paiement-update.com/login.php?id=4471",
        "http://185.220.101.47/payload/stage2.bin"]


def test_hashes():
    assert extract_hashes(rapport()) == [
        "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
        "5d41402abc4b2a76b9719d911017c592"]


def test_extract_iocs_structure():
    iocs = extract_iocs(rapport())
    assert set(iocs) == {"ips", "emails", "urls", "hashes"}
    assert len(iocs["ips"]) == 3


def test_defang():
    assert defang("http://evil.com/a") == "hxxp://evil[.]com/a"
    assert defang("https://x.y.z") == "hxxps://x[.]y[.]z"
    assert defang("185.220.101.47") == "185[.]220[.]101[.]47"
