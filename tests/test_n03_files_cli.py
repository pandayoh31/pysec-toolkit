import csv
import pytest
from conftest import DATA
from pysec.n03_files_cli import LogFileError, read_lines, write_report, main


def test_read_lines(tmp_path):
    f = tmp_path / "x.log"
    f.write_text("ligne 1\n\n   \nligne 2\n")
    assert read_lines(f) == ["ligne 1", "ligne 2"]


def test_read_lines_fichier_absent(tmp_path):
    with pytest.raises(LogFileError):
        read_lines(tmp_path / "absent.log")


def test_write_report(tmp_path):
    out = tmp_path / "r.csv"
    write_report(out, {"1.1.1.1": 3, "2.2.2.2": 10, "0.0.0.9": 3})
    rows = list(csv.reader(out.open()))
    assert rows == [["ip", "failures"], ["2.2.2.2", "10"], ["0.0.0.9", "3"], ["1.1.1.1", "3"]]


def test_main_ok(capsys):
    assert main([str(DATA / "auth.log")]) == 0
    out = capsys.readouterr().out.strip().splitlines()
    assert out == ["203.0.113.66 23", "198.51.100.23 12"]


def test_main_threshold_et_output(tmp_path, capsys):
    out = tmp_path / "r.csv"
    assert main([str(DATA / "auth.log"), "--threshold", "20", "--output", str(out)]) == 0
    assert capsys.readouterr().out.strip() == "203.0.113.66 23"
    assert list(csv.reader(out.open())) == [["ip", "failures"], ["203.0.113.66", "23"]]


def test_main_fichier_absent(capsys):
    assert main(["/nexiste/pas.log"]) == 1
    assert "Erreur" in capsys.readouterr().err
