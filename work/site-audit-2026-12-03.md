# サイト自動監査 差分レポート（2026-12-03・依頼23・クロ）

`python3 tools/site-audit.py` を2026-12-02 23時台（日本時間）に再実行し、前回（`work/site-audit-2026-12-02.md`）と比べた。修正はしていない（反映は むせ）。スクリプトは変更なし（不具合は見つからなかった）。

## まとめ
| 項目 | 前回 | 今回 | 変化 |
|---|---|---|---|
| 1. 顔画像の欠落 | 0 | 0 | ― |
| 2. 内部リンク切れ | 0 | 0 | ― |
| 3. title・meta description の欠落と重複 | 6 | **0** | **6件とも直った** |
| 4. Tierバッジとランキングの整合 | 0（要確認12体） | 0（要確認12体） | 変化なし（学長判断待ち。材料は `work/decision-tier-outliers.md`） |
| 5. 入力ツールのリストの整合 | 0 | 0 | ― |
| 読めなかったページ | 0 | 0 | ― |

## 前回から直ったもの
- meta description が無かった5ページ（トップ・/characters/・/ranking/・/news/・/evaluation/）に説明文が入った
- クマシー5ページの meta description の重複が解消
- （監査スクリプトの対象外だが、手で確認）ルフィ（エッグヘッド）のスキル2のCTが 35秒→**33秒** に直った（依頼14の指摘）
- （同）ロズワード聖メダルの効果文から太字用の記号「**」が消えた（依頼15の指摘）

## 新しく見つかった不整合
- 監査スクリプトの5項目では **0件**

## まだ残っているもの（手で確認・前回までの依頼の指摘）
- CTが「未確認」のキャラページ: **348ページのまま**（材料: `work/char-ct-from-kamigame.json`。ドリー・ブロギーの2体は調整前の値なので `work/balance-adjust-2026-12.md` の値を使う）
- パシフィスタマークⅢのページ: 特性の文の最後に見出しの「キャラ特性2」がくっついたまま（依頼14）
- ドリー・ブロギーのページ: 12/2 14:00のバランス調整がまだ反映されていない（特性・CTとも調整前のまま。材料は `work/balance-adjust-2026-12.md`）
- メダル: ステューシー（CP9）メダルなど8種がまだ無い（依頼15）。効果文の食い違い3種は学長判断待ち（`work/decision-medal-text.md`）

## 今回の監査結果（そのまま）
`python3 tools/site-audit.py` で作成。対象: https://bountydaigaku.com（サイトマップの 383 ページ、うちキャラページ 373）。本番は読むだけで、何も変更していない。修正は むせ が本番（pages-tree）で行う。

## まとめ
| 項目 | 件数 |
|---|---|
| 1. キャラページの顔画像の欠落 | 0 |
| 2. 内部リンク切れ | 0 |
| 3. title・meta description の欠落と重複 | 0 |
| 4. Tierバッジと承認済みランキングの整合 | 0 |
| 5. 入力ツールの埋め込みリストの整合 | 0 |
| （参考）読めなかったページ | 0 |

## 1. キャラページの顔画像の欠落
- 問題なし

## 2. 内部リンク切れ
- 問題なし

## 3. title・meta description の欠落と重複
- 問題なし

## 4. Tierバッジと承認済みランキングの整合
- ランキングの体数: SS 4体、S+ 3体、S 3体、A 3体（承認済み: SS4／S+3／S3／A3）
- 参考: ランキングに載っていないキャラのページのTierバッジ: ランク外 197、A- 101、B 49、A 11、S- 1、S 1
- 要確認（12件）: ランキングのTier表に載っていないのに、ページで「学長の判定」がSS〜Aになっているキャラ。評価の点数から自動で出ているバッジと思われる。Tier表に載せるか、ページの表記を変えるか（例: 「評価点からの目安」）は学長の判断
  - https://bountydaigaku.com/characters/borsalino-amano-murakumo-face-red/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/chopper-egghead-white/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/doll-black/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/emeth-face-red/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/gr5-kyros-face-green/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/newgate-white/ … ページのバッジは「S」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/pacifista-mark3-face-green/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/rob-lucci-black/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/teach-black-black/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/uta-halloween-black/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/yamato-okuchi-face-blue/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
  - https://bountydaigaku.com/characters/zoro-sanji-ryoyoku-face-blue/ … ページのバッジは「A」だが、ランキングのTier表には載っていない
- 問題なし

## 5. 入力ツールの埋め込みリストの整合
- 恒常リストにだけある名前: ドール（シミュレーター控えには無い）
- 問題なし

## （参考）読めなかったページ
- 問題なし
