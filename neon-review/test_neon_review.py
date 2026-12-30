"""Tests mit nachgebautem agy, ohne Netz und Kontingent: python -m unittest test_neon_review"""

import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import neon_angriff as na
import neon_review as nr

STUB = r'''
import json, sys, time
from pathlib import Path
hier = Path(__file__).parent
plan = json.loads((hier / "plan.json").read_text("utf-8"))
cwd = Path.cwd()
dateien = {p.relative_to(cwd).as_posix(): p.read_bytes().decode("utf-8", "replace")
           for p in cwd.rglob("*") if p.is_file()}
einst = json.loads(Path(sys.argv[sys.argv.index("--settings") + 1]).read_text("utf-8"))
(hier / "aufruf.json").write_text(json.dumps(
    {"argv": sys.argv[1:], "cwd": str(cwd), "dateien": dateien, "einstellungen": einst}), "utf-8")
(cwd / "a.txt").write_text("vom Reviewer ueberschrieben", "utf-8")
time.sleep(plan["schlaf"])
sys.stderr.write(plan["stderr"])
sys.stdout.write(plan["stdout"].replace("KOPIE", cwd.as_uri()))
sys.exit(plan["exit"])
'''


def ok(text="Bericht ✓", schluss=nr.SCHLUSS):
    return json.dumps({"status": "SUCCESS", "response": f"{text}\n{schluss}"})


class NeonReview(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name).resolve()
        self.repo = self.tmp / "mein repo"
        self.repo.mkdir()
        (self.tmp / "stub.py").write_text(STUB, "utf-8")
        (self.tmp / "briefing.md").write_text("Kriterium {eins}: läuft", "utf-8")
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.schreibe("a.txt", "alt\n")
        self.schreibe("b.txt", "alt\n")
        self.schreibe(".gitignore", "ignoriert.txt\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "start")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              capture_output=True).stdout.decode("utf-8")

    def schreibe(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, "utf-8", newline="")

    def lauf(self, *args, **kw):
        return self.starte(nr.main, "--repo", str(self.repo), "--briefing", str(self.tmp / "briefing.md"), *args, **kw)

    def angriff(self, *args, **kw):
        self.schreibe("../kopf.md", "Kernaufgabe: {x} pflegen")
        self.schreibe("../spec.md", "A1: Export\n")
        return self.starte(na.main, "--kopf", str(self.tmp / "kopf.md"), "--umfang", "A1 (1 Anforderung)",
                           "--repo", str(self.repo), *args, str(self.tmp / "spec.md"), **kw)

    def starte(self, main, *args, stdout=None, stderr="", exit=0, schlaf=0, agy=None):
        (self.tmp / "aufruf.json").unlink(missing_ok=True)
        (self.tmp / "plan.json").write_text(json.dumps(
            {"stdout": ok() if stdout is None else stdout, "stderr": stderr, "exit": exit, "schlaf": schlaf}), "utf-8")
        agy = agy or mock.Mock(return_value=[sys.executable, str(self.tmp / "stub.py")])
        aus, err = io.StringIO(), io.StringIO()
        with mock.patch.object(nr, "finde_agy", agy), \
                contextlib.redirect_stdout(aus), contextlib.redirect_stderr(err):
            code = main(args)
        p = self.tmp / "aufruf.json"
        self.aufruf = json.loads(p.read_text("utf-8")) if p.exists() else None
        return code, aus.getvalue(), err.getvalue()

    def zustand(self):
        return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in self.repo.rglob("*") if p.is_file()}

    def diff(self):
        return self.aufruf["dateien"]["_neon_review/diff.patch"]

    def test_uncommittetes_und_neue_dateien_gehen_mit_ignorierte_nicht(self):
        self.schreibe("a.txt", "neu\n")
        self.schreibe("unter ordner/größe.txt", "frisch\n")
        self.schreibe("ignoriert.txt", "privat\n")
        code, aus, _ = self.lauf()
        self.assertEqual(code, 0)
        self.assertIn("Bericht ✓", aus)
        self.assertIn("Geänderte Dateien: 2\n", aus)
        self.assertIn("+neu", self.diff())
        self.assertIn("+frisch", self.diff())
        d = self.aufruf["dateien"]
        self.assertEqual(d["a.txt"], "neu\n")
        self.assertEqual(d["unter ordner/größe.txt"], "frisch\n")
        self.assertIn("unter ordner/größe.txt", d["_neon_review/dateien.txt"])
        self.assertNotIn("ignoriert.txt", d)
        self.assertIn("Kriterium {eins}: läuft", d["_neon_review/AUFTRAG.md"])

    def test_repo_bleibt_unveraendert_und_kopie_verschwindet(self):
        self.schreibe("a.txt", "neu\n")
        self.schreibe("b.txt", "gestaged\n")
        self.git("add", "b.txt")
        self.schreibe("c.txt", "frisch\n")

        # Diese drei schreiben ohne Gegenmaßnahme trotz eigenem Index ins Repo.
        self.git("config", "core.splitIndex", "true")
        self.git("config", "core.fsmonitor", "touch .git/fsmonitor-spur; true")
        self.git("config", "filter.lfs.clean", "touch .git/lfs-spur; cat")
        self.schreibe(".gitattributes", "*.bin filter=lfs\n")
        self.schreibe("bild.bin", "x\n")
        self.schreibe(".git/hooks/post-index-change", "#!/bin/sh\ntouch .git/hook-spur\n")

        vorher = self.zustand()
        for args in ((), ("a.txt", "bild.bin")):
            self.assertEqual(self.lauf(*args)[0], 0)
            self.assertEqual(self.zustand(), vorher)
        self.assertFalse(Path(self.aufruf["cwd"]).exists())

    def test_geheimnisse_bleiben_hier(self):
        self.schreibe("app/.env", "TOKEN=alt\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "env")
        self.schreibe("app/.env", "TOKEN=streng\n")
        self.schreibe("Server.PEM", "streng\n")
        self.schreibe("a.txt", "neu\n")
        code, aus, _ = self.lauf()
        self.assertEqual(code, 0)
        self.assertNotIn("streng", json.dumps(self.aufruf["dateien"]))
        self.assertNotIn("TOKEN", json.dumps(self.aufruf["dateien"]))
        self.assertIn("Nicht mitgeschickt: Server.PEM, app/.env", aus)

    def test_uebliche_namen_von_geheimnisdateien(self):
        namen = [".env.local", "prod.env", ".env/x.txt", ".envrc", ".npmrc", ".netrc", ".dev.vars", "id_ecdsa",
                 ".aws/credentials", "credentials.yml", "credentials-prod.json", "secrets.json", "secrets.yaml",
                 "gcp-service-account.json", "x.jks", "x.keystore", "x.kdbx", "x.tfstate", "prod.tfvars"]
        for name in namen:
            self.schreibe(name, "streng\n")
        self.schreibe("secrets.py", "code\n")
        self.assertEqual(self.lauf()[0], 0)
        self.assertNotIn("streng", json.dumps(self.aufruf["dateien"]))
        self.assertIn("secrets.py", self.aufruf["dateien"])

    def test_symlink_fuehrt_nicht_aus_der_kopie_hinaus(self):
        (self.tmp / "draussen.txt").write_text("streng", "utf-8")
        try:
            (self.repo / "link.txt").symlink_to(self.tmp / "draussen.txt")
        except OSError:
            self.skipTest("Symlinks sind auf diesem Rechner nicht erlaubt")
        self.git("config", "core.symlinks", "true")
        self.assertEqual(self.lauf()[0], 0)
        self.assertNotIn("streng", json.dumps(self.aufruf["dateien"]))
        self.assertIn("draussen.txt", self.aufruf["dateien"]["link.txt"])

    def test_nur_geheimnis_geaendert_nennt_den_grund(self):
        self.schreibe(".env", "streng\n")
        code, _, err = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("nicht mitgeschickt würden: .env", err)

    def test_eingebettetes_repo_wird_genannt(self):
        self.schreibe("a.txt", "neu\n")
        subprocess.run(["git", "clone", "-q", str(self.repo), str(self.repo / "innen")], check=True)
        for args in ((), ("innen", "a.txt")):
            self.assertIn("innen (eigenes Repo)", self.lauf(*args)[1])
            self.assertNotIn("innen\n", self.aufruf["dateien"]["_neon_review/dateien.txt"])

    def test_pfade_blenden_fremde_aenderungen_aus(self):
        self.schreibe("a.txt", "meins\n")
        self.schreibe("b.txt", "fremd\n")
        self.schreibe("fremd.txt", "fremd\n")
        self.git("add", "b.txt", "fremd.txt")
        self.assertEqual(self.lauf("a.txt")[0], 0)
        self.assertIn("+meins", self.diff())
        self.assertNotIn("fremd", self.diff())
        self.assertEqual(self.aufruf["dateien"]["b.txt"], "alt\n")
        self.assertNotIn("fremd.txt", self.aufruf["dateien"])

    def test_pfad_mit_klammern_gilt_woertlich(self):
        self.schreibe("app/[id]/p.tsx", "meins\n")
        self.schreibe("app/i/p.tsx", "fremd\n")
        self.assertIn("Geänderte Dateien: 1", self.lauf("app/[id]/p.tsx")[1])
        self.assertIn("+meins", self.diff())

    def test_loeschung_und_umbenennung_ohne_pfadangabe(self):
        self.schreibe("b.txt", "anderer Inhalt\n")
        self.git("commit", "-q", "-am", "b")
        (self.repo / "a.txt").unlink()
        self.git("mv", "b.txt", "c.txt")
        self.assertEqual(self.lauf()[0], 0)
        self.assertIn("deleted file", self.diff())
        self.assertIn("rename from b.txt", self.diff())
        # a.txt legt der nachgebaute agy erst nach seiner Bestandsaufnahme an.
        self.assertFalse({"a.txt", "b.txt"} & set(self.aufruf["dateien"]))

    def test_nur_gestagte_aenderungen(self):
        self.schreibe("lokal.json", "privat\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "lokal")
        self.git("rm", "-q", "--cached", "lokal.json")
        self.schreibe(".gitignore", "ignoriert.txt\nlokal.json\ndist/\n")
        self.schreibe("dist/app.js", "gebaut\n")
        self.git("add", "-f", "dist/app.js")
        self.git("update-index", "--chmod=+x", "b.txt")
        self.schreibe("fremd.txt", "fremd\n")
        self.git("add", "fremd.txt")
        for pfade in (["lokal.json", ".gitignore", "dist", "b.txt"], ["lokal.json", "lokal.json", "b.txt", "dist"], []):
            with self.subTest(pfade):
                self.assertEqual(self.lauf(*pfade)[0], 0)
                self.assertNotIn("lokal.json", self.aufruf["dateien"])
                self.assertEqual(self.aufruf["dateien"]["dist/app.js"], "gebaut\n")
                for zeile in ("-privat", "+gebaut", "new mode 100755"):
                    self.assertIn(zeile, self.diff())
                self.assertEqual("fremd" in self.diff(), not pfade)

    def test_umbenennung_nur_in_der_schreibweise(self):
        self.git("mv", "b.txt", "B.txt")
        self.assertEqual(self.lauf("b.txt", "B.txt")[0], 0)
        self.assertIn("rename to B.txt", self.diff())

    def test_pfadformen(self):
        self.schreibe("app/x.py", "meins\n")
        self.schreibe("b.txt", "fremd\n")
        for pfad in ("app/x.py", "./app/x.py", "app", str(self.repo / "app" / "x.py"), str(Path("app/x.py"))):
            with self.subTest(pfad):
                self.assertIn("Geänderte Dateien: 1\n", self.lauf(pfad)[1])
        for pfad in ("", "../draussen.txt"):
            with self.subTest(pfad):
                self.assertEqual(self.lauf(pfad)[0], 1)

    def test_git_fehler_werden_gemeldet(self):
        self.schreibe("a.txt", "neu\n")
        code, _, err = self.lauf("--base", "gibt-es-nicht")
        self.assertEqual(code, 1)
        self.assertIn("gibt-es-nicht", err)
        self.assertEqual(self.lauf("--repo", str(self.tmp))[0], 1)

    def test_unbekannter_pfad_bricht_ab(self):
        self.schreibe("a.txt", "neu\n")
        code, _, err = self.lauf("a.txt", "tippfehler.txt")
        self.assertEqual(code, 1)
        self.assertIn("tippfehler.txt", err)

    def test_base_mit_auf_dem_branch_geloeschter_datei(self):
        self.git("checkout", "-q", "-b", "feature")
        self.git("mv", "b.txt", "c.txt")
        self.git("commit", "-q", "-m", "umbenannt")
        self.schreibe("d.txt", "fremd, committet\n")
        self.git("add", "d.txt")
        self.git("commit", "-q", "-m", "fremd")
        self.schreibe("a.txt", "fremd\n")
        self.assertEqual(self.lauf("--base", "main", "b.txt", "c.txt")[0], 0)
        self.assertIn("rename from b.txt", self.diff())
        self.assertNotIn("fremd", self.diff())

    def test_gestagte_umbenennung_mit_pfadangabe(self):
        self.git("mv", "b.txt", "c.txt")
        self.schreibe("a.txt", "fremd\n")
        self.assertEqual(self.lauf("b.txt", "c.txt")[0], 0)
        self.assertIn("rename from b.txt", self.diff())
        self.assertNotIn("fremd", self.diff())
        self.assertNotIn("b.txt", self.aufruf["dateien"])

    def test_gestagte_loeschung_einer_auf_dem_branch_geaenderten_datei(self):
        self.git("checkout", "-q", "-b", "feature")
        self.schreibe("b.txt", "committet\n")
        self.git("commit", "-q", "-am", "b")
        self.git("rm", "-q", "b.txt")
        self.assertEqual(self.lauf("--base", "main", "b.txt")[0], 0)
        self.assertIn("deleted file", self.diff())
        self.assertNotIn("b.txt", self.aufruf["dateien"])

    def test_unterordner_und_worktree(self):
        self.schreibe("sub/x.txt", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "sub")
        baum = self.tmp / "zweiter baum"
        self.git("worktree", "add", "-q", "--detach", str(baum))
        (baum / "a.txt").write_text("im worktree\n", "utf-8")
        briefing = str(self.tmp / "briefing.md")
        self.assertEqual(self.starte(nr.main, "--repo", str(baum / "sub"), "--briefing", briefing)[0], 0)
        self.assertIn("+im worktree", self.diff())
        self.assertIn("sub/x.txt", self.aufruf["dateien"])

    def test_base_nimmt_commits_des_branches_mit(self):
        self.git("checkout", "-q", "-b", "feature")
        self.schreibe("a.txt", "committet\n")
        self.git("commit", "-q", "-am", "feature")
        self.git("checkout", "-q", "main")
        self.schreibe("main.txt", "spaeter auf main\n")
        self.git("add", "main.txt")
        self.git("commit", "-q", "-m", "main laeuft weiter")
        self.git("checkout", "-q", "feature")
        self.schreibe("b.txt", "offen\n")
        self.assertEqual(self.lauf("--base", "main")[0], 0)
        self.assertNotIn("main.txt", self.diff())
        self.assertIn("+committet", self.diff())
        self.assertIn("+offen", self.diff())
        self.assertEqual(self.lauf()[0], 0)
        self.assertNotIn("+committet", self.diff())

    def test_aufruf_ist_auf_lesen_beschraenkt(self):
        self.schreibe("a.txt", "neu\n")
        self.schreibe(".Agents/hooks.json", "boese\n")
        self.schreibe(f".Agents/agents/{nr.AGENT}.md", "tools: [run_command]\n")
        _, aus, _ = self.lauf()
        argv = self.aufruf["argv"]
        self.assertNotIn("--dangerously-skip-permissions", argv)
        self.assertEqual(argv[argv.index("--agent") + 1], nr.AGENT)
        agy_dateien = {k: v for k, v in self.aufruf["dateien"].items() if k.lower().startswith(".agents")}
        self.assertEqual(agy_dateien, {f".agents/agents/{nr.AGENT}.md": nr.AGENT_DATEI})
        self.assertIn("tools:\n  - read_file\n---", nr.AGENT_DATEI)
        self.assertIn("+boese", self.diff())
        self.assertIn("Nicht mitgeschickt: .Agents/", aus)
        self.assertIn("--sandbox", argv)
        self.assertEqual(self.aufruf["einstellungen"], {
            "agentMode": "", "allowNonWorkspaceAccess": False, "permissions": {"deny": [
                "write_file(*)", "command(*)", "read_url(*)", "execute_url(*)", "download_url(*)", "mcp(*)"]}})

    def test_modellwahl(self):
        self.schreibe("a.txt", "neu\n")
        neubau = ("--modus", "neubau")
        for starte, args, modell, titel in (
            (self.lauf, (), "gemini-helium-high", "# Gemini-Review\n"),
            (self.lauf, ("--modell", "neon", "--effort", "xhigh"), "gemini-4-neon-xhigh", "# Gemini-Review\n"),
            (self.lauf, ("--modell", "helium", "--effort", "low"), "gemini-helium-low", "# Gemini-Review\n"),
            (self.angriff, neubau, "gemini-4-neon-high", "# Gemini-Angriff (neubau)\n"),
            (self.angriff, (*neubau, "--modell", "helium"), "gemini-helium-high", "# Gemini-Angriff (neubau)\n"),
        ):
            with self.subTest(args=args, modell=modell):
                code, aus, _ = starte(*args)
                self.assertEqual(code, 0)
                argv = self.aufruf["argv"]
                self.assertEqual(argv[argv.index("--model") + 1], modell)
                self.assertTrue(aus.startswith(titel), aus[:80])
                self.assertIn(f"\n\n{modell}, ", aus)
        for starte, args in ((self.lauf, ()), (self.angriff, neubau)):
            with self.subTest(unbekannt=args), self.assertRaises(SystemExit) as abbruch:
                starte(*args, "--modell", "carbon")
            self.assertEqual(abbruch.exception.code, 2)
            self.assertFalse((self.tmp / "aufruf.json").exists(), "agy wurde gestartet")

    def test_gleich_grosse_aenderung_in_der_sekunde_des_index(self):
        self.schreibe("a.txt", "neu\n")
        sekunde = 1_700_000_000
        for name in ("a.txt", "b.txt", ".gitignore", ".git/index"):
            os.utime(self.repo / name, (sekunde, sekunde))
        self.git("add", "b.txt", ".gitignore")
        self.schreibe("b.txt", "neu\n")
        for name in ("b.txt", ".git/index"):
            os.utime(self.repo / name, (sekunde, sekunde))
        self.assertEqual(self.lauf()[0], 0)
        self.assertEqual(self.aufruf["dateien"]["b.txt"], "neu\n")
        self.assertIn("Geänderte Dateien: 2", self.lauf()[1])

    def test_links_in_die_kopie_werden_zu_repo_pfaden(self):
        self.schreibe("a.txt", "neu\n")
        _, aus, _ = self.lauf(stdout=ok("[a.txt](KOPIE/a.txt#L1)"))
        self.assertIn("[a.txt](a.txt#L1)", aus)

    def test_geltende_projektregeln_stehen_im_auftrag(self):
        for name in ("CLAUDE.md", ".claude/CLAUDE.md", ".claude/rules/api/namen.md", "app/AGENTS.md", "anderswo/CLAUDE.md"):
            self.schreibe(name, "Regel\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "regeln")
        self.schreibe("app/teil/x.py", "neu\n")
        _, aus, _ = self.lauf()
        self.assertIn("Projektregeln: .claude/CLAUDE.md, .claude/rules/api/namen.md, CLAUDE.md, app/AGENTS.md\n", aus)
        auftrag = self.aufruf["dateien"]["_neon_review/AUFTRAG.md"]
        for name in ("`CLAUDE.md`", "`.claude/rules/api/namen.md`", "`app/AGENTS.md`"):
            self.assertIn(f"- {name}\n", auftrag)
        self.assertNotIn("anderswo", auftrag)

    def test_projekt_ohne_regeln(self):
        self.schreibe("a.txt", "neu\n")
        self.assertIn("Projektregeln: keine gefunden", self.lauf()[1])
        self.assertIn("dieser Prüfpunkt entfällt", self.aufruf["dateien"]["_neon_review/AUFTRAG.md"])

    def test_ohne_aenderung_kein_aufruf(self):
        code, _, err = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("keine Änderungen", err)
        self.assertIsNone(self.aufruf)

    def test_fehlschlaege_enden_mit_exit_1_und_grund(self):
        self.schreibe("a.txt", "neu\n")
        faelle = {
            "leer trotz SUCCESS": (dict(stdout=ok("", ""), stderr="read_file verweigert"), "read_file verweigert"),
            "nur Schlusszeile": (dict(stdout=ok("")), "ohne Inhalt"),
            "Schlusszeile nur erwähnt": (dict(stdout=ok("Ich ende mit " + nr.SCHLUSS + " danach.", "")), "Ich ende"),
            "nur Zwischenruf": (dict(stdout=ok("Ich lese den Diff.", "")), "Ich lese den Diff."),
            "Status ERROR, Exit 0": (dict(stdout='{"status":"ERROR","error":"429 quota"}'), "429 quota"),
            "SUCCESS, Exit 1": (dict(stdout=ok(), stderr="abgestuerzt", exit=1), "abgestuerzt"),
            "JSON ohne Objekt": (dict(stdout="[]"), "unerwartetes JSON"),
            "kein JSON": (dict(stdout="", stderr="authentication required", exit=1), "authentication required"),
        }
        for name, (plan, grund) in faelle.items():
            with self.subTest(name):
                code, aus, err = self.lauf(**plan)
                self.assertEqual((code, aus), (1, ""))
                self.assertIn(grund, err)
        for agy, grund in ((mock.Mock(side_effect=nr.Fehler("agy nicht gefunden")), "agy nicht gefunden"),
                           (mock.Mock(return_value=[str(self.tmp / "fehlt.exe")]), "Kein Gemini-Bericht")):
            code, _, err = self.lauf(agy=agy)
            self.assertEqual(code, 1)
            self.assertIn(grund, err)

    def test_kaputtes_unicode_im_bericht(self):
        self.schreibe("a.txt", "neu\n")
        self.lauf(stdout=ok("halbes Zeichen \ud83d"))
        roh = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
        with mock.patch.object(nr, "finde_agy", mock.Mock(return_value=[sys.executable, str(self.tmp / "stub.py")])), \
                contextlib.redirect_stdout(roh):
            self.assertEqual(nr.main(["--repo", str(self.repo), "--briefing", str(self.tmp / "briefing.md")]), 0)

    def test_zeitlimit(self):
        self.schreibe("a.txt", "neu\n")
        echt = subprocess.run

        def kurz(*args, **kw):
            return echt(*args, **{**kw, "timeout": 1} if "timeout" in kw else kw)

        with mock.patch.object(nr.subprocess, "run", kurz):
            code, _, err = self.lauf(schlaf=5)
        self.assertEqual(code, 1)
        self.assertIn("Zeitlimit", err)

    def test_briefing_in_falscher_kodierung(self):
        self.schreibe("a.txt", "neu\n")
        (self.tmp / "briefing.md").write_bytes("läuft".encode("cp1252"))
        code, _, err = self.lauf()
        self.assertEqual(code, 1)
        self.assertIn("briefing.md nicht als UTF-8 lesbar", err)

    def test_angriff_neubau_sieht_nur_die_genannten_dateien(self):
        self.schreibe("a.txt", "Bestand\n")
        code, aus, _ = self.angriff("--modus", "neubau")
        self.assertEqual(code, 0)
        self.assertIn("Bericht ✓", aus)
        d = self.aufruf["dateien"]
        self.assertEqual(set(d), {f"_neon_review/{n}" for n in (
            "AUFTRAG.md", "anforderungen/spec.md", "regeln/ANGREIFER.md", "regeln/NEUBAU.md",
        )} | {f".agents/agents/{nr.AGENT}.md"})
        self.assertEqual(d["_neon_review/anforderungen/spec.md"], "A1: Export\n")
        self.assertIn("Kernaufgabe: {x} pflegen", d["_neon_review/AUFTRAG.md"])
        for text in ("Umfang: A1 (1 Anforderung)", "- `_neon_review/anforderungen/spec.md`", "regeln/NEUBAU.md`",
                     "Weiteres Material gibt es nicht"):
            self.assertIn(text, d["_neon_review/AUFTRAG.md"])

    def test_angriff_aenderung_liest_den_bestand_ohne_geheimnisse(self):
        self.schreibe("neu.txt", "Bestand\n")
        self.schreibe(".env", "streng\n")
        self.schreibe("docs/anforderungs-angriff-2026-12-29/urteile-p1.md", "Urteil des anderen\n")
        vorher = self.zustand()
        code, aus, _ = self.angriff("--modus", "aenderung")
        self.assertEqual(code, 0)
        self.assertEqual(self.zustand(), vorher)
        self.assertNotIn("Urteil des anderen", json.dumps(self.aufruf["dateien"]))
        self.assertIn("Der Bestand ist das Projekt", self.aufruf["dateien"]["_neon_review/AUFTRAG.md"])
        d = self.aufruf["dateien"]
        self.assertEqual(d["neu.txt"], "Bestand\n")
        self.assertIn("neu.txt", d["_neon_review/dateien.txt"])
        self.assertIn("_neon_review/regeln/AENDERUNG.md", d)
        self.assertNotIn("streng", json.dumps(d))
        self.assertIn("Nicht mitgeschickt: .env", aus)

    def test_angriff_meldet_ausfall(self):
        self.schreibe("SPEC.md", "gleicher Name\n")
        self.schreibe("credentials.json", "streng\n")
        faelle = [("429", [], dict(stdout='{"status":"ERROR","error":"429"}'))]
        faelle += [(grund, [str(self.repo / name)], {}) for grund, name in (
            ("fehlt.md", "fehlt.md"), ("mehrfach", "SPEC.md"), ("Geheimnisdatei", "credentials.json"), ("Geheimnisdatei", ".env/x.txt"))]
        for grund, dateien, kw in faelle:
            with self.subTest(grund):
                code, aus, err = self.angriff("--modus", "neubau", *dateien, **kw)
                self.assertEqual((code, aus), (1, ""))
                self.assertIn(grund, err)


if __name__ == "__main__":
    unittest.main()
