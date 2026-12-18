# 京盛宇官網儀表板

每天台北時間 06:17，GitHub Actions 會用 Google Search Console API 抓 jsy-tea.com 的最新資料，產生 `seo_data.json`，並重新部署到 GitHub Pages。打開網址就是最新排名，不需要 Looker Studio，也不受 Windsor 試用版 30 天的限制（GSC 可回溯約 16 個月）。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `site/index.html` | 儀表板頁面（多語系總覽、關鍵字排名追蹤、改版追蹤、警示） |
| `scripts/fetch_gsc.py` | 每日抓取 GSC 資料，輸出 `site/data/seo_data.json` |
| `config.json` | **要改追蹤內容就改這裡**：追蹤關鍵字與基準、改版頁面清單、警示門檻 |
| `.github/workflows/update.yml` | 每日排程與部署設定 |
| `scripts/make_sample.py` | 產生示範資料，用來在沒有 GSC 權限時預覽畫面 |

## 一次性設定

授權有兩種方式，程式都支援：
- **方式 A：用公司 Google 帳號授權（OAuth）**：目前採用。因為 Google 有已知問題，新建的服務帳戶暫時加不進 Search Console。
- **方式 B：服務帳戶金鑰**：等 Google 修好後可以改用。只要在 GitHub Secrets 加上 `GSC_SA_KEY`，並刪掉 A 的三個 Secret 即可。

### A-1. Google Cloud：設定 OAuth 同意畫面
1. Google Cloud Console →「API 和服務」→「OAuth 同意畫面」（或「Google Auth Platform」）。
2. 應用程式名稱填 `JSY SEO Dashboard`，使用者支援 Email 選您的帳號；目標對象選 **外部**。
3. 「目標對象」頁面 → 發布狀態按 **發布應用程式**，改成「正式版」。如果停在「測試中」，授權每 7 天就會失效。

### A-2. Google Cloud：建立 OAuth 用戶端
1. 「憑證」→「建立憑證」→「OAuth 用戶端 ID」。
2. 應用程式類型選 **網頁應用程式**，名稱填 `jsy-seo-dashboard`。
3. 「已授權的重新導向 URI」新增：`https://developers.google.com/oauthplayground`
4. 建立後會得到「用戶端 ID」和「用戶端密鑰」。**密鑰等同密碼，不要傳給任何人或貼到聊天室。**

### A-3. 取得授權碼（Refresh token）
1. 打開 [OAuth 2.0 Playground](https://developers.google.com/oauthplayground)。
2. 右上角齒輪 → 勾選 **Use your own OAuth credentials** → 貼上用戶端 ID 和用戶端密鑰。
3. 左側 Step 1 最下面的輸入框貼上 `https://www.googleapis.com/auth/webmasters.readonly` → **Authorize APIs**。
4. 用**有 jsy-tea.com Search Console 權限的公司帳號**登入。出現「Google 尚未驗證這個應用程式」時，按「進階」→「前往 JSY SEO Dashboard」→ 允許。
5. Step 2 按 **Exchange authorization code for tokens**，複製 **Refresh token**。這也是機密資料。

### A-4. GitHub：建立 repository 並上傳檔案
1. 到 [github.com/new](https://github.com/new) 建立一個 **Public** repository，名稱例如 `jsy-seo-dashboard`。
2. 把這個資料夾的所有檔案上傳。`.github` 資料夾也要上傳；如果網頁上傳看不到它，可以在 GitHub 上用「Add file → Create new file」，檔名輸入 `.github/workflows/update.yml`，再貼上內容。

### A-5. GitHub：放入 Secrets
Repository →「Settings」→「Secrets and variables」→「Actions」→「New repository secret」，新增三個：

| Name | 內容 |
|---|---|
| `GSC_CLIENT_ID` | A-2 的用戶端 ID |
| `GSC_CLIENT_SECRET` | A-2 的用戶端密鑰 |
| `GSC_REFRESH_TOKEN` | A-3 的 Refresh token |

### A-6. 開啟 Pages 並第一次執行
1. Repository →「Settings」→「Pages」→ Source 選 **GitHub Actions**。
2. 「Actions」分頁 →「Update SEO dashboard」→「Run workflow」。
3. 約 2–3 分鐘後完成，網址為 `https://<GitHub 帳號>.github.io/jsy-seo-dashboard/`。

## 日常使用
- 每天自動更新，不用做任何事。
- 想立刻更新：Actions →「Run workflow」。
- 新增追蹤字或改版頁：編輯 `config.json` 後 Commit，會自動重新部署。
- 排程失敗時 GitHub 會寄信通知。最常見的原因是授權失效（同意畫面還在「測試中」，或在 Google 帳號裡移除了存取權），重做 A-3 並更新 `GSC_REFRESH_TOKEN` 即可；也可能是 Secret 貼錯。

## 注意
- GitHub Pages 是公開網址：任何拿到網址的人都看得到。頁面已設定 `noindex`，不會被 Google 收錄，但請勿把網址公開張貼。
- 金鑰只放在 GitHub Secret，不要 commit 到 repository。

## LINE 成效分頁
- **業績**：直接用 `data/shopline_utm.json` 裡 utm_source = line 的實際訂單（已排除取消），依 utm_medium 自動分成推播、圖文選單、自動訊息、其他。
- **發送數（自動）**：在 GitHub Secrets 加 `LINE_CHANNEL_TOKEN`（LINE Developers → 該官方帳號的 Messaging API channel → Channel access token (long-lived)）。每天 06:17 由 `scripts/fetch_line.py` 抓前 45 天每天的發送則數（群發、分眾、MAAC 等工具經 API 發的都算），寫入 `data/line_sends.json`。沒設定時自動略過。
- **各活動的開封、點擊（手動）**：LINE API 沒有逐則活動的數字。可把 MAAC／LINE 後台匯出的數字填進 `data/line_sends.json` 的 `campaigns`，`utm` 要和儀表板表格裡「活動（UTM）」那欄一模一樣：
  `{"utm": "1212_b1g1_launch", "date": "2026-12-11", "sent": 52000, "opens": 18000, "clicks": 1300}`

## 修改日誌
- 所有官網修改記在 `data/changelog.json`（date、area、item、detail，最新在上）。
- 儀表板標題下方自動顯示「本週變動」（週一起算），完整紀錄在「🗒 修改日誌」分頁，可依類別篩選。
- 各工作串改完官網，就新增一筆到這個檔案。
