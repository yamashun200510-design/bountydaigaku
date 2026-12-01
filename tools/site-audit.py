#!/usr/bin/env python3
"""バウンティ大学 サイト自動監査（依頼16・クロ作成 2026-12-01）

公開中のサイト（https://bountydaigaku.com）を巡回して、次の5点を調べ、Markdown のレポートを書き出す。
  1. キャラ個別ページの顔画像（face.jpg）の欠落
  2. 内部リンク切れ（ページ・画像・スクリプトなど、サイト内を指すもの）
  3. <title> と meta description の欠落・重複
  4. キャラページのTierバッジと、承認済みランキング（SS4／S+3／S3／A3）の整合
  5. 入力ツール（tools/rates-input.html）の埋め込みリストと characters-list.md・シミュレーター控えの整合

使い方（リポジトリのルートで）:
  python3 tools/site-audit.py                      # work/site-audit-<今日の日付>.md に出力
  python3 tools/site-audit.py --out work/x.md      # 出力先を指定
  python3 tools/site-audit.py --limit 20           # 試し流し（キャラページを20件だけ）

外部ライブラリは使わない（Python 3.8+ と curl だけ）。本番のページは読むだけで、何も書き換えない。
"""
import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

SITE = "https://bountydaigaku.com"
ROOT = Path(__file__).resolve().parent.parent
APPROVED = {"SS": 4, "S+": 3, "S": 3, "A": 3}  # 学長承認の最強ランキングの体数（2026-11-29）


def fetch(url, body=True):
    """(status, content_type, text or None)。通信の失敗（0）と 5xx は1回だけやり直す。"""
    res = _fetch(url, body)
    if res[0] == 0 or res[0] >= 500:
        res = _fetch(url, body)
    return res


def _fetch(url, body=True):
    """curl を使う（環境のプロキシ設定をそのまま使うため）。"""
    args = ["curl", "-sL", "-m", "40", "-A", "bountydaigaku-site-audit/1.0", "-w", "\n%{http_code} %{content_type}"]
    if not body:
        args += ["-o", "/dev/null"]
    args.append(url)
    r = subprocess.run(args, capture_output=True)
    out = r.stdout.decode("utf-8", "replace")
    head, _, tail = out.rpartition("\n")
    parts = tail.split(" ", 1)
    code = int(parts[0]) if parts[0].isdigit() else 0
    ctype = parts[1] if len(parts) > 1 else ""
    return code, ctype, (head if body else None)


def is_html(ctype):
    return "text/html" in ctype


def strip_data(s):
    return re.sub(r"data:[a-z]+/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+", "data:…", s)


def page_meta(text):
    t = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
    d = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']', text, re.I)
    return (html.unescape(t.group(1).strip()) if t else None, html.unescape(d.group(1).strip()) if d else None)


def internal_refs(page_url, text):
    text = strip_data(text)
    refs = set()
    for m in re.finditer(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', text, re.I):
        u = html.unescape(m.group(1).strip())
        if not u or u.startswith(("data:", "mailto:", "tel:", "javascript:", "#")) or "'+" in u or "+'" in u or "{" in u:
            continue
        full = urljoin(page_url, u).split("#")[0]
        if urlparse(full).netloc == urlparse(SITE).netloc:
            refs.add(full)
    return refs


def gacha_pool_names():
    g = (ROOT / "work" / "gacha" / "index.html").read_text(encoding="utf-8")
    pool = json.loads(re.search(r"var FES_POOL = (\{.*?\});\n", g).group(1))
    return [e["n"] for e in pool["legend"]], [e["n"] for e in pool["normal"]]


def tool_lists():
    t = (ROOT / "tools" / "rates-input.html").read_text(encoding="utf-8")
    get = lambda n, o="[", c="]": json.loads(re.search(r"var " + n + r" = (\%s.*?\%s);" % (o, c), t).group(1))
    return get("ALL_CHARS"), get("POOL_LEGEND"), get("POOL_STANDARD"), get("POOL_ALIAS", "{", "}")


def characters_list():
    rows = []
    for line in (ROOT / "work" / "characters-list.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"- (\S+) \| (.+?) \| (\S+) \| (\S+)", line.strip())
        if m:
            rows.append((m.group(1), m.group(2), m.group(3), m.group(4)))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--limit", type=int, default=0, help="キャラページの件数を絞る（試し流し用）")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    today = dt.date.today().isoformat()
    out = Path(a.out) if a.out else ROOT / "work" / f"site-audit-{today}.md"

    # ---- ページ一覧（サイトマップ）----
    code, _, sm = fetch(SITE + "/sitemap.xml")
    pages = re.findall(r"<loc>([^<]+)</loc>", sm or "")
    chars = [p for p in pages if "/characters/" in p and p.rstrip("/") != SITE + "/characters"]
    others = [p for p in pages if p not in chars]
    if a.limit:
        chars = chars[: a.limit]
    pages = others + chars
    print(f"pages: {len(pages)} (characters {len(chars)})", file=sys.stderr)

    # ---- 各ページの取得 ----
    got = {}
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for url, res in zip(pages, ex.map(fetch, pages)):
            got[url] = res

    findings = collections.defaultdict(list)
    titles, descs = collections.defaultdict(list), collections.defaultdict(list)
    refs = collections.defaultdict(set)
    badge = {}
    for url, (code, ctype, text) in got.items():
        if code != 200 or not is_html(ctype):
            findings["page"].append(f"{url} … ステータス {code} {ctype}")
            continue
        t, d = page_meta(text)
        if not t:
            findings["meta"].append(f"{url} … <title> が無い")
        else:
            titles[t].append(url)
        if not d:
            findings["meta"].append(f"{url} … meta description が無い")
        else:
            descs[d].append(url)
        for r in internal_refs(url, text):
            refs[r].add(url)
        if url in chars:
            m = re.search(r'class="tier-badge[^"]*">([^<]+)<', text)
            badge[url] = m.group(1).strip() if m else None
    for t, us in titles.items():
        if len(us) > 1:
            findings["meta"].append(f"<title> の重複（{len(us)}ページ）「{t}」: " + "、".join(us[:6]) + (" …" if len(us) > 6 else ""))
    for d, us in descs.items():
        if len(us) > 1:
            findings["meta"].append(f"meta description の重複（{len(us)}ページ）「{d[:40]}…」: " + "、".join(us[:6]) + (" …" if len(us) > 6 else ""))

    # ---- 1. 顔画像 ----
    face_urls = [c.rstrip("/") + "/face.jpg" for c in chars]
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for u, (code, ctype, _) in zip(face_urls, ex.map(lambda u: fetch(u, False), face_urls)):
            if code != 200 or "image" not in ctype:
                findings["face"].append(f"{u} … {code} {ctype}（画像ではない）")

    # ---- 2. 内部リンク ----
    targets = sorted(r for r in refs if r not in got)
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for u, (code, ctype, _) in zip(targets, ex.map(lambda u: fetch(u, False), targets)):
            path = urlparse(u).path
            looks_file = bool(re.search(r"\.(jpg|jpeg|png|webp|gif|svg|js|css|json|ico)$", path, re.I))
            bad = code != 200 or (looks_file and is_html(ctype))
            if bad:
                srcs = sorted(refs[u])
                findings["link"].append(f"{u} … {code} {ctype}（リンク元: " + "、".join(srcs[:3]) + (f" ほか{len(srcs)-3}件" if len(srcs) > 3 else "") + "）")

    # ---- 4. Tier ----
    rk = got.get(SITE + "/ranking/")
    ranking = {}
    if rk and rk[2]:
        for block in re.findall(r'<div class="tier-block">(.*?)</div>\s*</div>', strip_data(rk[2]), re.S):
            lab = re.search(r'class="tier-label[^"]*">([^<]+)<', block)
            for slug in re.findall(r"#char=([a-z0-9-]+)", block):
                ranking[slug] = lab.group(1).strip() if lab else "?"
    cnt = collections.Counter(ranking.values())
    for tier, n in APPROVED.items():
        if cnt.get(tier, 0) != n:
            findings["tier"].append(f"ランキングの {tier} が {cnt.get(tier, 0)}体（承認済みは {n}体）")
    for tier in cnt:
        if tier not in APPROVED:
            findings["tier"].append(f"ランキングに承認外のTier「{tier}」がある（{cnt[tier]}体）")
    for slug, tier in ranking.items():
        url = f"{SITE}/characters/{slug}/"
        if url in badge and badge[url] != tier:
            findings["tier"].append(f"{url} … ページのTierバッジ「{badge[url]}」 ≠ ランキング「{tier}」")
        elif url not in badge and not a.limit:
            findings["tier"].append(f"{url} … ランキングに載っているがキャラページが無い・読めない")
    outside = collections.Counter(v for u, v in badge.items() if u.rstrip("/").rsplit("/", 1)[-1] not in ranking)
    for u, v in sorted(badge.items()):
        slug = u.rstrip("/").rsplit("/", 1)[-1]
        if slug not in ranking and v in APPROVED:
            findings["tier_note"].append(f"{u} … ページのバッジは「{v}」だが、ランキングのTier表には載っていない")

    # ---- 5. 入力ツール ----
    rows = characters_list()
    try:
        allc, tl, ts, alias = tool_lists()
        fl, fn = gacha_pool_names()
        names_cl = [r[1] for r in rows]
        if len(allc) != len(rows):
            findings["tool"].append(f"ALL_CHARS は {len(allc)}体、characters-list.md は {len(rows)}体")
        dup = collections.Counter(names_cl)
        for i, (r, c) in enumerate(zip(rows, allc)):
            base = c[0] if dup[r[1]] == 1 else re.sub(r"（[^（）]*）$", "", c[0])
            if base != r[1] or c[1] != r[3] or c[2] != r[2]:
                findings["tool"].append(f"ALL_CHARS {i+1}番目「{c[0]}・{c[1]}{c[2]}」 ≠ characters-list「{r[1]}・{r[3]}{r[2]}」")
        if tl != fl:
            findings["tool"].append(f"レジェンダリーの並びがシミュレーター控え（FES_POOL）と違う（ツール{len(tl)}体／控え{len(fl)}体）")
        extra_std = [n for n in ts if n not in fn]
        if [n for n in ts if n in fn] != fn:
            findings["tool"].append(f"恒常の並びがシミュレーター控え（FES_POOL）と違う（ツール{len(ts)}体／控え{len(fn)}体）")
        for n in extra_std:
            findings["tool_note"].append(f"恒常リストにだけある名前: {n}（シミュレーター控えには無い）")
        alln = {c[0] for c in allc}
        for k, v in alias.items():
            if k not in tl and k not in ts:
                findings["tool"].append(f"POOL_ALIAS のキー「{k}」が範囲リストに無い")
            if v not in alln:
                findings["tool"].append(f"POOL_ALIAS の値「{v}」が ALL_CHARS に無い")
        unmapped = [n for n in tl + ts if n not in alias and n not in alln]
        for n in unmapped:
            findings["tool"].append(f"範囲リストの「{n}」が ALL_CHARS とも POOL_ALIAS とも結び付いていない（ピックアップの自動除外が効かない）")
    except Exception as e:  # ファイルが無い・形式が変わった
        findings["tool"].append(f"入力ツールの読み取りに失敗: {e}")

    # ---- レポート ----
    L = [f"# サイト自動監査レポート（{today}）", "",
         f"`python3 tools/site-audit.py` で作成。対象: {SITE}（サイトマップの {len(pages)} ページ、うちキャラページ {len(chars)}）。"
         "本番は読むだけで、何も変更していない。修正は むせ が本番（pages-tree）で行う。", ""]
    sections = [("face", "1. キャラページの顔画像の欠落"), ("link", "2. 内部リンク切れ"), ("meta", "3. title・meta description の欠落と重複"),
                ("tier", "4. Tierバッジと承認済みランキングの整合"), ("tool", "5. 入力ツールの埋め込みリストの整合"), ("page", "（参考）読めなかったページ")]
    L.append("## まとめ")
    L.append("| 項目 | 件数 |")
    L.append("|---|---|")
    for k, name in sections:
        L.append(f"| {name} | {len(findings[k])} |")
    L.append("")
    for k, name in sections:
        L.append(f"## {name}")
        if k == "tier":
            L.append(f"- ランキングの体数: " + "、".join(f"{t} {cnt.get(t,0)}体" for t in APPROVED) + "（承認済み: SS4／S+3／S3／A3）")
            if outside:
                L.append("- 参考: ランキングに載っていないキャラのページのTierバッジ: " + "、".join(f"{t or 'バッジなし'} {n}" for t, n in outside.most_common()))
        if k == "tier" and findings["tier_note"]:
            L.append(f"- 要確認（{len(findings['tier_note'])}件）: ランキングのTier表に載っていないのに、ページで「学長の判定」がSS〜Aになっているキャラ。評価の点数から自動で出ているバッジと思われる。Tier表に載せるか、ページの表記を変えるか（例: 「評価点からの目安」）は学長の判断")
            L += ["  - " + x for x in findings["tier_note"]]
        if k == "tool" and findings["tool_note"]:
            L += ["- " + x for x in findings["tool_note"]]
        L += (["- " + x for x in findings[k]] if findings[k] else ["- 問題なし"])
        L.append("")
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"wrote {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
