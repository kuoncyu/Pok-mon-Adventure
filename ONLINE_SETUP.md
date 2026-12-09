# 《寶可夢冒險大進擊》線上同樂設定教學（Firebase）

功能：帳號密碼登入、雲端存檔（換裝置可續玩）、同地圖玩家即時顯示、聊天泡泡。
架構：**Authentication**（帳密）＋ **Firestore**（雲端存檔）＋ **Realtime Database**（即時位置與聊天）。
沒有設定 Firebase（`FB_CFG.apiKey` 留空）時，遊戲維持原本的離線單機模式。

## 1. 建立專案
1. 開啟 <https://console.firebase.google.com> → 新增專案。
2. 專案設定 → 一般 → 「你的應用程式」→ 新增 **網頁應用程式（</>）**，取得 `firebaseConfig`。

## 2. 啟用服務
- **Authentication** → 登入方法 → 啟用「**電子郵件/密碼**」（不用啟用「電子郵件連結」）。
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
- 按下起始頁後出現登入視窗：**登入／註冊**，也可選「離線遊玩」。
- 帳號可用 3～16 碼英數字／底線（內部轉成 `帳號@pokemon-adventure.game`，**無法用信箱找回密碼**）；若想能重設密碼，註冊時改用真實 Email 當帳號。
- 首次登入若這台裝置已有單機存檔，可選擇綁定到帳號並上傳；換裝置登入同一帳號會自動下載雲端進度。
- 進度每 15 秒自動同步，也可點左上角 `👤 暱稱` →「立即雲端存檔」。登出前會先存檔。
- 左上角 `💬` 開啟聊天，Enter 送出；同地圖的玩家會看到你的名字與頭上的泡泡。

## 6. 建議的後續防護（可選）
- 啟用 **App Check**（reCAPTCHA v3），限制只有你的網站能呼叫 Firebase。
- 在 Google Cloud 設定預算警示與用量上限，避免被濫用。
- 若要管理員（停權／清聊天），可用 Firebase Admin SDK 或自訂 claims 擴充規則。
- 聊天訊息會在送出 30 秒後由發送者自動刪除；若有人惡意關掉頁面造成殘留，可定期用排程清除 `chat/`。
