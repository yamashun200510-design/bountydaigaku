# サイト自動監査レポート（2026-12-01）

`python3 tools/site-audit.py` で作成。対象: https://bountydaigaku.com（サイトマップの 383 ページ、うちキャラページ 373）。本番は読むだけで、何も変更していない。修正は むせ が本番（pages-tree）で行う。

## まとめ
| 項目 | 件数 |
|---|---|
| 1. キャラページの顔画像の欠落 | 0 |
| 2. 内部リンク切れ | 0 |
| 3. title・meta description の欠落と重複 | 6 |
| 4. Tierバッジと承認済みランキングの整合 | 0 |
| 5. 入力ツールの埋め込みリストの整合 | 0 |
| （参考）読めなかったページ | 0 |

## 1. キャラページの顔画像の欠落
- 問題なし

## 2. 内部リンク切れ
- 問題なし

## 3. title・meta description の欠落と重複
- https://bountydaigaku.com/ … meta description が無い
- https://bountydaigaku.com/characters/ … meta description が無い
- https://bountydaigaku.com/ranking/ … meta description が無い
- https://bountydaigaku.com/news/ … meta description が無い
- https://bountydaigaku.com/evaluation/ … meta description が無い
- meta description の重複（5ページ）「クマシー（スリラーバーク海賊団）のステータス、特性、生成メダルをまとめた個別ペー…」: https://bountydaigaku.com/characters/gr5-kumacy-face-green/、https://bountydaigaku.com/characters/gr5-kumacy-face-black/、https://bountydaigaku.com/characters/gr5-kumacy-face-white/、https://bountydaigaku.com/characters/gr5-kumacy-face-red/、https://bountydaigaku.com/characters/gr5-kumacy-face-blue/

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
