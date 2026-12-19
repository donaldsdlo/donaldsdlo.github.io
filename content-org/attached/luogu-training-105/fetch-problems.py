#!/usr/bin/env python3
"""Fetch Luogu problem statements for training plan 105 (函数与结构体) into text dumps.

Same lentille SSR flow as the 102-104 script: C3VK cookie via 302, then GET.

Usage: python3 fetch-problems.py
Output: <script dir>/problems/P<pid>.txt for each problem.
"""
import html as html_module
import json
import re
import subprocess
import sys
import time
from pathlib import Path

OUT = Path(__file__).parent / "problems"
JAR = Path("/tmp/luogu-cookie.txt")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

DIFF = {1: "入门", 2: "普及-", 3: "普及/提高-", 4: "普及+/提高",
        5: "提高+/省选-", 6: "省选/NOI-", 7: "NOI/NOI+/CTSC"}

# training/105【入门6】函数与结构体, in plan order
PROBLEMS = ["P5735", "P5736", "P5737", "P5738", "P5739", "P5461", "P5740",
            "P5741", "P5742", "P1075", "P1304", "P1217", "P2415", "P5743",
            "P5744"]


def fetch(pid: str) -> str:
    url = f"https://www.luogu.com.cn/problem/{pid}"
    cmd = ["curl", "-s", "-L", "-m", "30", "-A", UA,
           "-c", str(JAR), "-b", str(JAR), url]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    if "lentille-context" not in out:
        raise RuntimeError(f"{pid}: no SSR context (len={len(out)})")
    return out


TAG_RE = re.compile(
    r"</?(?:p|br|b|i|code|span|div|ul|ol|li|h[1-6]|pre|blockquote|strong|em|"
    r"table|tr|td|th|img|a|sup|sub|hr|figure|figcaption)\b[^>]*>?", re.I)


def clean(s: str) -> str:
    s = (s or "").replace("\r\n", "\n")
    # Strip only real HTML tags; a literal '<' inside math must survive.
    s = TAG_RE.sub("", s)
    s = html_module.unescape(s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def limit_of(limits: dict, key: str) -> int:
    v = limits[key]
    return v[0] if isinstance(v, list) else v


def dump(pid: str, html: str) -> str:
    m = re.search(
        r'<script id="lentille-context" type="application/json">(.*?)</script>',
        html, re.S)
    if m is None:
        raise RuntimeError(f"{pid}: lentille-context regex miss")
    try:
        d = json.loads(m.group(1))["data"]["problem"]
    except (ValueError, KeyError, TypeError) as e:
        raise RuntimeError(f"{pid}: lentille JSON unusable: {e}") from e
    c = d["contenu"]
    lines = [f"{pid} {d['name']}"]
    lines.append(f"难度: {d['difficulty']} ({DIFF[d['difficulty']]})"
                 f"  通过率: {d['totalAccepted']}/{d['totalSubmit']}")
    t = limit_of(d["limits"], "time")
    mem = limit_of(d["limits"], "memory")
    lines.append(f"限制: {t}ms / {mem//1000}MB")
    lines += ["", "【题目描述】", clean(c["description"])]
    lines += ["", "【输入格式】", clean(c["formatI"])]
    lines += ["", "【输出格式】", clean(c["formatO"])]
    for i, (sin, sout) in enumerate(d.get("samples", []), 1):
        lines += ["", f"【样例 {i}】输入", clean(sin), "输出", clean(sout)]
    if c.get("hint"):
        lines += ["", "【说明/提示】", clean(c["hint"])]
    if d.get("tags"):
        names = [x["name"] for x in d["tags"] if isinstance(x, dict)]
        if names:
            lines += ["", "【标签】" + ", ".join(names)]
    return "\n".join(lines) + "\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fails = []
    print(f"--- plan 105: {len(PROBLEMS)} problems ---")
    for pid in PROBLEMS:
        try:
            html = fetch(pid)
            text = dump(pid, html)
            (OUT / f"{pid}.txt").write_text(text, encoding="utf-8")
            nonempty = [x for x in text.splitlines() if x.strip()]
            first = nonempty[0] if nonempty else pid
            print(f"  OK  {first[:60]}")
        except Exception as e:  # noqa: BLE001
            fails.append(pid)
            print(f"  FAIL {pid}: {e}")
        time.sleep(0.3)
    if fails:
        print("FAILED:", fails)
        sys.exit(1)


if __name__ == "__main__":
    main()
