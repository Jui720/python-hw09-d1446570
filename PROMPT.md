# 《綠空漫泡，綠川漾沫》影展專題網頁｜Vibe Coding 指令說明

- **專案主題**：大二影展專題介紹《綠空漫泡，綠川漾沫》（綠川水岸與綠空廊道企劃）
- **使用技術**：HTML5、CSS Grid System、RWD、SEO（Meta / Open Graph）

## 一、核心 Vibe Coding Prompt

```text
請幫我製作一個主題為「綠空漫泡，綠川漾沫」（台中舊城區綠川水岸與綠空廊道）的大二影展專題網站。
需求如下：
1. 包含固定上方導覽列（nav）、左側跟隨滑動的側邊欄（aside）、以及可切換的分頁（index.html、team.html）。
2. 使用 CSS Grid System 排版，並具備完整 RWD 響應式功能，手機與平板都能完整顯示文字、照片、YouTube 影片與 Google 地圖。
3. 具備完整 SEO 標籤（title、description、keywords、author、robots、Open Graph）。
4. 將 CSS 檔案切割後放入 css/ 資料夾：
   - css/layout.css：版面網格、導覽列、側邊欄、RWD 斷點
   - css/style.css：綠川水岸主題配色、字型層次、卡片質感與互動樣式
5. 所有圖片統一存放於 images/ 資料夾（如 images/luchuan.jpg、images/luk.jpg）。
```

## 二、版面與 RWD 優化調整紀錄
- 將主版面設定為 `grid-template-columns: 240px 1fr`，桌機版側邊欄固定跟隨閱讀。
- 加入 `@media (max-width: 900px)` 斷點，讓手機與平板版自動轉為單欄排列，避免側邊欄擠壓主內容。
- 為所有 `iframe`（YouTube 影片與 Google 地圖）加上 `aspect-ratio: 16 / 9; width: 100%;`，確保窄螢幕不破版。
