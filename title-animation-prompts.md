# 《寶可夢冒險大進擊》起始頁動畫｜AI 生成指令

## 使用方式
1. 用下面的指令生成動畫（建議先做「關鍵影格圖」，再用圖生影片，畫面最穩）。
2. 輸出檔命名為 `title.mp4`（最推薦）、`title.webp` 或 `title.gif`，放進遊戲的 `image/` 資料夾。
3. 重新整理遊戲即可，標題畫面會自動以它當背景；沒有這個檔案就維持原本的程式動畫。
4. 遊戲標題「寶可夢冒險大進擊」與「點一下螢幕開始」由遊戲疊在畫面上，**請不要讓 AI 生成任何文字**（中文字容易亂碼）。

## 規格建議
- 比例 16:9（1920×1080 或 1280×720），5～8 秒，無聲、可無縫循環。
- 構圖安全區：重要主體放在畫面中央約 60% 寬度（手機/視窗比例不同時兩側會被裁切）。
- 上方約 1/3 留給標題：天空、雲、星空等簡單區域；下方 1/8 留給提示文字：避免亮白細節。
- mp4：H.264、無音軌、建議 8MB 以內；gif 體積大，建議用 mp4 或 webp。

---

## A. 關鍵影格圖（Midjourney / DALL·E / Flux / 即夢 等文生圖）

**英文（推薦）**
```
Cinematic anime key visual, wide 16:9 landscape, Taiwan island adventure at golden-hour dusk. A young trainer seen from behind stands on a cliff in the lower-left, backpack and cap, a small cute original pocket-monster companion beside them, both looking toward the distant island. Beyond them: layered green mountains, the Taipei 101 tower glowing on the horizon, a mountain forest railway in the mist, Taroko-style marble gorge, a lighthouse on the southern cape, lanterns floating up into the sky. Flocks of colorful small creature silhouettes flying across a vivid sunset sky with big soft clouds, sparkles and light rays. Vibrant saturated colors, warm orange-pink sky fading to deep indigo at the top, crisp cel shading, detailed painterly background, epic but friendly adventure mood. Large calm empty sky area in the top third. No text, no letters, no logo, no watermark. --ar 16:9 --style raw
```

**中文**
```
電影感日系動畫風宣傳主視覺，16:9 橫幅，黃金時刻的台灣島冒險。畫面左下方，一位背著背包、戴帽子的年輕訓練家背對鏡頭站在山崖上，身旁有一隻可愛的原創口袋怪獸夥伴，兩人望向遠方的島嶼。遠景有層層疊疊的青山、地平線上發光的台北101、雲霧中的山林小火車、太魯閣風格的大理石峽谷、南端岬角的燈塔，天燈緩緩飄向天空。鮮豔的夕陽天空中，一群群彩色小怪獸剪影飛過，大朵柔軟的雲、光芒與閃閃星塵。色彩飽和明亮，上方是深靛藍、往下漸變為橘粉色，賽璐珞上色俐落，背景細緻如手繪，氣氛壯闊又友善。畫面上方三分之一保留大片安靜的天空。不要任何文字、字母、標誌或浮水印。
```

**負面提示（有支援的工具填入）**
```
text, letters, watermark, logo, subtitles, extra fingers, deformed hands, blurry, low quality, dark gloomy, realistic photo, copyrighted characters
```

---

## B. 圖生影片（把 A 的圖丟進 Kling / Runway / Luma / Hailuo / 即夢 / Veo / Sora）

**動態指令（英文）**
```
Seamless looping animation, 6 seconds, camera slowly pushes in with a gentle parallax between foreground cliff, trainer, mid mountains and far island. Soft wind moves the trainer's cap, jacket and the grass. Clouds drift slowly across the sunset sky, flocks of small creature silhouettes glide from right to left, lanterns float upward, sparkles twinkle, light rays shimmer, the sea glitters. The little companion creature blinks and wags its tail. Smooth, calm, cinematic motion, no scene cut, no text, stable character design, first and last frame match for a perfect loop.
```

**動態指令（中文）**
```
可無縫循環的 6 秒動畫：鏡頭緩慢推進，前景山崖、訓練家、中景山脈與遠方島嶼有輕微視差。微風吹動訓練家的帽子、衣角與草地；夕陽天空中雲層緩緩飄移，成群的小怪獸剪影由右向左滑翔，天燈向上飄升，星塵閃爍，光芒與海面波光流動；小夥伴眨眼並搖尾巴。動作平順、沉穩、有電影感，不要切換鏡頭，不出現文字，角色造型穩定，首尾影格一致以便循環。
```

---

## C. 直接文生影片（Sora / Veo / Kling / Runway 等，一步到位）

```
A 16:9, 6-second seamless loop, anime-style animated title background. Golden-hour sunset over a Taiwan-inspired fantasy island: a young trainer with a cap and backpack and a small cute original pocket-monster companion stand on a cliff at the lower left, seen from behind, looking at the glowing horizon. In the distance: layered green mountains, a glowing skyscraper tower, a forest railway in mist, a marble gorge, a lighthouse. Colorful small creature silhouettes fly across the sky, paper lanterns float up, big soft clouds drift, sparkles and sun rays shimmer, wind moves grass and clothing. Slow cinematic push-in with parallax. Vibrant warm orange-pink to deep indigo palette, cel-shaded, detailed painted background. Calm empty sky in the top third for a title. No text, no letters, no logo, no watermark, no cuts.
```

---

## D. 風格變體（只換第一句風格描述即可）
- **像素風（貼近遊戲）**：`16-bit retro pixel art, Game Boy Color era Pokémon-style overworld palette, ...`（其餘沿用 A/B/C）
- **水彩繪本風**：`soft watercolor storybook illustration, pastel palette, paper texture, ...`
- **夜晚星空版**：把 `golden-hour dusk` 換成 `starry night with aurora-like glow, fireflies and floating lanterns`，天空改為深藍紫。

## E. 轉檔小抄（有 ffmpeg 時）
```bash
# 轉成適合網頁的 mp4（無聲、1280 寬、約 2～6MB）
ffmpeg -i input.mp4 -an -vf "scale=1280:-2" -c:v libx264 -crf 26 -pix_fmt yuv420p -movflags +faststart title.mp4
# 轉 webp 動圖（較小的替代方案）
ffmpeg -i input.mp4 -an -vf "fps=15,scale=960:-1" -loop 0 -quality 70 title.webp
```
> 提示：若想避免圖中出現現成角色的版權疑慮，指令已採用「原創口袋怪獸」的描述；也可自行替換成你遊戲中的精靈造型描述。
