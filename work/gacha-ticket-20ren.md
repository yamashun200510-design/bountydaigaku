# チケットガチャ（20連）の実装案（依頼5・クロ・2026-11-29）

> **【使わない】2026-11-29 学長確認**: エメト＆パシフィスタマークⅢのチケットガシャは、ゲーム内では「チケット1枚で10回・★4確定1枠」。この案のもとにした神ゲー攻略の「20連・最後の1枠がピックアップ各30%」はゲーム内と違っていた。むせの実装済みデータ（依頼7の実例2）が正しいので、この差分は当てないこと。将来、本当に20連のチケットガチャが来たときの参考として残す。

対象は今開催中の「バウンティフェス【エメト＆パシフィスタマークⅢ】」のチケット版。
`work/gacha/index.html`（2026-11-29時点）に組み込んで、ブラウザで動作と確率を確認済みの差分を下に置く。むせはこの差分をそのまま本実装に当てられる。

## 仕様（事実データ）
- チケット1枚で20連（神ゲー攻略「エメト&パシフィスタマークⅢフェスは引くべき？」2026/11/29確認）
- 1〜19回目: ダイヤガチャと同じ排出率（ピックアップ各1%・★4 7%・★3 35%・★2 58%）
- 20回目（最後の1枠）: ピックアップ各30%（計60%）
- **要確認: 最後の1枠の残り40%の中身**は公開情報では分からなかった。下書きでは「ピックアップ以外の★4（EMETH_POOL4）」を仮に置いている（コードに「※要確認」と書いてある）。学長にゲーム内の提供割合表示で確認してもらうのが確実

## 設計
- 新しいバナー `emeth20` を BANNERS に追加（既存の `emeth` はそのまま）。統計・履歴がダイヤ版と混ざらないように別バナーにした
- 1〜19回目は既存の `rollEmeth()` をそのまま使う（`emethReal: true`）
- 20回目は既存の「確定枠」の仕組み（`draw()` の `guaranteeCount` / `guaranteeRoller`）に乗せて、新しい `rollEmeth20Last()` で抽選する。右端（最後）に入るのも既存の確定枠と同じ
- 表示はバナー4（デイリーチケット）と同じ扱い: 1回ボタンなし、消費はチケット枚数、ボタンは「20回ガチャ」
- 結果は5体×4段で並べる
- バナー選択画面に「バナー6（チケット）」のカードを1枚追加（URL: `#/emeth20`）。顔写真が無いので既存のエメトのカードと同じ文字の代替表示

## 確認したこと（Playwright・Chromium）
- `#/emeth20`: ボタンが「20回ガチャ」、1回ボタンは非表示、説明文がチケット用に切り替わる
- 20回引くと 5体×4段・20枚が並ぶ
- 最後の1枠を2万回抽選 → ピックアップ率 59.9%（想定60%）
- 通常枠を20万回抽選 → ピックアップ計2.0%（想定2%）、★4 7.0%（想定7%）
- バナー選択画面のカードは7枚、既存の `#/emeth` は今までどおり「11回ガチャ」で1回ボタンあり
- ページのエラーなし

## 差分（work/gacha/index.html に当てる）
```diff
--- a/gacha/index.html
+++ b/gacha/index.html
@@ -546,6 +546,19 @@
           <span class="sc-go">このバナーを回す →</span>
         </div>
       </a>
+      <a class="select-card" href="#/emeth20">
+        <div class="sc-visual noart"><span class="sc-noart-text">エメト＆パシフィスタマークⅢ（チケット）</span></div>
+        <div class="sc-body">
+          <div class="sc-meta">
+            <span class="sc-num">バナー6（チケット）</span>
+            <span class="sc-period">2026/12/28 13:59まで</span>
+            <span class="sc-rate">20連</span>
+          </div>
+          <h3>バウンティフェス【エメト＆パシフィスタマークⅢ】チケット20連</h3>
+          <p class="sc-pick">チケット1枚で20回。最後の1枠はピックアップ各30%（計60%）の専用枠です。</p>
+          <span class="sc-go">このバナーを回す →</span>
+        </div>
+      </a>
     </div>
   </main>
 
@@ -898,6 +911,21 @@
       rate4: 0.07,
       rate2: 0.58,
       period: "2026/12/28 13:59まで"
+    },
+    emeth20: {
+      label: "バウンティフェス【エメト＆パシフィスタマークⅢ】チケット20連",
+      // バナー6のチケット版。1〜19回目はバナー6（ダイヤ）と同じ抽選、20回目（最後の1枠）だけ
+      // ピックアップ各30%（計60%）の専用枠で抽選する（神ゲー攻略 2026/11/29確認）。
+      emethReal: true,
+      stage: true,
+      ticket20: true,
+      pickups: ["エメト", "パシフィスタマークⅢ"],
+      pickupRate: 0.01,
+      otherRate: 0.05,
+      rate4: 0.07,
+      rate2: 0.58,
+      lastPickupRate: 0.30,
+      period: "2026/12/28 13:59まで"
     }
   };
   var RATE3 = 0.35;
@@ -1754,6 +1782,21 @@
     return { rarity:2, name:n2, cat:"s2", face:CHAR_FACE[n2] || null, pickup:false };
   }
 
+  // バナー6チケット版（emeth20）の最後の1枠：ピックアップ各30%（計60%）。
+  // 残り40%の中身は公開情報では不明（要確認）。下書きでは「ピックアップ以外の★4（EMETH_POOL4）」を仮に置いている。
+  function rollEmeth20Last(){
+    var b = BANNERS.emeth20;
+    var r = Math.random();
+    var pickTotal = b.lastPickupRate * b.pickups.length;
+    if (r < pickTotal){
+      var idx = Math.min(b.pickups.length - 1, Math.floor(r / b.lastPickupRate));
+      var name = b.pickups[idx];
+      return { rarity:4, name:name, cat:"pickup", face:PICKUP_FACES[name] || null, pickup:true };
+    }
+    var e = pick(EMETH_POOL4);  // ※要確認：残り40%の扱い
+    return { rarity:4, name:e.n, cat:e.cat, face:e.f, pickup:false };
+  }
+
   // バナー4専用：★4計5%＝ピックアップ（クマシー5属性）各0.6%（計3.0%）
   // ＋レジェンダリー67体・各0.0132450%＋普通の★4 84体・各0.0132450%（非ピックアップ計2.0%）
   // ／★3 14体・各2.5%（計35%）／★2 19体・各3.1578947%（計60%）
@@ -1983,7 +2026,18 @@
     stage.className = "stage";
     var panel = document.createElement("div");
     panel.className = "stage-panel";
-    if (count === 11 || count === 10){
+    if (count === 20){
+      // チケット20連：5体×4段
+      var rows20 = document.createElement("div");
+      rows20.className = "grows";
+      for (var s20 = 0; s20 < 20; s20 += 5){
+        var row20 = document.createElement("div");
+        row20.className = "grow";
+        results.slice(s20, s20 + 5).forEach(function(res, j){ row20.appendChild(buildTile(res, s20 + j)); });
+        rows20.appendChild(row20);
+      }
+      panel.appendChild(rows20);
+    } else if (count === 11 || count === 10){
       var rows = document.createElement("div");
       rows.className = "grows";
       [results.slice(0, 5), results.slice(5)].forEach(function(rowRes, rowIdx){
@@ -2036,6 +2090,7 @@
     else if (opts.guaranteeRoller === "t2legend") guaranteeRoller = rollT2GuaranteedLegend;
     else if (opts.guaranteeRoller === "kinen4") guaranteeRoller = rollKinenGuaranteed4;
     else if (opts.guaranteeRoller === "kinenlegend") guaranteeRoller = rollKinenGuaranteedLegend;
+    else if (opts.guaranteeRoller === "emeth20last") guaranteeRoller = rollEmeth20Last;
     for (var i=0;i<count;i++){
       var res = (guaranteeCount > 0 && i >= guaranteeStart) ? guaranteeRoller() : rollOne();
       results.push(res);
@@ -2095,7 +2150,9 @@
     renderCounters();
     renderHistory();
     elSummary.textContent = "まだ回していません";
-    elArea.innerHTML = currentBanner === "daily"
+    elArea.innerHTML = banner().ticket20
+      ? '<div class="empty">リセットしました。「20回ガチャ」を押すと、ここに結果が表示されます。</div>'
+      : currentBanner === "daily"
       ? '<div class="empty">リセットしました。「10回ガチャ」を押すと、ここに結果が表示されます。</div>'
       : (currentBanner === "kinen"
         ? '<div class="empty">リセットしました。STEP1（無料・5回）から引けます。</div>'
@@ -2151,6 +2208,7 @@
     else if (currentBanner === "ticket2") drawT2Step();
     else if (currentBanner === "kinen") drawKinenStep();
     else if (currentBanner === "daily") draw(10, 1);
+    else if (banner().ticket20) draw(20, 1, { guaranteeCount: 1, guaranteeRoller: "emeth20last" });
     else draw(11, 50);
   }
   document.getElementById("btnSingle").addEventListener("click", function(){ draw(1, 5); });
@@ -2218,26 +2276,28 @@
     var isKinen = currentBanner === "kinen";
     var isStep = isFes || isT2 || isKinen;
     var isDaily = currentBanner === "daily";
+    var isT20 = !!banner().ticket20;
+    var isTicket = isDaily || isT20;
     elStepBox.hidden = !isStep;
     // バナー5の完了状態で隠したまとめボタンは、他バナー表示時に戻す（バナー5側は下の分岐で再設定する）
     elBtnTen.hidden = false;
     elBtnTenM.hidden = false;
     // ステップ式バナー（バナー1・2）は本家どおり11回のみ、バナー4はチケットで10回のみ（1回ボタンは出さない）。他バナーは従来どおり
-    elBtnSingle.hidden = isStep || isDaily;
-    elBtnSingleM.hidden = isStep || isDaily;
-    elActions.classList.toggle("single-col", isStep || isDaily);
+    elBtnSingle.hidden = isStep || isTicket;
+    elBtnSingleM.hidden = isStep || isTicket;
+    elActions.classList.toggle("single-col", isStep || isTicket);
     // 消費カウンターの表記：バナー4だけダイヤではなくチケット枚数で記録・表示する
     var elCounterCostLabel = document.getElementById("counterCostLabel");
     var elCounterCostIcon = document.getElementById("counterCostIcon");
     var elStatsCostLabel = document.getElementById("statsCostLabel");
     var elStatsCostIcon = document.getElementById("statsCostIcon");
-    if (elCounterCostLabel) elCounterCostLabel.textContent = isDaily ? "消費チケット合計" : "消費ダイヤ合計";
-    if (elCounterCostIcon) elCounterCostIcon.style.display = isDaily ? "none" : "";
-    if (elStatsCostLabel) elStatsCostLabel.textContent = isDaily ? "消費チケット合計" : "消費ダイヤ合計";
-    if (elStatsCostIcon) elStatsCostIcon.style.display = isDaily ? "none" : "";
+    if (elCounterCostLabel) elCounterCostLabel.textContent = isTicket ? "消費チケット合計" : "消費ダイヤ合計";
+    if (elCounterCostIcon) elCounterCostIcon.style.display = isTicket ? "none" : "";
+    if (elStatsCostLabel) elStatsCostLabel.textContent = isTicket ? "消費チケット合計" : "消費ダイヤ合計";
+    if (elStatsCostIcon) elStatsCostIcon.style.display = isTicket ? "none" : "";
     // まとめボタンの表記：バナー4は本家どおり「10回」、他バナーは「11回ガチャ」
-    if (elBtnTen.childNodes[0]) elBtnTen.childNodes[0].textContent = isDaily ? "10回ガチャ" : "11回ガチャ";
-    if (elBtnTenM.childNodes[0]) elBtnTenM.childNodes[0].textContent = isDaily ? "10回ガチャ" : "11回ガチャ";
+    if (elBtnTen.childNodes[0]) elBtnTen.childNodes[0].textContent = isT20 ? "20回ガチャ" : (isDaily ? "10回ガチャ" : "11回ガチャ");
+    if (elBtnTenM.childNodes[0]) elBtnTenM.childNodes[0].textContent = isT20 ? "20回ガチャ" : (isDaily ? "10回ガチャ" : "11回ガチャ");
     if (isFes){
       var st = FES_STEPS[fesStep - 1];
       elStepNowNum.textContent = String(fesStep);
@@ -2289,6 +2349,12 @@
         elBtnTenM.hidden = true;
       }
       elCostNote.textContent = "バナー5は2ステップ式です。STEP1＝無料で5回（★4キャラ1体確定）、STEP2＝ダイヤ50個で30回（★4レジェンダリーキャラ1体確定）で、STEP2を引くと完了します。進行はこの端末のブラウザに保存されます（ゲーム内アイテムとは無関係の架空の数値です）";
+    } else if (isT20){
+      elStepCycle.hidden = true;
+      elStepCycle.textContent = "";
+      elBtnTen.querySelector("small").innerHTML = "チケット 1枚";
+      elBtnTenM.querySelector("span").innerHTML = "チケット1枚";
+      elCostNote.textContent = "チケットガチャです。チケット1枚で20回引けます。最後の1枠（20体目）はピックアップ各30%（計60%）の専用枠です。消費はチケット枚数で数えます（ゲーム内アイテムとは無関係の架空の数値です）";
     } else if (isDaily){
       elStepCycle.hidden = true;
       elStepCycle.textContent = "";
```
