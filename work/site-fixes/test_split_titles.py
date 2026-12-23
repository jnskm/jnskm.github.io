"""Contract 13b test. Usage: python3 test_split_titles.py [dir holding the four files]"""
import atexit, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, types
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parents[2]).resolve()
TMP = Path(tempfile.mkdtemp())
atexit.register(shutil.rmtree, TMP)
sys.dont_write_bytecode = True  # keep scripts/__pycache__ unchanged
calls, reply = [], []
def create(**kw):
    calls.append(kw["messages"][0]["content"])
    return types.SimpleNamespace(content=[types.SimpleNamespace(text=json.dumps(reply))],
                                 usage=types.SimpleNamespace(input_tokens=0, output_tokens=0))
client = types.SimpleNamespace(messages=types.SimpleNamespace(create=create))
sys.modules["anthropic"] = types.SimpleNamespace(Anthropic=lambda **kw: client)
spec = importlib.util.spec_from_file_location("m", SRC / "scripts/split_lesson_titles.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.REPO_ROOT = m.LIBRARY_DIR = TMP  # no real .env or book data is read
def book(name, *chunks):
    (TMP / name).write_text(json.dumps({"book_id": name, "chunks": list(chunks)}))
    return (TMP / name).read_text()
done = book("done.json", {"lesson_title": "A", "lesson_subtitle": None}, {"lesson_title": "B", "lesson_subtitle": "kept"})
os.environ.pop("ANTHROPIC_API_KEY", None)
m.main()
assert not calls and (TMP / "done.json").read_text() == done
os.environ["ANTHROPIC_API_KEY"] = "fake"
book("new.json", {"lesson_title": "C D"}, {"lesson_title": "E"}, {"lesson_title": "F"}, {"lesson_title": "G"}, {"lesson_title": "H"}, {"lesson_title": "A", "lesson_subtitle": None})
reply[:] = [{"input": "C D", "title": "C", "subtitle": "D"}, {"input": "E", "title": " "}, {"input": "A", "title": "X"},
            {"input": "G", "title": "G"}, {"input": "H", "title": "H", "subtitle": ["x"]}]
m.main()
assert calls == ["Split these titles:\n\n- C D\n- E\n- F\n- G\n- H"], calls
assert json.loads((TMP / "new.json").read_text())["chunks"] == [{"lesson_title": "C", "lesson_subtitle": "D"},
    {"lesson_title": "E"}, {"lesson_title": "F"}, {"lesson_title": "G"}, {"lesson_title": "H"}, {"lesson_title": "A", "lesson_subtitle": None}]
assert (TMP / "done.json").read_text() == done
for name in ("migrate_to_github_io.sh", "migrate_to_github_io_simple.sh"):
    text = (SRC / "scripts" / name).read_text().replace("/Users/jnskm/Documents/Code", str(TMP))
    assert "/Users/" not in text  # never run against the real repository
    for d in ("jnskm.com", "jnskm.github.io"): (TMP / d).mkdir(exist_ok=True)
    (TMP / name).write_text(text)
    r = subprocess.run(["/bin/bash", str(TMP / name)], input="y", capture_output=True, text=True)
    assert r.returncode == 1 and r.stderr.startswith("Disabled:") and not r.stdout, (name, r.returncode)
    assert not list((TMP / "jnskm.github.io").iterdir()), name
assert re.search(r"(?s)migration is finished.*disabled.*still run", "".join((SRC / "MIGRATION_GUIDE.md").read_text().splitlines(True)[:6]))
print("PASS")
