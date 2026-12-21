#!/usr/bin/env python3
"""Apply the four Bounty University UX fixes to the real Pages source tree."""
import argparse
import json
import re
from pathlib import Path

PATHS = ("index.html", "gacha/index.html", "medal/index.html", "characters/index.html")


def one(page, before, after):
    count = page.count(before)
    if count != 1:
        raise ValueError(f"Expected exactly one match, got {count}: {before[:120]!r}")
    return page.replace(before, after, 1)


def count_characters(page):
    found = re.search(r'\bvar\s+CHARS\s*=\s*(?=\[)', page)
    if not found:
        raise ValueError("Character source array CHARS was not found")
    items, _ = json.JSONDecoder().raw_decode(page[found.end():])
    if not isinstance(items, list) or not items or not all(
        isinstance(item, dict) and item.get("name") for item in items
    ):
        raise ValueError("CHARS is not a populated character list")
    return len(items)


def homepage(page, count):
    if 'aria-label="よく使う攻略ツール"' not in page:
        page = one(page, '</div></nav>\n\n<header class="hero">', '''</div></nav>
<div class="quick-tools wrap" role="group" aria-label="よく使う攻略ツール">
  <a class="btn btn-red" href="/gacha/">ガチャを試す</a>
  <a class="btn btn-accent" href="/medal/">メダルを組む</a>
  <a class="btn btn-ghost" href="/characters/">キャラを探す</a>
</div>

<header class="hero">''')
        page = one(page, '.hero-cta{display:flex;', '''.quick-tools{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding-top:10px;padding-bottom:4px}
.quick-tools .btn{min-width:0;min-height:44px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.25}
@media(max-width:480px){.quick-tools{gap:6px}.quick-tools .btn{padding:8px 4px;font-size:clamp(11px,3.4vw,14px)}}
.hero-cta{display:flex;''')
        page = one(page, '各機能は専用サイトに分離済みです。このポータルにはシミュレーターや一覧の埋め込みはありません。最終更新：2026年10月29日', '各ツールや一覧は、上のボタンや講義一覧から開けます。開催情報の確認日は、開催中ガチャ欄に表示しています。')
        page = one(page, '全STEPダイヤ50個で11回引ける4ステップ式で、', '1ステップ：ダイヤ50個で11連／1周：ダイヤ200個で44連。')
    for pattern, replacement in (
        (r'<b>\d+体</b><span>一覧の収録キャラ ※専用サイト</span>', f'<b>{count}体</b><span>一覧の収録キャラ ※専用サイト</span>'),
        (r'全\d+体 ／ 最大ステータス', f'全{count}体 ／ 最大ステータス'),
    ):
        page, changed = re.subn(pattern, replacement, page)
        if changed != 1:
            raise ValueError(f"Character count marker {pattern!r}: {changed} matches")
    return page


def gacha(page):
    if "1周：ダイヤ200個で44連" in page:
        if page.count("1周：ダイヤ200個で44連") != 3:
            raise ValueError("Partial gacha edit detected")
        return page
    cost = "1ステップ：ダイヤ50個で11連／1周：ダイヤ200個で44連"
    for before, after in (
        ("全STEPダイヤ50個の4ステップ式です", f"4ステップ式です。{cost}"),
        ("全STEPダイヤ50個で11回ガチャを回し、STEP4の次", f"{cost}。STEP4の次"),
        ("4ステップ式です（全STEPダイヤ50個・11回、最大3周目まで。", f"4ステップ式です（{cost}、最大3周目まで。"),
    ):
        page = one(page, before, after)
    return page


def medal(page):
    if 'aria-label="目的から編成を選ぶ"' in page:
        return page
    notice = re.search(r'  <div class="event-ended-bar" role="note">.*?\n  </div>\n\n', page, re.S)
    presets = re.search(r'    <div class="preset-row">.*?\n    </div>\n\n', page, re.S)
    if not notice or not presets:
        raise ValueError("Medal notice or preset row not found")
    original = presets.group()
    row = '''    <div class="preset-row" role="group" aria-label="目的から編成を選ぶ">
      <span class="preset-label">目的から編成を選ぶ</span>
      <button class="preset" data-preset="nika" type="button">旗を取りたい（ニカ奪取）</button>
      <button class="preset" data-preset="gorosei" type="button">五老星で組みたい</button>
      <button class="preset" data-preset="shanks" type="button">神避シャンクスで使いたい</button>
    </div>
'''
    page = one(page, notice.group(), "")
    page = one(page, original, notice.group())
    page = one(page, '    <div class="slots" id="slots"></div>', row + '    <div class="slots" id="slots"></div>\n    <button class="preset ghost" data-preset="clear" type="button">全部外す</button>')
    page = one(page, '  .preset-row .preset-label{font-weight', '  .sim-box > .preset-row{margin:0 0 12px}\n  .sim-box > .slots + .preset{margin-top:8px}\n  .preset-row .preset-label{font-weight')
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages_tree", type=Path)
    parser.add_argument("--check", action="store_true", help="Validate and report without writing")
    args = parser.parse_args()
    files = [args.pages_tree / item for item in PATHS]
    originals = [f.read_bytes().decode("utf-8") for f in files]
    count = count_characters(originals[3])
    updated = [homepage(originals[0], count), gacha(originals[1]), medal(originals[2])]
    changed = [i for i, page in enumerate(updated) if page != originals[i]]
    for i in changed:
        if not args.check:
            files[i].write_bytes(updated[i].encode("utf-8"))
    print(f"Characters: {count}; {'would update' if args.check else 'updated'}: " +
          (", ".join(PATHS[i] for i in changed) or "none"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as err:
        raise SystemExit(f"Could not apply: {err}") from err
