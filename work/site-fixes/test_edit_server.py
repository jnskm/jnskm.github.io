"""Contract 13a. Runs copies in a temp folder. ROOT = tree with the scripts under test."""
import http.client, json, os, shutil, signal, socket, subprocess, sys, tempfile, time, unittest; from pathlib import Path
ROOT = Path(os.environ.get("ROOT", Path(__file__).parents[2]))
class T(unittest.TestCase):
    def setUp(self):
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); self.port = s.getsockname()[1]
        d = self.d = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, d)
        for n in ("scripts", "bin", "_music"): (d / n).mkdir()
        src = (ROOT / "scripts/edit_server.py").read_text().replace("4001", str(self.port))
        (d / "scripts/edit_server.py").write_text(src); shutil.copy(ROOT / "bin/serve", d / "bin/serve")
        self.song = d / "_music/a.md"; self.song.write_text("## Lyrics\nold\n")
        # Stands in for Jekyll: INT stops it after DELAY seconds
        self.ruby = d / ".frum/versions/9.9.9/bin/ruby"; self.ruby.parent.mkdir(parents=True); (d / ".ruby-version").write_text("9.9.9\n")
        self.ruby.write_text(f"""#!{sys.executable}
import os, signal, time
def stop(*a): time.sleep(float(os.environ["DELAY"])); os._exit(0)
signal.signal(signal.SIGINT, stop); open("{d}/jpid", "w").write(str(os.getpid())); time.sleep(float(os.environ["SECS"]))
"""); self.ruby.chmod(0o755)
    def start(self, secs="20", delay="0"):
        env = dict(os.environ, HOME=str(self.d), SECS=secs, DELAY=delay)
        self.p = subprocess.Popen(["/bin/bash", str(self.d / "bin/serve")], env=env, start_new_session=True,
            stdout=subprocess.DEVNULL, preexec_fn=lambda: [signal.signal(s, signal.SIG_DFL) for s in (signal.SIGINT, signal.SIGQUIT)])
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
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5); head = {"Origin": "http://127.0.0.1:4010", "Content-Type": "application/json", **h}
        body = body or json.dumps({"slug": "a", "section": "Lyrics", "content": "new"})
        c.request(method, "/api/section?slug=a&section=Lyrics", body if method == "POST" else None, {k: v for k, v in head.items() if v})
        return c.getresponse().status
    def test_missing_ruby(self):
        self.ruby.unlink()
        p = subprocess.run(["/bin/bash", str(self.d / "bin/serve")], env=dict(os.environ, HOME=str(self.d)), capture_output=True, text=True, timeout=5)
        self.assertEqual(p.returncode, 1); self.assertIn("frum install 9.9.9", p.stderr); self.assertFalse(self.listening())
    def test_rejected(self):
        self.start(); evil = f"evil.example:{self.port}"
        for want, kw in [(403, {"Origin": None}), (403, {"Origin": "http://evil.example"}), (403, {"Host": evil}),
                         (403, {"method": "GET", "Host": evil}), (415, {"Content-Type": "text/plain"}),
                         (415, {"Content-Type": None}), (400, {"body": "[1]"}), (400, {"body": '{"slug": 1, "section": "Lyrics"}'}),
                         (400, {"body": '{"slug": "a", "section": []}'}), (400, {"body": "[" * 100000}),
                         (400, {"body": '{"slug": "a", "section": "Lyrics", "content": "\\ud83d"}'}), (400, {"Content-Length": "-1"}), (400, {"Content-Length": "9999999"})]:
            with self.subTest(**kw):
                self.assertEqual((self.req(**kw), self.song.read_text()), (want, "## Lyrics\nold\n"))
    def test_allowed(self):
        self.start()
        for name in ("127.0.0.1", "localhost"):
            h = {"Origin": f"http://{name}:4010", "Host": f"{name}:{self.port}"}
            self.assertEqual((self.req("GET", **h), self.req(**h)), (200, 200))
        self.assertIn("New", self.song.read_text())
    def stopped(self, secs, stop, delay="0"):
        self.start(secs, delay); stop(); self.p.wait(9); jpid = (self.d / "jpid").read_text().strip()
        self.wait(lambda: not self.listening() and subprocess.run(["ps", "-p", jpid], capture_output=True).returncode)
    def test_ctrl_c(self): self.stopped("20", lambda: os.killpg(self.p.pid, signal.SIGINT))
    def test_quit(self): self.stopped("20", lambda: self.p.send_signal(signal.SIGQUIT))
    def test_second_ctrl_c(self):
        def twice(): os.killpg(self.p.pid, signal.SIGINT); time.sleep(0.4); os.killpg(self.p.pid, signal.SIGINT)
        self.stopped("20", twice, "1.5")
    def test_hung_child_is_killed(self): self.stopped("60", lambda: self.p.terminate(), "60")
    def test_ended_writer_is_not_signalled(self):
        with socket.socket() as s:  # port in use: the writer ends at start
            s.bind(("127.0.0.1", self.port)); s.listen()
            serve = self.d / "bin/serve"; log = self.d / "kills"
            serve.write_text(serve.read_text().replace("stop_all() {", f'kill() {{ echo "$@" >> "{log}"; builtin kill "$@"; }}\nstop_all() {{', 1))
            self.start(); time.sleep(1); self.p.terminate(); self.p.wait(9)
        self.assertEqual(log.read_text().split(), ["-INT", (self.d / "jpid").read_text()])
    def test_term(self): self.stopped("20", lambda: self.p.terminate())
    def test_normal_exit(self): self.stopped("1", lambda: None)
unittest.main()
