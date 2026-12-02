"""Construit le fichier de traduction XUnity à partir des traductions fr/*.fr.txt.

Usage:
  python -P build_xunity.py <extracted> <fr> <sortie.txt> [cache_auto.txt]

- Convertit le balisage du jeu comme il s'affiche à l'écran.
- Si cache_auto.txt est fourni : mesure combien de textes anglais rendus
  correspondent à des clés du cache (validation des règles), et réécrit le
  cache sans les entrées couvertes par nos traductions.
"""
import sys, os, re

extracted, frdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
cache = sys.argv[4] if len(sys.argv) > 4 else None


def render(s):
    s = re.sub(r"<<(.*?)>>", r"<#DEAF00><i>\1</i></color>", s, flags=re.S)
    s = re.sub(r"\(\((.*?)\)\)", r"<i>\1</i>", s, flags=re.S)
    s = re.sub(r"\[\[(.*?)\]\]", r"<#FF251A>\1</color>", s, flags=re.S)
    s = s.replace("##", "<br><br>")
    return s


def render_item(s):
    # le jeu colore aussi [[...]] / <<...>> dans les descriptions d'objets
    # (sauts de ligne d'abord : les couleurs ajoutent elles-memes des '#')
    return render(re.sub(r"\s*#\s*", "\r\n\r\n", s.strip()))


def render_book(s):
    s = render(s)
    return re.sub(r"#", "<br>", s)


RENDER = {"dlg": render, "item": render_item, "book": render_book}


def esc(s):
    return (s.replace("\\", "\\\\").replace("=", "\\=")
             .replace("\r", "\\r").replace("\n", "\\n"))


def unesc(s):
    return (s.replace("\\n", "\n").replace("\\r", "\r")
             .replace("\\=", "=").replace("\\\\", "\\"))


def read_table(name):
    """id -> [textes anglais] (col English ; plusieurs colonnes -> id#n)."""
    p = os.path.join(extracted, name + ".txt")
    lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
    en = None
    for i, l in enumerate(lines):
        low = [c.lower() for c in l.split("|")]
        if any("english" in c for c in low):
            en = [j for j, c in enumerate(low) if "english" in c]
            start = i + 1
            break
    res = {}
    if en is None:
        return res
    for l in lines[start:]:
        cells = l.split("|")
        if not cells[0]:
            continue
        for n, j in enumerate(en):
            if j < len(cells) and cells[j].strip():
                res[cells[0] if n == 0 else f"{cells[0]}#{n}"] = cells[j]
    return res


pairs = {}
for fn in sorted(os.listdir(frdir)):
    if not fn.endswith(".fr.txt"):
        continue
    name = fn[:-7]
    src = read_table(name)
    for line in open(os.path.join(frdir, fn), encoding="utf-8"):
        line = line.rstrip("\r\n")
        if "|" not in line:
            continue
        k, fr = line.split("|", 1)
        if k not in src:
            print(f"  [{name}] ID inconnu: {k}")
            continue
        e, f = render(src[k]), render(fr)
        for a, b in ((e, f), (e.strip(), f.strip())):
            if a and a not in pairs:
                pairs[a] = b

# Lots traduits : segments.tsv (N, kind, anglais) + fr_chunks/*.txt (N|français)
if os.path.exists("segments.tsv") and os.path.isdir("fr_chunks"):
    segs = {}
    for l in open("segments.tsv", encoding="utf-8"):
        n, kind, en = l.rstrip("\n").split("\t", 2)
        segs[n] = (kind, en)
    bad = 0
    for fn in sorted(os.listdir("fr_chunks")):
        for l in open(os.path.join("fr_chunks", fn), encoding="utf-8"):
            l = l.rstrip("\r\n")
            if "|" not in l:
                continue
            n, fr = l.split("|", 1)
            if n not in segs or not fr.strip():
                bad += 1
                continue
            kind, en = segs[n]
            r = RENDER[kind]
            e, f = r(en), r(fr)
            # Marqueurs de défi (@@ Charme, %% Réussite, && Échec...) : le jeu
            # les remplace par une étiquette ; la règle sr: traduit le reste.
            mk = re.compile(r"^\s*([@%&$^~*!#])\1\s*")
            e2, f2 = mk.sub("", e), mk.sub("", f)
            for a, b in ((e, f), (e.strip(), f.strip()), (e2.strip(), f2.strip())):
                if a and a not in pairs:
                    pairs[a] = b
    if bad:
        print(f"  {bad} lignes de lots ignorees (ID inconnu ou vide)")

with open(out, "w", encoding="utf-8-sig") as fo:
    fo.write("// Traduction FR Dread Delusion - generee par build_xunity.py\n")
    for e, f in pairs.items():
        fo.write(f"{esc(e)}={esc(f)}\n")
    extra = os.path.join(frdir, "_extra.xunity.txt")
    if os.path.exists(extra):
        fo.write(open(extra, encoding="utf-8").read())
print(f"{len(pairs)} entrees ecrites dans {out}")

if cache:
    raw = open(cache, encoding="utf-8-sig").read().splitlines()
    keys = {}
    for l in raw:
        m = re.match(r"((?:\\.|[^=\\])*)=(.*)", l)
        if m:
            keys[unesc(m.group(1))] = l
    # Validation : textes anglais de toutes les tables, rendus, présents dans le cache ?
    allen = set()
    for fn in os.listdir(extracted):
        for v in read_table(fn[:-4]).values():
            allen.add(render(v)); allen.add(render(v).strip())
    hit = [k for k in keys if k in allen]
    print(f"Cache: {len(keys)} cles, {len(hit)} correspondent exactement a un texte du jeu rendu")
    # Clés couvertes par le fichier complémentaire (entrées simples et motifs)
    covered, regexes = set(pairs), []
    extra = os.path.join(frdir, "_extra.xunity.txt")
    if os.path.exists(extra):
        for l in open(extra, encoding="utf-8"):
            l = l.rstrip("\n")
            m = re.match(r'^s?r:"(.*)"=', l)
            if m:
                regexes.append(re.compile(m.group(1)))
            elif not l.startswith("//"):
                m = re.match(r"((?:\\.|[^=\\])*)=", l)
                if m:
                    covered.add(unesc(m.group(1)))

    def is_covered(l):
        m = re.match(r"((?:\\.|[^=\\])*)=", l)
        if not m:
            return False
        k = unesc(m.group(1))
        return k in covered or any(r.search(k) for r in regexes)

    kept = [l for l in raw if not is_covered(l)]
    removed = len(raw) - len(kept)
    with open(cache, "w", encoding="utf-8-sig") as fo:
        fo.write("\n".join(kept) + "\n")
    print(f"Cache: {removed} entrees Google remplacees par nos traductions retirees")
