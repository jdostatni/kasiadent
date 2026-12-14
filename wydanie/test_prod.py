"""Statyczne testy projektu wdrożenia produkcyjnego (próba działania: prod/test-wdroz-prod.sh)."""
import re
import unittest
from pathlib import Path

PROD = Path(__file__).parent / "prod"


def kod(nazwa):
    return "\n".join(w for w in (PROD / nazwa).read_text(encoding="utf-8").splitlines() if not w.lstrip().startswith("#"))


class ProjektProdukcji(unittest.TestCase):
    def test_bez_polaczenia_z_serwerem(self):   # prawdziwe wdrożenie wymaga osobnej zgody i osobnego PR
        for n in ("wdroz-prod.sh", "prod-serwer.sh"):
            self.assertIsNone(re.search(r"\b(ssh|scp|sftp|rsync|ftp)\b", kod(n)), n)
        self.assertIn('[ -n "${KD_PROD_LOKALNIE:-}" ] ||', kod("wdroz-prod.sh"))

    def test_nic_nie_jest_usuwane(self):
        for n in ("wdroz-prod.sh", "prod-serwer.sh"):
            self.assertIsNone(re.search(r"\brm\b|\brmdir\b|--force|\bunlink\b|find [^|]*-delete", kod(n)), n)

    def test_wymagana_suma_zatwierdzonego_manifestu(self):
        self.assertIn('sha256sum "$W/manifest.sha256"', kod("wdroz-prod.sh"))

    def test_kontrola_po_wdrozeniu_tylko_czyta(self):
        t = (PROD / "kontrola-prod.py").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r'\.request\("(\w+)"', t), ["GET"])

    def test_blokada_trybu_w_obu_czesciach(self):
        for n in ("wdroz-prod.sh", "prod-serwer.sh"):
            self.assertIn("bledy_wykluczenia", kod(n), n)


if __name__ == "__main__":
    unittest.main()
