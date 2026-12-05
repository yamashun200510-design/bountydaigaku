# サイト自動監査 差分レポート（2026-12-06・依頼37・クロ）

`python3 tools/site-audit.py` を2026-12-05 23時台（日本時間）に再実行し、前回（`work/site-audit-2026-12-03.md`）と比べた。修正はしていない（反映は むせ）。スクリプトは変更なし（不具合は見つからなかった）。

## まとめ
| 項目 | 前回 | 今回 | 変化 |
|---|---|---|---|
| 1. 顔画像の欠落 | 0 | 0 | ― |
| 2. 内部リンク切れ | 0 | 0 | ― |
| 3. title・meta description の欠落と重複 | 0 | 0 | ― |
| 4. Tierバッジとランキングの整合 | 0（要確認12体） | 0（要確認12体） | 変化なし（学長判断待ち。材料は `work/decision-tier-outliers.md`） |
| 5. 入力ツールのリストの整合 | 0 | 0 | ― |
| 読めなかったページ | 0 | 0 | ― |

## 新しく見つかった不整合
- 監査スクリプトの5項目では **0件**（サイトマップ 383ページ、キャラページ 373）

## 依頼23で「残り」だった3点の今
| 項目 | 前回 | 今回 |
|---|---|---|
| CTが「未確認」のキャラページ | 348ページ | **346ページ**（ドリー・ブロギーの2体が埋まった。残りは `work/char-ct-priority-list.md` の材料で埋められる） |
| パシフィスタマークⅢの見出しの崩れ | 特性の文の最後に「キャラ特性2」がくっついていた | **直った**（「キャラ特性2」が独立した見出しになっている） |
| ドリー・ブロギーの12/2調整の反映 | 未反映（調整前のまま） | **反映済み**（下の表） |

### ドリー・ブロギーの反映の確認（`work/balance-adjust-2026-12.md` の調整後の値と照合）
| キャラ | 項目 | サイトの今 | 調整後の値 | 判定 |
|---|---|---|---|---|
| ドリー | スキル1 | 威力538／800・CT 33秒 | 538／800・33秒 | 一致 |
| ドリー | スキル2 | 固定ダメージ3500・CT 22秒 | 3500・22秒 | 一致 |
| ドリー | 特性 | スキル1のCTを20%短縮 | 20% | 一致 |
| ブロギー | スキル1 | 威力538／730・CT 32秒 | 538／730・32秒 | 一致 |
| ブロギー | スキル2 | 攻撃力30%減少・CT 26秒 | 30%・26秒 | 一致 |
| ブロギー | 特性 | 防御力30%ずつ増加／回復5%／奪取速度50%減少 | 30%／5%／50% | 一致 |

- 補足: `work/char-ct-priority-list.md` の12/4追記に「ブロギーはCTの変更なし」と書いたが、これは誤り。`work/balance-adjust-2026-12.md` のとおりブロギーもスキル1が 37秒→32秒 に変わっている（サイトの32秒が正しい）。優先リストの該当行を今回あわせて訂正した

## 数え方のメモ
- 「CT未確認」は、キャラページの本文に「CT 未確認」（間にスペースあり・なし両方）が1つでもあるページを数えた。373ページを取得して機械的に数えた

---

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
