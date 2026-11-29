# SNSカード（バウンティ大学）

X・Instagram・Facebook 共通の 1080×1080 の画像カード。2026-11-29 に学長OKのデザイン（カラフル×クール版）。

## 中身
- `card.py`: カードを作るスクリプト（Python + Pillow）
  - `chara(...)`: 今日の1キャラ（顔・Tier・点数・属性/スタイル・名前・コメント）
  - `gacha(...)`: ガチャ速報（ピックアップの顔を並べる）
- `samples/`: 見本画像。ガチャの見本はREDシャンクス復刻で作ったデザイン見本で、本番用ではない

## 素材
- 顔写真: サイトのキャラ個別ページの `face.jpg`（https://bountydaigaku.com/characters/<slug>/face.jpg）
- コメント・点数: `work/evaluations.md`
- ロゴ・属性×スタイルアイコン（むせ作・2026-11-29共有）: `brand/` に置いて使う
  - https://bountydaigaku.com/assets/logo/logo-mark.png（上の帯の左）
  - https://bountydaigaku.com/assets/attr-style/icon-{red|blue|green|white|black}-{attacker|getter|defender}.png（顔写真の右下）
  - スタイル変化キャラ（SC）はアイコンのスタイルを指定する（例: 覚醒ルッチ＝getter、ニカボニー＝attacker）
- フォント（リポジトリには入れていない・どちらもOFLで無料）
  - Dela Gothic One: https://raw.githubusercontent.com/google/fonts/main/ofl/delagothicone/DelaGothicOne-Regular.ttf
  - Noto Sans JP: https://raw.githubusercontent.com/google/fonts/main/ofl/notosansjp/NotoSansJP%5Bwght%5D.ttf
  - `card.py` と同じ場所の `fonts/` に置いて使う

## デザインの決まりごと
- 「今日の1キャラ」に通し番号は付けない（2026-11-29 学長判断）
- 背景は暗い紺。差し色はネオン系
- Tierはランクごとに色を変える（SS＝金→ピンク、S+＝金→オレンジ、S＝ミント→青、A＝紫…）
- 顔の枠・名前の下線は「属性の色 → Tierの色」のグラデーション
- 見出し（Tier・点数・名前）は Dela Gothic One、本文は Noto Sans JP
- 他サイトの画像・文章は使わない。キャラの顔はサイトの図鑑と同じものだけ

## 未決定（学長判断待ち）
- 今日の1キャラを流す順番（点数順・ランダム・環境キャラ優先）
- Instagram / Facebook のアカウント
- X の投稿方法（APIで自動 or むせの文をコピペ）
- 顔写真が無いキャラ（エメト・パシフィスタマークⅢ など）の扱い
