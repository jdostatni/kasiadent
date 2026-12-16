"""Statyczne testy projektu wdrożenia produkcyjnego (próba działania: prod/test-wdroz-prod.sh)."""
import re
import unittest
from pathlib import Path

PROD = Path(__file__).parent / "prod"


def kod(nazwa):
    return "\n".join(w for w in (PROD / nazwa).read_text(encoding="utf-8").splitlines() if not w.lstrip().startswith("#"))


class ProjektProdukcji(unittest.TestCase):
    def test_polaczenie_domyslnie_zablokowane(self):   # odblokowanie = świadoma zmiana: zgoda w pliku i wpis w rejestrze decyzji
        wiersze = (PROD / "autoryzacja.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual([w for w in wiersze if w.strip() and not w.lstrip().startswith("#")], [])
        t = kod("wdroz-prod.sh")
        self.assertIn("zgody autoryzacja.txt ../../docs/DECISIONS.md", t)
        self.assertEqual(t.count("ssh.exe"), 1)
        self.assertLess(t.index("ZABLOKOWANE"), t.index("ssh.exe"))
        self.assertIsNone(re.search(r"\b(scp|sftp|rsync|ftp)\b", t))
        self.assertIsNone(re.search(r"\b(ssh|scp|sftp|rsync|ftp)\b", kod("prod-serwer.sh")))

    def test_bez_kluczy_i_hasel_w_repozytorium(self):
        for n in ("wdroz-prod.sh", "prod-serwer.sh", "ustaw-konfiguracje.php", "konfiguracja-prod.wzor.php"):
            self.assertIsNone(re.search(r"BEGIN [A-Z ]*PRIVATE KEY|id_rsa|id_ed25519|sshpass|ssh -i |IdentityFile", kod(n)), n)
        self.assertIn("'haslo' => __HASLO__", kod("konfiguracja-prod.wzor.php"))
        self.assertIn("IFS= read -rsp", kod("wdroz-prod.sh"))

    def test_publikacja_i_haslo_tylko_z_terminala_wlasciciela(self):
        # hasło, publikacja, wycofanie i próbna wysyłka – tylko człowiek w terminalu
        self.assertEqual(kod("wdroz-prod.sh").count("    terminal_wlasciciela\n"), 4)
        for n in ("sesja-publikacja.sh", "sesja-proba-poczty.sh"):
            self.assertIn("[ -t 0 ]", kod(n))

    def test_nic_nie_jest_usuwane(self):
        for n in ("wdroz-prod.sh", "prod-serwer.sh", "ustaw-konfiguracje.php"):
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
