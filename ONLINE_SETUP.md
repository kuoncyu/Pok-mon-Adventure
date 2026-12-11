# 《寶可夢冒險大進擊》線上同樂設定教學（Firebase）

功能：帳號＋密碼登入（註冊需暱稱）、雲端存檔、同地圖玩家即時顯示、聊天泡泡。
架構：**Authentication**（電子郵件/密碼；帳號內部自動轉成虛擬 Email，玩家不需輸入 Email）＋ **Firestore**（雲端存檔）＋ **Realtime Database**（即時位置與聊天）。
已移除離線遊玩：未設定 Firebase（`FB_CFG.apiKey` 留空）時無法進入遊戲。

## 1. 建立專案
1. 開啟 <https://console.firebase.google.com> → 新增專案。
2. 專案設定 → 一般 → 「你的應用程式」→ 新增 **網頁應用程式（</>）**，取得 `firebaseConfig`。

## 2. 啟用服務
- **Authentication** → 登入方法 → 啟用「**電子郵件/密碼**」（只需開第一個開關，「電子郵件連結」不用開）。匿名登入不再使用。
  - Authentication → 設定 → 「已授權網域」加入你的 GitHub Pages 網域（例如 `你的帳號.github.io`）。
- **Firestore Database** → 建立資料庫（正式版模式，選離你近的區域，例如 asia-east1 台灣）。
- **Realtime Database** → 建立資料庫（鎖定模式）。建立後記下「資料庫網址」（`https://xxx-default-rtdb.<區域>.firebasedatabase.app`）。

## 3. 貼上安全規則（重要！）
- **Realtime Database** → 規則 → 貼上 `database.rules.json` 的內容 → 發布。
- **Firestore** → 規則 → 貼上 `firestore.rules` 的內容 → 發布。
- 也可用 Firebase CLI：`firebase deploy --only database,firestore`（已附 `firebase.json`）。

### 規則重點
| 路徑 | 誰能讀 | 誰能寫 |
|---|---|---|
| RTDB `online/{地圖}/{uid}` 玩家位置 | 已登入者 | 只有本人（欄位與數值範圍有驗證，時間戳必須是伺服器時間） |
| RTDB `chat/{地圖}/{訊息}` 聊天 | 已登入者 | 只有本人能新增／刪除自己的訊息（限 1～40 字） |
| Firestore `saves/{uid}` 雲端存檔 | 只有本人 | 只有本人（限制欄位、字串 < 800KB） |
| 其他所有路徑 | 禁止 | 禁止 |

## 4. 把設定貼進遊戲
開啟 `index.html`，搜尋 `FB_CFG`，填入：
```js
const FB_CFG={apiKey:'…',authDomain:'xxx.firebaseapp.com',databaseURL:'https://xxx-default-rtdb.asia-southeast1.firebasedatabase.app',projectId:'xxx',appId:'…'};
```
（Firebase 的 apiKey 本來就會公開在網頁裡，安全靠上面的規則與授權網域，不是靠藏金鑰。）
改完後在 `CHANGELOG` 最上方加一筆新版本即可。

## 5. 使用說明（玩家端）
- 按下起始頁後出現登入視窗：**登入**只需輸入帳號、密碼；**註冊**需輸入帳號、暱稱、密碼（兩次）。（已移除離線遊玩，必須登入才能進入遊戲。）
- 帳號為 3～16 碼英數字／底線，忘記密碼無法找回（因為沒有真實 Email）。換裝置只要用同一組帳密登入，雲端存檔就會跟過去。
- 第一次登入時，這台裝置已有的單機進度會自動上傳到雲端。
- 進度每 15 秒自動同步，也可點左上角 `👤` →「立即雲端存檔」、「更改暱稱」。
- 左上角 `💬` 開啟聊天，Enter 送出；同地圖的玩家會看到你的名字與頭上的泡泡。

## 6. 建議的後續防護（可選）
- 啟用 **App Check**（reCAPTCHA v3），限制只有你的網站能呼叫 Firebase。
- 建議啟用 App Check 並在 Authentication 設定中留意異常用量。
- 在 Google Cloud 設定預算警示與用量上限，避免被濫用。
- 若要管理員（停權／清聊天），可用 Firebase Admin SDK 或自訂 claims 擴充規則。
- 聊天訊息會在送出 30 秒後由發送者自動刪除；若有人惡意關掉頁面造成殘留，可定期用排程清除 `chat/`。

## 7. 管理員後台（admin.html）
與遊戲分開的獨立頁面，放在 `index.html` 同一個資料夾，網址例如 `https://你的帳號.github.io/專案/admin.html`。
功能：**健康小測驗題庫**（線上編輯、Excel 匯入／匯出、「增加」或「取代」、發布到雲端）、**帳號管理**（列表、新增帳號、停權／解除、下載／刪除雲端存檔）。

### 啟用步驟
1. 重新貼上並發布 **`firestore.rules`**（新增了 admins／users／bans／config 規則）。
2. 先用遊戲或 admin.html 登入一次你要當管理員的帳號，登入 admin.html 會顯示該帳號的 **UID**。
3. Firebase 主控台 → Firestore Database → 建立集合 `admins` → 文件 ID 貼上該 UID（欄位隨意，例如 `ok: true`）。重新整理 admin.html 即可進入。
   管理員名單只能在主控台建立，程式無法新增，所以玩家無法自己變成管理員。

### 題庫 Excel 格式
第一列標題（可省略），每列一題：`題幹 | 正確答案 | 選項1 | 選項2 | 選項3 | 選項4`。
「正確答案」填**第幾個選項**（1～4 的數字）；每題至少 2 個選項。選項結尾的「。」會自動去掉。
- **增加**：加到現有題庫後面，題目文字相同的略過。
- **取代**：捨棄編輯中的題庫，完全改用 Excel 內容。
- 匯入只更新「編輯中」的題庫，按「發布到雲端」後，玩家下次登入才會使用；至少 10 題才能發布。
- 尚未發布過題庫時，玩家使用 `index.html` 內建的 `QB`；可在後台按「載入遊戲內建題庫」當作起點。

### 限制
- 網頁端無法刪除 Firebase 登入帳號或重設密碼（需到 Authentication 主控台）。
- 帳號列表來自玩家登入時寫入的 `users` 資料；更新前註冊、之後沒再登入的玩家，要等他們登入一次才會出現。
- 停權會擋住登入與存檔上傳；已在線上的玩家需重新整理後才會被擋。
