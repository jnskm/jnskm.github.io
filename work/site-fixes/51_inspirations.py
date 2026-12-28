"""Inspiration texts from the owner's Word files (textutil output MD_*.txt in DIR).
Usage: 51_inspirations.py write DIR       replaces the text under "## Inspiration" in drafts/inspiration/ and _music/
       51_inspirations.py check DIR SITE  compares the built pages with the Word text, line by line"""
import re, sys, glob, html
SECTION = r"(## Inspiration\n\n)(.*?)(\n\n## Lyrics)"
def norm(s): return " ".join(s.replace("–", "-").replace("--", "-").translate({0x2018: "'", 0x2019: "'", 0x201c: '"', 0x201d: '"', 0x2026: "..."}).split())
def source():
    for f in sorted(glob.glob(sys.argv[2] + "/MD_*.txt")):
        slug = f.split("/")[-1][6:-4].lower().replace("_", "-")
        t = re.search(r"Inspiration\s*\n(.*?)God’s Story", open(f, encoding="utf-8", newline="").read(), re.S).group(1)
        if slug == "first-love": slug = "you-stayed"; t = t.replace("First Love was written", "You Stayed was written")
        yield slug, [[l.strip() for l in p.split("\u2028")] for p in t.split("\n") if p.strip()]
bad = n = 0
for slug, paras in source():
    if sys.argv[1] == "write":
        body = "\n\n".join("\n".join(p) for p in paras); page = f"_music/{slug}.md"
        t, k = re.subn(SECTION, lambda m: m[1] + body + m[3], open(page, encoding="utf-8").read(), flags=re.S); assert k == 1, slug
        open(page, "w", encoding="utf-8").write(t); open(f"drafts/inspiration/{slug}.md", "w", encoding="utf-8").write(body + "\n")
    else:
        h = open(f"{sys.argv[3]}/music/{slug}/index.html", encoding="utf-8").read()
        sec = re.search(r">Inspiration</h2>(.*?)<h2", h, re.S).group(1)
        got = [[norm(html.unescape(re.sub(r"<[^>]+>", "", l))) for l in re.split(r"<br ?/?>", p)] for p in re.findall(r"<p>(.*?)</p>", sec, re.S)]
        ok = got == [[norm(l) for l in p] for p in paras]; bad += not ok
        print(slug, len(paras), "paragraphs", sum(map(len, paras)), "lines", "same" if ok else f"DIFFERENT {got}")
    n += 1
print(n, "songs;", bad, "different"); sys.exit(bool(bad) or n != 12)
