#!/usr/bin/env python3
"""Apply the gacha usability fixes to Muse's canonical pages-tree.

Run with --check first. No network access or deploy is performed.
Only gacha/index.html is changed, and only when all markers match.
"""
import argparse
from pathlib import Path
import tempfile

EDITS = (
    (
        '  #resultPanel:focus{outline:none}',
        '  #resultPanel:focus-visible,#gachaActions:focus-visible{outline:3px solid var(--blue);outline-offset:3px}\n'
        '  #gachaActions{scroll-margin-top:12px}',
    ),
    (
        '<div class="gacha-actions" id="gachaActions">',
        '<div class="gacha-actions" id="gachaActions" role="group" aria-label="ガチャ操作" tabindex="-1">',
    ),
    (
        '    allStats[currentBanner] = blankStats();\n'
        '    saveStats();\n'
        '    renderStats();\n'
        '  });',
        '    if (!window.confirm("このバナーのガチャ記録を削除しますか？削除した記録は元に戻せません。")) return;\n'
        '    allStats[currentBanner] = blankStats();\n'
        '    saveStats();\n'
        '    renderStats();\n'
        '  });',
    ),
    (
        '    if (window.scrollTo) window.scrollTo({ top:0, behavior:"smooth" });',
        '    var actions = document.getElementById("gachaActions");\n'
        '    // 引ける操作がない場合も、説明とリセットのあるパネルに戻れるようにする。\n'
        '    var target = actions.querySelector("button:not([hidden]):not([disabled])")\n'
        '      ? actions : document.getElementById("btnReset");\n'
        '    target.focus({ preventScroll:true });\n'
        '    target.scrollIntoView({ block:"start", behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });',
    ),
)


def transform(original):
    previous = original
    for before, after in EDITS:
        if previous.count(after) == 1:
            continue
        if previous.count(before) != 1:
            raise ValueError(f"Expected exactly one gacha marker: {before.splitlines()[0]}")
        previous = previous.replace(before, after, 1)
    return previous


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages_tree", type=Path)
    parser.add_argument("--check", action="store_true", help="test all markers without writing")
    args = parser.parse_args()
    path = args.pages_tree / "gacha" / "index.html"
    try:
        original = path.read_bytes().decode("utf-8")
        newline = "\r\n" if "\r\n" in original else "\n"
        modified = transform(original.replace("\r\n", "\n")).replace("\n", newline)
        if modified == original:
            print(f"Already applied: {path}")
        elif args.check:
            print(f"Ready to apply: {path}")
        else:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as output:
                temp_path = Path(output.name)
                try:
                    output.write(modified.encode("utf-8"))
                    output.close()
                    temp_path.chmod(path.stat().st_mode & 0o777)
                    temp_path.replace(path)
                finally:
                    temp_path.unlink(missing_ok=True)
            print(f"Updated: {path}")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Not applied: {exc}\n")


if __name__ == "__main__":
    main()
