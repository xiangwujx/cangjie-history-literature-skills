# -*- coding: utf-8 -*-
"""扫描「历史学」「文学」「考古学与文化遗产」三个源稿目录，合并去重，生成 tools/catalog.json，
并在 README 末尾追加/维护「考古学与文化遗产卷」规模总表小节（旧表一律不动）。

纪律：旧「## 规模总表」（历史学＋文学 77 册）只追加不重写；新卷另立表格，状态列由 mkbook.py 回写。
"""
import os, json, re, io
from pypinyin import lazy_pinyin

ROOT = r"C:\cj\histlit"
BASE = r"E:\吴翔\书籍\哲学书\名著简牍"
SUBJECTS = ["历史学", "文学", "考古学与文化遗产"]
ORDER = {"历史学": 0, "文学": 1, "考古学与文化遗产": 2}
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
items = sorted(uniq.values(), key=lambda it: (ORDER.get(it["subject"], 9), it["label"]))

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

by = {}
for c in catalog:
    by.setdefault(c["subject"], []).append(c)


def table(subject, heading, note):
    rows = ["## " + heading, "", note, "",
            "| # | 学科 | 书目 | 状态 | 目录 |", "|---|---|---|---|---|"]
    for c in by.get(subject, []):
        rows.append("| %s | %s | %s | 待蒸馏 | `books/%s/` |" % (c["idx"][1:], c["subject"], c["label"], c["dir"]))
    rows.append("")
    return rows


n_new = len(by.get("考古学与文化遗产", []))
sec = table("考古学与文化遗产", "考古学与文化遗产卷规模总表（%d 册）" % n_new,
            "本卷为并入本库的第三个学科卷（2026-12-24 起），源稿为「名著简牍·考古学与文化遗产」目录（同名 .md/.docx 取 .md），去重后共 **%d 册**；上表「历史学＋文学」77 册不因本卷改动。" % n_new)

rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read() if os.path.exists(rp) else ""
key = "## 考古学与文化遗产卷规模总表"
if key not in txt:
    txt = txt.rstrip("\n") + "\n\n" + "\n".join(sec) + "\n"
    io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)
    print("README 追加新卷小节")
else:
    print("README 已有新卷小节，跳过（避免重置状态列）")

print("catalog", len(catalog), {k: len(v) for k, v in by.items()})
