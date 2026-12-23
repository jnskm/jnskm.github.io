"""Contract 13a. Runs copies in a temp folder. ROOT = tree with the scripts under test."""
import http.client, json, os, shutil, signal, socket, subprocess, tempfile, time, unittest; from pathlib import Path
ROOT = Path(os.environ.get("ROOT", Path(__file__).parents[2]))
class T(unittest.TestCase):
    def setUp(self):
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); self.port = s.getsockname()[1]
        d = self.d = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, d)
        for n in ("scripts", "bin", "_music"): (d / n).mkdir()
        src = (ROOT / "scripts/edit_server.py").read_text().replace("4001", str(self.port))
        (d / "scripts/edit_server.py").write_text(src); shutil.copy(ROOT / "bin/serve", d / "bin/serve")
        self.song = d / "_music/a.md"; self.song.write_text("## Lyrics\nold\n")
        (d / "ruby").write_text(f'#!/bin/sh\necho $$ > "{d}/jpid"\nexec sleep "$SECS"\n'); (d / "ruby").chmod(0o755)
    def start(self, secs="20"):
        env = dict(os.environ, PATH=f"{self.d}:{os.environ['PATH']}", SECS=secs)
        self.p = subprocess.Popen(["/bin/bash", str(self.d / "bin/serve")], env=env, start_new_session=True,
            stdout=subprocess.DEVNULL, preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))
        self.addCleanup(self.kill)
        self.wait(lambda: self.listening() and (self.d / "jpid").exists())
    def kill(self): subprocess.run(["pkill", "-9", "-g", str(self.p.pid)]); self.p.wait()
    def listening(self):
        with socket.socket() as s: return s.connect_ex(("127.0.0.1", self.port)) == 0
    def wait(self, cond):
        end = time.time() + 5
        while not cond() and time.time() < end: time.sleep(0.05)
        self.assertTrue(cond())
    def req(self, method="POST", body=None, **h):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5); head = {"Origin": "http://127.0.0.1:4000", "Content-Type": "application/json", **h}
        body = body or json.dumps({"slug": "a", "section": "Lyrics", "content": "new"})
        c.request(method, "/api/section?slug=a&section=Lyrics", body if method == "POST" else None, {k: v for k, v in head.items() if v})
        return c.getresponse().status
    def test_rejected(self):
        self.start(); evil = f"evil.example:{self.port}"
        for want, kw in [(403, {"Origin": None}), (403, {"Origin": "http://evil.example"}), (403, {"Host": evil}),
                         (403, {"method": "GET", "Host": evil}), (415, {"Content-Type": "text/plain"}),
                         (415, {"Content-Type": None}), (400, {"body": "[1]"})]:
            with self.subTest(**kw):
                self.assertEqual((self.req(**kw), self.song.read_text()), (want, "## Lyrics\nold\n"))
    def test_allowed(self):
        self.start()
        for name in ("127.0.0.1", "localhost"):
            h = {"Origin": f"http://{name}:4000", "Host": f"{name}:{self.port}"}
            self.assertEqual((self.req("GET", **h), self.req(**h)), (200, 200))
        self.assertIn("New", self.song.read_text())
    def stopped(self, secs, stop):
        self.start(secs); stop(); self.p.wait(5); jpid = (self.d / "jpid").read_text().strip()
        self.wait(lambda: not self.listening() and subprocess.run(["ps", "-p", jpid], capture_output=True).returncode)
    def test_ctrl_c(self): self.stopped("20", lambda: os.killpg(self.p.pid, signal.SIGINT))
    def test_term(self): self.stopped("20", lambda: self.p.terminate())
    def test_normal_exit(self): self.stopped("1", lambda: None)
unittest.main()
