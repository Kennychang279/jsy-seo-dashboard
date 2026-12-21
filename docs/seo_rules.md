# 京盛宇官網（jsy-tea.com）每日 SEO 作業規則

給每日 SEO 排程任務讀的固定規則。全程用繁體中文，用「台」不用「臺」，稱讀者「您」。

## 資料來源（都在本 repo）
- data/seo_brief.json：每天 06:17 由 GitHub Actions 產生。全站週比較、27 個追蹤關鍵字（本週/上週排名、基準、前 5 名網址與占比、flags）、各語系點擊、掉最多的頁、4–15 名的機會字、GA4 通路與 AI 來源。
- data/ads.json、data/shopline_utm.json：廣告花費與官網實際訂單。
- data/index_todo.json、data/index_log.json：待送索引清單與送出紀錄。
- data/seo_actions.json：每天的發現、自動處理、待確認提案與結果（儀表板「建議修改事項」會顯示）。
- config.json：alert.main_pages（各關鍵字指定主頁）、alert.cannibal_ok（刻意分工、不算互搶的網址組）、index.queue（待送索引）。

## Search Console 外掛額度用完時（使用者 2026-12-21 指示）
- 不要停在「額度用完」，也不用問使用者，直接改查 Search Console 本身的資料：
  1. 先用 GitHub Actions「GSC query (on demand)」（gsc_query.yml，唯讀，在雲端跑，不需要使用者的電腦）：
     `gh api -X POST repos/Kennychang279/jsy-seo-dashboard/actions/workflows/gsc_query.yml/dispatches -f ref=main -f 'inputs[page]=/pages/xxx' -f 'inputs[dims]=query'`
     可用 inputs：page、query_regex、dims、days、rows。跑完下載 artifact「gsc_query」讀 gsc_query.json（本期與前期對照）。
  2. 上面失敗、而且連得到使用者電腦時，用內建瀏覽器開 Search Console 後台的「成效」報表查（只看，不改設定、不輸入密碼）。
  3. 兩個都不行才回報沒查到，並把要查的項目寫進 seo_actions.json 當天的 progress，下一次任務自動補查。

## 關鍵字主頁分工（不要違反）
- 知識型查詢（XX是什麼、怎麼泡、差別、功效）→ 部落格文章為主頁。
- 購買型查詢（推薦、選購、茶名本身）→ /pages 茶頁或分類頁為主頁。
- config.alert.main_pages 有寫的以它為準。

## /zh-hant/ 重複網址（Shopline 確認無法修改）
- 同一篇繁中內容有 /blog/posts/x 與 /zh-hant/blog/posts/x 兩個網址，Shopline 讓兩者 canonical 都指向自己。
- 每天在早報報告 seo_brief.json 的 zh_hant_duplicates（/zh-hant/ 的點擊占比）與各關鍵字的 zh_hant_share，追蹤是否下降。
- 我們能做的：站內與站外連結一律用不帶 /zh-hant/ 的網址；送索引只送主網址；不要送 /zh-hant/ 網址。

## 修改分級
低風險（可自動做，每天最多 5 項，事後回報）：
1. 把網址加進 config.json 的 index.queue（送索引）。
2. 在頁面或文章「新增」一句指向主頁的內部連結（不刪改原文）。
3. 補上空白的 SEO 描述（meta description）；已經有的不改。
4. 修正明顯的錯字、失效連結、「臺」改「台」。

大改（一定要先在早上報告列出，使用者回覆確認後才做）：
- 改任何頁面或文章的標題、SEO 標題、H1、開頭段落或內文段落。
- 301 轉址、刪除或下架頁面、改網址（slug）。
- 頁面改版、新增文章、改商品頁。
- 任何會影響首頁的修改。

## 不能碰
- 不改 slug；不刪頁面；不動隱藏的贈品商品；不用 WYSIWYG 編輯器。
- 功效相關說法保持中性，不誇大。
- 英文茶名：Tie Guan Yin、Si Ji Chun、Dongding Oolong、Jingsyuan。韓文品牌名 경성우，日文 京盛宇。
- 金萱文章 /blog/posts/jingsyuan 的標題與 SEO 不要自動改（曾因改寫掉排名）。
- 不輸入任何密碼；後台要求登入就停下回報。

## 怎麼改（下午任務）
- 用使用者電腦上的內建瀏覽器（mcp__remote-devices__Claude_Browser__*）登入狀態的 Shopline 後台。
- 頁面：GET/PUT /api/admin/v1/5cee0a99c4efc60001a5fe6b/pages/{id}（每次 PUT 前把原 rows 與 SEO 存到 localStorage 'jsy_bk_page_<id>_<時間>'；含 products 項目要把 product_category 轉成 product_category_id；CSS gap、aspect-ratio 會被濾掉）。
- 文章：一律用 v2：GET/PUT /api/admin/v2/5cee0a99c4efc60001a5fe6b/posts/{id}（body {post:{title_translations, content_translations, seo_metadatas}}），改 'zh-hant' 那一格；前台只讀 translations。v1 PUT 只改到底層欄位、前台不會變（2026-12-16 發現）。PUT 前把整篇 v2 資料存到 localStorage 'jsy_bk_post_<id>_<日期>'，存後用前台 ?v=時間戳 確認 H1/內容已更新。
- 文章內容會被過濾掉 display（flex/grid/inline-block）與 table-layout；多欄排版用 figure.table 表格。
- 改完到前台加 ?nc=時間戳 確認，改壞了立刻用備份還原並回報。
- 改過的網址加進當天送索引的最前面。

## 每日時程（使用者 2026-12-17 指定）
- 早上報告後，使用者一確認提案就立刻開始修改（含當天的 planned_auto），不等到下午。早報任務會啟動「下午執行」任務先跑一次，只做修改、不送索引、不傳完整回報。
- 下午 4:30 那次：補做還沒完成的項目（使用者沒回覆時，planned_auto 在這時做）、送索引，然後回報「今天全部」的結果，包含上午已標 done／failed 的項目。
- 已是 done 的項目不要重做。上午改過的網址，下午最先送索引。

## 首頁（2026-12-17）
- 首頁 page id 5cee0a9a25bcd4003561b284，「多認識一點台灣茶」區塊是 text item 6b12425aecdc08707c1fc7cb（8 語：zh-hant/en/ja/ko/th/id/de/fr）。
- 新增的「一杯茶的時間，讀一篇」文章卡（.kc）與茶知識小圖卡（.kg）CSS 放在該 item 內的 <style id="jh-kc">，不是全站 CSS。
- Shopline 存檔會刪 aspect-ratio、inset，且「%}}」會被轉成亂碼：CSS 一律寫 height:0+padding-top、top/left，每條規則用「;}」結尾、巢狀結束寫「} }」。
- 文章卡每月可換：改 8 語的 .kc-card（連結、圖、標題）。
