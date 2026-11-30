# ★4タイルの光るエフェクト（依頼9・クロ・2026-11-30）

ガチャ結果のうち ★4 キャラ（`res.rarity === 4`）のタイルだけを光らせる差分。★3・★2 には付かない。
本番（pages-tree/gacha/index.html）は むせ の手元なので、下の **CSS と JS の2か所** をそれぞれの場所に足してください。リポジトリの控え（work/gacha/index.html）に当てた diff も最後に置いた。

## 光り方
- 顔画像の枠の内側に、金色の光がゆっくり強弱する（2.4秒周期）
- 斜めの光の帯がタイルの上を流れる（3.2秒周期）。並び順で0.12秒ずつずらすので、★4が複数出ると順番に光が走る
- 色: 超レジェ＝濃い金、ピックアップ＝橙、そのほかの★4＝金
- 既存の枠色（cat-super の金枠・cat-pickup の橙枠・cat-legend の金系枠）には触れず、その**内側**に光の層を重ねるだけ
- 動かすのは opacity と transform だけ（再描画の重い box-shadow のアニメーションはしない）ので、30連などで多数光っても軽い
- `prefers-reduced-motion: reduce` のときは、点滅と光の帯を止め、内側の金の光を出したまま静止（★4だと分かる状態は残す）

## どこに付くか
- 本番の新しいタイル（`.gtile` の中に `.gfacewrap`＝顔画像の正方形、その下に `.gname`）では、**`.gfacewrap` に** `.star4-glow` が付く → 顔画像だけが光り、名前の部分は光らない
- `.gfacewrap` が無い古い形（リポジトリの控え）では、タイル全体に付く
- 光の層は `pointer-events:none` なので、画像・名前のリンクはそのまま押せる

## 1. CSS（`.gtile.cat-legend{...}` の行のすぐ後ろに足す）
```css
  /* ★4キャラのタイルだけを光らせる（依頼9）。顔画像の枠（本番は .gfacewrap、無ければタイル全体）に .star4-glow を付ける。
     既存の枠色（cat-super／cat-pickup／cat-legend）には触れず、内側に光の層を重ねる。opacity と transform だけを動かすので多数でも軽い */
  .star4-glow{position:relative;isolation:isolate}
  .star4-glow::before,.star4-glow::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:inherit;z-index:2}
  .star4-glow::before{
    box-shadow:inset 0 0 0 2px rgba(255,226,120,.95),inset 0 0 14px 4px var(--glow,rgba(255,196,40,.85));
    animation:star4Pulse 2.4s ease-in-out infinite;animation-delay:var(--glow-delay,0s)
  }
  .star4-glow::after{
    background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.0) 38%,rgba(255,246,200,.75) 50%,rgba(255,255,255,0) 62%,transparent 70%);
    transform:translateX(-130%);
    animation:star4Shine 3.2s ease-in-out infinite;animation-delay:var(--glow-delay,0s)
  }
  .gtile.cat-pickup .star4-glow,.gtile.cat-pickup.star4-glow{--glow:rgba(255,136,30,.9)}
  .gtile.cat-super .star4-glow,.gtile.cat-super.star4-glow{--glow:rgba(255,206,40,.95)}
  @keyframes star4Pulse{0%,100%{opacity:.45}50%{opacity:1}}
  @keyframes star4Shine{0%{transform:translateX(-130%)}38%{transform:translateX(130%)}100%{transform:translateX(130%)}}
  @media (prefers-reduced-motion: reduce){
    .star4-glow::before{animation:none;opacity:.85}
    .star4-glow::after{animation:none;display:none}
  }
```
- 本番の `.gfacewrap` に `overflow:hidden` と角丸が付いていれば、光の帯もその形で切り取られる（付いていない場合は `.star4-glow{overflow:hidden}` を足すと帯がはみ出さない）

## 2. JS（`buildTile(res, idx)` の最後、`return tile;` の直前に足す）
```js
    // ★4だけ光らせる（依頼9）。顔画像の枠があればそこに、無ければタイル全体に付ける。
    // 光の帯が流れるタイミングを並び順で少しずつずらす（一斉に光るより「当たった」感が出る）
    if (res.rarity === 4){
      var glowHost = tile.querySelector(".gfacewrap") || tile;
      glowHost.classList.add("star4-glow");
      glowHost.style.setProperty("--glow-delay", ((idx || 0) % 10) * 0.12 + "s");
    }
```
- `.gfacewrap` を作り終えた後（`tile` に中身を入れた後）で実行されていればよい

## 確認したこと（Playwright・Chromium・スマホ画面）
- リポジトリの控えに当てて超フェスで11回を引く → ★4の2体だけに `.star4-glow` が付き、`::before` が star4Pulse、`::after` が star4Shine で動く。★3・★2 には付かない。ページのエラーなし
- 本番と同じ形（`.gtile > .gfacewrap + .gname`）のタイルを作って同じ処理をかける → 顔画像の部分だけが光り、名前の部分は光らない。cat-super／cat-pickup の枠色はそのまま
- 動きを減らす設定（prefers-reduced-motion: reduce）→ アニメーションなし、内側の光は不透明度0.85で静止、光の帯は非表示

## リポジトリの控えに当てた差分
```diff
--- a/gacha/index.html
+++ b/gacha/index.html
@@ -339,6 +339,27 @@
   .gtile.cat-super{border-color:#ffcf3f;box-shadow:0 0 0 2px rgba(255,180,0,.45),0 6px 16px rgba(255,150,0,.35)}
   .gtile.cat-pickup{border-color:#ff8a2a;box-shadow:0 0 0 2px rgba(255,122,26,.45),0 6px 16px rgba(255,122,26,.35)}
   .gtile.cat-legend{border-color:rgba(245,168,0,.75)}
+  /* ★4キャラのタイルだけを光らせる（依頼9）。顔画像の枠（本番は .gfacewrap、無ければタイル全体）に .star4-glow を付ける。
+     既存の枠色（cat-super／cat-pickup／cat-legend）には触れず、内側に光の層を重ねる。opacity と transform だけを動かすので多数でも軽い */
+  .star4-glow{position:relative;isolation:isolate}
+  .star4-glow::before,.star4-glow::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:inherit;z-index:2}
+  .star4-glow::before{
+    box-shadow:inset 0 0 0 2px rgba(255,226,120,.95),inset 0 0 14px 4px var(--glow,rgba(255,196,40,.85));
+    animation:star4Pulse 2.4s ease-in-out infinite;animation-delay:var(--glow-delay,0s)
+  }
+  .star4-glow::after{
+    background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.0) 38%,rgba(255,246,200,.75) 50%,rgba(255,255,255,0) 62%,transparent 70%);
+    transform:translateX(-130%);
+    animation:star4Shine 3.2s ease-in-out infinite;animation-delay:var(--glow-delay,0s)
+  }
+  .gtile.cat-pickup .star4-glow,.gtile.cat-pickup.star4-glow{--glow:rgba(255,136,30,.9)}
+  .gtile.cat-super .star4-glow,.gtile.cat-super.star4-glow{--glow:rgba(255,206,40,.95)}
+  @keyframes star4Pulse{0%,100%{opacity:.45}50%{opacity:1}}
+  @keyframes star4Shine{0%{transform:translateX(-130%)}38%{transform:translateX(130%)}100%{transform:translateX(130%)}}
+  @media (prefers-reduced-motion: reduce){
+    .star4-glow::before{animation:none;opacity:.85}
+    .star4-glow::after{animation:none;display:none}
+  }
   .gtile .gface{
     display:block;width:100%;height:100%;object-fit:cover;object-position:top center;
     background:rgba(255,255,255,.12);
@@ -1973,6 +1994,13 @@
     } else {
       tile.appendChild(content);
     }
+    // ★4だけ光らせる（依頼9）。顔画像の枠があればそこに、無ければタイル全体に付ける。
+    // 光の帯が流れるタイミングを並び順で少しずつずらす（一斉に光るより「当たった」感が出る）
+    if (res.rarity === 4){
+      var glowHost = tile.querySelector(".gfacewrap") || tile;
+      glowHost.classList.add("star4-glow");
+      glowHost.style.setProperty("--glow-delay", ((idx || 0) % 10) * 0.12 + "s");
+    }
     return tile;
   }
 
```
