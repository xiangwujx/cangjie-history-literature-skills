# -*- coding: utf-8 -*-
"""扫描「历史学」「文学」两个源稿目录，合并去重，生成 tools/catalog.json 与 README 规模总表。"""
import os, json, re, io
from pypinyin import lazy_pinyin

ROOT = r"C:\cj\histlit"
BASE = r"E:\吴翔\书籍\哲学书\名著简牍"
SUBJECTS = ["历史学", "文学"]
TAG = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|@)$")

items = []
for subject in SUBJECTS:
    src_dir = os.path.join(BASE, subject)
    bases = {}
    for fn in os.listdir(src_dir):
        stem, ext = os.path.splitext(fn)
        if ext.lower() not in (".md", ".docx"):
            continue
        bases.setdefault(stem, {})[ext.lower()] = fn
    for stem, exts in bases.items():
        fn = exts.get(".md") or exts.get(".docx")
        label = stem.strip()
        for _ in range(2):
            label = TAG.sub("", label).strip()
        m = re.match(r"^(.*?)《(.+?)》$", label)
        if m:
            author, title = m.group(1).strip(), m.group(2).strip()
        else:
            author, title = "", label
        items.append({"subject": subject, "label": label, "author": author,
                      "title": title, "src": fn})

# 同书去重：（作者, 书名）为键，.md 优先
uniq = {}
for it in items:
    key = (it["author"], it["title"])
    old = uniq.get(key)
    if old is None or (old["src"].lower().endswith(".docx") and it["src"].lower().endswith(".md")):
        uniq[key] = it
items = sorted(uniq.values(), key=lambda it: (it["subject"] != "历史学", it["label"]))

catalog = []
for i, it in enumerate(items, 1):
    py = "-".join(lazy_pinyin(it["title"]))[:60].strip("-")
    py = re.sub(r"[^a-z0-9\-]", "", py) or "book"
    catalog.append({"idx": "p%03d" % i,
                    "dir": "p%03d-%s" % (i, py),
                    "label": it["label"],
                    "author": it["author"] or "（待补）",
                    "title": it["title"],
                    "subject": it["subject"],
                    "src": it["src"]})

io.open(os.path.join(ROOT, "tools", "catalog.json"), "w", encoding="utf-8", newline="\n").write(
    json.dumps(catalog, ensure_ascii=False, indent=1))

n_hist = sum(1 for c in catalog if c["subject"] == "历史学")
rows = ["", "## 规模总表", "",
        "源稿为「名著简牍·历史学」与「名著简牍·文学」两目录（同名 .md/.docx 取 .md），合并去重后共 **%d 册**：历史学 %d 册、文学 %d 册。按一册一书蒸馏，卡片格式沿用 RIA++。" % (len(catalog), n_hist, len(catalog) - n_hist), "",
        "| # | 学科 | 书目 | 状态 | 目录 |", "|---|---|---|---|---|"]
for c in catalog:
    rows.append("| %s | %s | %s | 待蒸馏 | `books/%s/` |" % (c["idx"][1:], c["subject"], c["label"], c["dir"]))
rows.append("")
rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read() if os.path.exists(rp) else ""
if "## 规模总表" not in txt:
    txt = txt.rstrip("\n") + "\n" + "\n".join(rows) + "\n"
else:
    head = txt.split("## 规模总表")[0].rstrip("\n")
    tail = ""
    if "\n## 维护" in txt:
        tail = "\n## 维护" + txt.split("\n## 维护", 1)[1]
    txt = head + "\n" + "\n".join(rows) + tail
io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)
print("catalog", len(catalog))
