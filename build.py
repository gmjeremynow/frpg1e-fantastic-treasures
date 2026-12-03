"""Build data/items.json (Foundry Item data) from the plain-words source files in src/."""
import json, glob, importlib.util, html, re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SYS = "/home/claude/frpg1e/data"
WEAPONS = {w["name"]: w for w in json.load(open(f"{SYS}/weapons.json"))}
ARMOR = {a["name"]: a for a in json.load(open(f"{SYS}/armor.json"))}
BOOK = {1: "Fantastic Treasures", 2: "Fantastic Treasures II"}
ICON = {"potion": "icons/svg/acid.svg", "ring": "icons/svg/circle.svg", "staff": "icons/svg/lightning.svg",
        "wand": "icons/svg/lightning.svg", "rod": "icons/svg/lightning.svg", "scroll": "icons/svg/book.svg",
        "reference": "icons/svg/book.svg", "artifact": "icons/svg/eye.svg", "misc": "icons/svg/aura.svg",
        "ammunition": "icons/svg/target.svg"}
CAT_LABEL = {"potion": "Potions, Herbs and Foods", "ring": "Rings", "staff": "Staves", "wand": "Wands", "rod": "Rods",
             "scroll": "Scrolls and Books", "reference": "Places, Beings and Lore", "artifact": "Artifacts",
             "misc": "Wondrous Items", "ammunition": "Arrows and Ammunition", "weapon": "Weapons", "armor": "Armor and Shields"}
e = html.escape


def money(v):
    return f"{v:,}"


def roll(r):
    base = {"label": "", "kind": "other", "formula": "", "save": "", "each": "", "fn": "", "charges": 0, "note": "", "mode": "",
            "x": "", "choices": [], "table": {"formula": "", "rows": []}}
    if isinstance(r, tuple):
        base.update(label=r[0], kind=r[1], formula=r[2])
        return base
    base.update(label=r["label"], kind=r["kind"])
    if r["kind"] == "table":
        base["table"] = {"formula": r["formula"], "rows": [{"lo": lo, "hi": hi, "text": t, "formula": "", "kind": ""} for lo, hi, t in r["rows"]]}
    else:
        base["formula"] = r.get("formula", "")
    if "choices" in r:
        base["choices"] = [{"label": l, "formula": f, "rows": []} for l, f in r["choices"]]
    return base


def describe(it, bk):
    p = []
    if it.get("o"):
        p.append(f"<p><em>{e(it['o'])}</em></p>")
    fx = it.get("fx", [])
    if fx:
        p.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in fx) + "</ul>")
    if it.get("tbl"):
        head, rows = it["tbl"]
        p.append('<table class="book-table"><tr>' + "".join(f"<th>{e(h)}</th>" for h in head) + "</tr>" +
                 "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in row) + "</tr>" for row in rows) + "</table>")
    if it.get("stats"):
        p.append(f"<p><strong>Statistics.</strong> {e(it['stats'])}</p>")
    if it.get("look"):
        p.append(f"<p><strong>Appearance.</strong> {e(it['look'])}</p>")
    if it.get("note"):
        p.append(f"<p><em>{e(it['note'])}</em></p>")
    val = it.get("val") or (f"{money(it['gp'])} gp" if it.get("gp") else "")
    if it.get("val") and it.get("gp"):
        p.append(f"<p><strong>Value.</strong> {e(it['val'])}</p>")
        val = f"{money(it['gp'])} gp"
    elif it.get("val"):
        p.append(f"<p><strong>Value.</strong> {e(it['val'])}</p>")
        val = ""
    ref = [f"Sale value {val}"] if val else []
    ref.append(f"{BOOK[bk]} p.{it['pg']}")
    p.append(f'<p class="item-ref">{" · ".join(ref)}</p>')
    return "".join(p)


import sys as _sys
_sys.path.insert(0, f"{ROOT}/src")
from pages import P1, P2


def start_page(it, bk):
    P = P1 if bk == 1 else P2
    ks = [k for k in P if it["n"].startswith(k)]
    return P[max(ks, key=len)] if ks else it["pg"]


def build(it, bk):
    it = {**it, "pg": start_page(it, bk)}
    t = it.get("t", "m")
    desc = describe(it, bk)
    src = f"{'FT' if bk == 1 else 'FT2'} p.{it['pg']}"
    gp = money(it["gp"]) if it.get("gp") else ""
    rolls = [roll(r) for r in it.get("rolls", [])]
    cat = it.get("c") or {"w": "weapon", "a": "armor"}.get(t, "misc")
    if t == "w":
        kind = "sword" if it["base"].startswith("Sword") else "weapon"
    elif t == "a":
        kind = "armor"
    else:
        kind = {"potion": "potion", "scroll": "scroll", "ring": "ring", "rod": "rod", "staff": "rod", "wand": "rod", "ammunition": "weapon"}.get(cat, "misc")
    flags = {"frpg1e-fantastic-treasures": {"book": bk, "page": it["pg"], "cat": cat, "kind": kind}}
    if t == "w":
        b = WEAPONS[it["base"]]
        s = json.loads(json.dumps(b["system"]))
        s.update(source=src, proficient=True, equipped=False, description=desc, gpValue=gp, xp="", rolls=rolls)
        s["magic"] = {"hit": it.get("hit", 0), "dmg": it.get("dmg", 0), "vs": [{"bonus": v, "text": x} for v, x in it.get("vs", [])]}
        img = b.get("img") or "icons/svg/sword.svg"
        return {"name": it["n"], "type": "weapon", "img": img, "system": s, "flags": flags}
    if t == "a":
        base = it["base"]
        b = ARMOR[base]
        s = json.loads(json.dumps(b["system"]))
        s.update(source=src, magic=it.get("ac", 0), equipped=False, description=desc, gpValue=gp, xp="", rolls=rolls)
        return {"name": it["n"], "type": "armor", "img": "icons/svg/shield.svg", "system": s, "flags": flags}
    c = it.get("c", "misc")
    s = {"source": src, "xp": "", "gpValue": gp, "category": c, "usable": "", "description": desc, "rolls": rolls,
         "quantity": 1, "weight": 0, "weightSource": "unspecified"}
    if it.get("ch"):
        s["charges"] = {"value": it["ch"], "max": it["ch"]}
    if it.get("prot"):
        k, ac, sv = it["prot"]
        s["protection"] = {"kind": k, "ac": ac, "save": sv}
    if it.get("heal"):
        s.update(heal=it["heal"], healTarget="self")
    if c == "ammunition":
        s["ammo"] = it.get("ammo", "arrow")
        s["bonus"] = {"hit": it.get("hit", 0), "dmg": it.get("dmg", 0)}
        s.update(weight=2, weightSource="derived", weightRef="PHB arrow")
    return {"name": it["n"], "type": "magic", "img": ICON.get(c, ICON["misc"]), "system": s, "flags": flags}


def load():
    out = []
    for f in sorted(glob.glob(f"{ROOT}/src/b*.py")):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for it in m.ITEMS:
            out.append((m.BK, it))
    return out


if __name__ == "__main__":
    items = [build(it, bk) for bk, it in load()]
    names = [i["name"] for i in items]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        print("DUPLICATE NAMES:", dup)
    for i in items:
        cat = i["flags"]["frpg1e-fantastic-treasures"]["cat"]
        i["folder"] = f"{BOOK[i['flags']['frpg1e-fantastic-treasures']['book']]}: {CAT_LABEL.get(cat, 'Wondrous Items')}"
    items.sort(key=lambda i: i["name"].lower())
    json.dump(items, open(f"{ROOT}/data/items.json", "w"), ensure_ascii=False, indent=0)
    import sys
    sys.path.insert(0, f"{ROOT}/src")
    from table import ROWS, rows_2, FIXES, ALL, ALL_2
    rows = [{"lo": lo, "hi": hi, "label": l, "items": its, "all": lo in ALL} for lo, hi, l, its in ROWS]
    rows += [{"lo": lo, "hi": hi, "label": l, "items": its, "all": l in ALL_2} for lo, hi, l, its in rows_2()]
    have = {i["name"] for i in items}
    for r in rows:
        for n in r["items"]:
            assert n in have, n
    json.dump({"rows": rows, "fixes": FIXES}, open(f"{ROOT}/data/table.json", "w"), ensure_ascii=False, indent=0)
    from journal import PAGES
    tbl_page = ("The random treasure table", "<p>Fantastic Treasures II ends with a Random Treasure Determination Table for both books: roll d1000 (three d10 read as hundreds, tens and units; 000 is 1000). Each item has about 2 chances in 1,000; unique or very strong items only 1.</p>"
        "<p>The author's advice: roll for magic in the treasure first, then use this table. Don't be a slave to the dice: a scouting party of half a dozen orcs will not be carrying the Aegis. The DM has the right, and the duty, to roll again or choose another item.</p>"
        "<p>Where a line names a group (\"Ayar Magic Items\", \"Jade\"), one item of the group is picked at random. The printed table has some errors; they are read this way:</p><ul>" + "".join(f"<li>{html.escape(f)}</li>" for f in FIXES) + "</ul>")
    pages = [{"name": n, "type": "text", "title": {"show": True, "level": 1}, "text": {"format": 1, "content": c.strip()}, "sort": (i + 1) * 100000} for i, (n, c) in enumerate([*PAGES, tbl_page])]
    json.dump([{"name": "Fantastic Treasures (plain words)", "pages": pages}], open(f"{ROOT}/data/journals.json", "w"), ensure_ascii=False, indent=0)
    from collections import Counter
    print(len(items), Counter(i["flags"]["frpg1e-fantastic-treasures"]["cat"] for i in items))
