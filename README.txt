【如何遊玩】
直接用瀏覽器（Chrome / Edge / Safari）開啟 index.html 即可。
第一次進入需要網路（會從 PokeAPI 下載精靈資料與圖片，之後會存在瀏覽器裡）。
若用雙擊開啟遇到音樂或圖片無法載入，可在此資料夾開終端機執行：  python3 -m http.server  再開 http://localhost:8000

【如何換圖片】image 資料夾（檔名固定、PNG、背景透明，解析度不限，遊戲依「格數」橫向等分）
  tiles.png    7 格：地面、草叢、樹、屋、門、水、出口（背景不透明）
  player.png   4 格：朝下、朝上、朝左、朝右
  npc.png      4 格：博士、女孩、店員、護理師（朝下）
  trainer.png  3 格：短褲小子、迷你裙、捕蟲少年（地圖與戰鬥共用）
  mart.png     友善商店（整棟建築，一張圖）
  center.png   寶可夢中心（整棟建築，一張圖）
  gym.png      道館（整棟建築，一張圖；目前是中心的綠色版本，可自行替換）
  house.png    一般住家／研究所（透明背景的單棟房子）
  找不到檔案時，遊戲會自動改用內建的簡易圖形。

【如何換音樂】music 資料夾
  town.mp3     城鎮／野外背景音樂（循環）
  battle.mp3   戰鬥背景音樂（循環）
  沒有檔案時遊戲靜音。瀏覽器需要點擊一次畫面後才會播放音樂。

【其他】更換圖片後若沒有變化，請按 Ctrl+F5 強制重新整理。

【劇情與地圖】
新芽鎮（我的家、研究所、中心、商店）→ 一號道路（5 位訓練家含青梅竹馬）→ 白楊鎮（中心、商店、住家、道館）。
道館在建築內部：先打贏館內訓練家，再挑戰館主風子，取得疾風徽章後東邊的路才會開放。
地圖資料集中在 index.html 的 MAPS（搜尋「多地圖系統」），可自行新增地圖、傳送點與 NPC。

【招式特效】image/fx 資料夾
  fx_名稱.png，每張 6 格橫排（透明背景）。名稱：tackle dash claw peck punch bite wind whip leaf bolt powder needle quake ring fire water ice dark rock goo
  彈道類（fire water leaf ice dark rock goo needle wind bolt powder ring）：第 1-2 格為飛行、第 3-6 格為命中；其餘為命中動畫。
  目前缺少 fx_dark.png（惡、幽靈系），缺圖時該系招式會使用內建的簡易動畫。

【依招式專屬特效】image/fx/fx_<名稱>.png（有放才會啟用，沒有就用通用特效）
  飛行類（前 2 格飛行、後 4 格命中）：acid psybeam flamewheel swift flamethrower shadowball bubble
  命中類（6 格都在目標身上）：absorb hypnosis rollout rockslide slam karate kick furyattack selfdestruct drillpeck dreameater bodyslam thunderbolt surf psychic toxic darkslash
  對應招式可在 index.html 搜尋 FXAL 修改。

【畫面與操作】
遊戲只支援橫向遊玩（直立時會顯示請轉橫向）。畫面會鋪滿整個螢幕，越寬的螢幕可看到越多地圖。
搖桿、A/B 與選單按鈕為半透明，可在「選單→設定」調整大小與位置。

【環島篇：台灣 22 縣市】
一個縣市一座城鎮、一張地圖；城鎮之間以道路連接，沿著台灣的相對位置環島一圈。
主線：新竹縣（起點）→ 新竹市（道館1）→ 苗栗（2）→ 台中（3）→ 彰化 → 雲林 → 嘉義縣 → 嘉義市 → 台南（4）→ 高雄（5）→ 屏東（6）→ 台東 → 花蓮（7）→ 宜蘭 → 基隆 → 台北（冠軍道館）→ 新北 → 桃園 → 回到新竹縣。
支線：南投（接台中）、金門（接台中）、澎湖（接嘉義縣）、連江（接基隆）。
徽章門檻：離開新竹市/苗栗/台中/台南/高雄分別需要 1/2/3/4/5 枚，離開屏東（往台東）需要 6 枚，離開花蓮（往宜蘭）需要 7 枚。
資料位置（index.html 內搜尋）：EG＝城鎮連接與徽章門檻，TS＝各縣市名稱/民情對話/地形，GYM＝道館館主與隊伍，EB/LVB＝各地區野生精靈等級。

【素材架構（有檔案就用，沒有就用預設）】
image/landmark/<縣市代號>.png  各縣市地標（22 張，放在每座城鎮廣場中央）
image/gym/<縣市代號>.png      各縣市道館建築（8 張，沒有則用 image/gym.png）
image/badge/badges.png         8 枚徽章橫排（選單「徽章」會顯示，已取得的亮起，未取得的是剪影）
assets.html                    素材進度頁：用本機伺服器開啟，可看哪些素材已完成、下一批要生哪 5 項

【素材進度】縣市地標 22/22 已完成；道館專屬圖 4/8（新竹市、苗栗、台中、台南，其餘使用共用道館圖）；徽章圖尚未完成。可開 assets.html 查看最新狀態。

【素材進度更新】縣市地標 22/22、道館 8/8、徽章 1/1、通用招式特效 20/20、專屬招式特效 6/24（acid、psybeam、flamewheel、swift、flamethrower、shadowball）。

【素材進度更新2】專屬招式特效 11/24（已含 bubble、absorb、hypnosis、rollout、rockslide）。

【回復規則】只有在寶可夢中心可以回復：要通過「健康小測驗」（10 題，答對 8 題以上才補滿全部體力，答對 0～7 題則無法回復，可重新挑戰）。媽媽與博士不再免費回復，走路也不再自動回血。
全滅時會回到上一個去過的中心，精靈只剩 1 點體力，需要再去接受測驗。題庫在 index.html 搜尋 QB，可自行增修。
【素材進度更新3】專屬招式特效 16/24（新增 slam、karate、kick、furyattack、selfdestruct）。

【素材進度更新4】專屬招式特效 21/24（新增 surf、thunderbolt、bodyslam、dreameater、drillpeck；尚缺 psychic、toxic、darkslash）。

【角色外觀與存檔】
初次進入遊戲會先建立角色：性別、膚色、帽子顏色、衣服顏色、名字，可轉身預覽。外觀、進度會自動存到瀏覽器本機（換地圖、每 20 秒、離開頁面時），並可在「選單→設定」匯出/匯入存檔檔案備份。
角色圖層放在 image/char/：<身體代號>_base / _skin / _cap / _cloth .png（4 格橫排：下、上、左、右）。身體代號：m（男）、f（女）、x1～x4（NPC 專用體型）。放入新身體的四個圖層，遊戲就會自動啟用；NPC 會隨機搭配所有可用身體與顏色。
訓練家（有對戰的 NPC）使用圖層身體，走路時面向的方向與行進方向一致；路人使用 image/npcv.png 的 49 種變化外觀（目前啟用其中 28 種，不含教授與護理師）。
【素材進度更新5】專屬招式特效 24/24 全部完成。

【角色外觀（更新）】
膚色、髮色、帽子（頭飾）、上衣、下身、鞋子皆可自訂：每個部位有預設色，也能用色盤選任意顏色；可選體型（標準男生/女生、壯碩大叔、長髮少女、奶奶…），可轉身預覽。進入遊戲後可從「選單→外觀」再次修改。
圖層檔案：image/char/<身體>_{base,hair,skin,cap,top,bottom,shoe}.png（4 格橫排：下、上、左、右）。目前已有 m、f、x1、x2、x4；x3（小朋友）尚缺。
