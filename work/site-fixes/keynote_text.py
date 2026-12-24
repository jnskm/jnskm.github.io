#!/usr/bin/env python3
"""Text of a Keynote file, slide by slide in presentation order. Reads only.

    python3 work/site-fixes/keynote_text.py FILE.key

slides(path) returns [{"node": the slide node, "texts": [text of each text box]}].
"""
import sys, zipfile


def varint(b, i):
    n = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128:
            return n, i


def unsnappy(b):
    n, i = varint(b, 0); o = bytearray()
    while i < len(b):
        t = b[i]; i += 1; k = t & 3
        if k == 0:
            l = t >> 2
            if l >= 60:
                x = l - 59; l = int.from_bytes(b[i:i + x], "little"); i += x
            o += b[i:i + l + 1]; i += l + 1
        else:
            if k == 1:
                l = (t >> 2 & 7) + 4; d = (t >> 5) << 8 | b[i]; i += 1
            else:
                x = 2 if k == 2 else 4; l = (t >> 2) + 1; d = int.from_bytes(b[i:i + x], "little"); i += x
            for _ in range(l):
                o.append(o[-d])
    assert len(o) == n
    return bytes(o)


def fields(b):
    """{field number: [values]} of one protobuf message."""
    out, i = {}, 0
    while i < len(b):
        k, i = varint(b, i); w = k & 7
        if w == 0: v, i = varint(b, i)
        elif w == 1: v = b[i:i + 8]; i += 8
        elif w == 2: l, i = varint(b, i); v = b[i:i + l]; i += l
        elif w == 5: v = b[i:i + 4]; i += 4
        else: raise ValueError(f"wire type {w}")
        out.setdefault(k >> 3, []).append(v)
    return out


def objects(z):
    """{object id: (type, bytes, file name)}"""
    out = {}
    for name in z.namelist():
        if not name.endswith(".iwa"): continue
        r = z.read(name); i = 0; o = b""
        while i < len(r):
            l = int.from_bytes(r[i + 1:i + 4], "little"); o += unsnappy(r[i + 4:i + 4 + l]); i += 4 + l
        i = 0
        while i < len(o):
            l, i = varint(o, i); info = fields(o[i:i + l]); i += l
            for n, m in enumerate(info.get(2, [])):
                m = fields(m); size = m.get(3, [0])[0]
                if n == 0: out[info[1][0]] = (m[1][0], o[i:i + size], name)
                i += size
    return out


ref = lambda b: fields(b)[1][0]


def slides(path):
    obj = objects(zipfile.ZipFile(path)); result = []
    show = next(b for t, b, _ in obj.values() if t == 2)
    def walk(node):
        f = fields(obj[node][1]); yield f
        for c in f.get(1, []): yield from walk(ref(c))
    nodes = [f for r in fields(fields(show)[3][0]).get(2, []) for f in walk(ref(r))]
    for f in nodes:
        name = obj[ref(f[2][0])][2]
        texts = [b"".join(fields(b).get(3, [])).decode() for t, b, n in obj.values() if n == name and t == 2001]
        result.append({"node": {k: v for k, v in f.items() if isinstance(v[0], int)}, "texts": [x.replace("\u2028", "\n").replace("\ufffc", "").strip() for x in texts if x.strip("\ufffc \n")]})
    return result


if __name__ == "__main__":
    for n, s in enumerate(slides(sys.argv[1]), 1):
        print(f"--- {n} {s['node']}"); print(*s["texts"], sep="\n~~\n")
