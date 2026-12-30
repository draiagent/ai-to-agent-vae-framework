# AI to Agent｜VAE 視覺代理工程框架

把知識轉成 Agent 能執行的規格。先寫下什麼情況要追問，再寫出能交付的行動，最後用反例檢查判斷邊界。

[⓪ 從這裡開始](https://github.com/draiagent/ai-to-agent-100) → [學方法](https://github.com/draiagent/ai-to-agent-vae) → [設計流程](https://github.com/draiagent/ai-to-agent-vae-framework) → [看實作](https://github.com/draiagent/ai-to-agent-life-game) → [核對五天實測](https://github.com/draiagent/ai-to-agent-life-game/blob/8e90e4db1dd577d7a8bc778086fa8d28636d4790/docs/H-MVP-實測紀錄.md)

**[先讀網誌｜學了這麼多，遇到問題還是不知道怎麼用？讓 Agent 幫你找到下一步](docs/blog.md)**

[框架與決策規則](docs/framework.md) · [空白設計表](templates/project.md) · [書籍案例](examples/life-game/README.md) · [會議紀錄](examples/meeting.md) · [驗證紀錄](tests/report.md)

## 從一個容易判錯的地方開始

「我在等消息」可能表示工作停擺，也可能表示已約好跟進時間卻放不下心。先弄清楚困擾，再決定該調用哪項能力。

|設計項目|要回答的問題|產物|
|---|---|---|
|VAE 視覺代理工程|為誰解決什麼問題，怎樣算完成？|專案架構|
|VAD 視覺代理設計|何時執行、追問或交由人決定？|判斷規則|
|VAC 視覺代理任務圖卡|工作依什麼順序完成？|任務流程|
|VSC 視覺技能圖卡|需要哪些能力，如何檢查？|技能規格與對應的 SKILL.md|
|VSA 視覺風格代理|如何保持視覺成果一致？|品牌與版面檢查規範|

## 快速開始

1. 閱讀 Markdown 即可使用本框架，無須安裝應用程式。從一段畫過重點卻不知何時使用的知識開始，複製[設計表](templates/project.md)並填入原始輸入和想解決的問題。
2. 寫出兩個只差一個關鍵條件、結果卻不同的例子。請能讀取文件的 Agent 依設計表處理，保留原話供驗收。
3. 依下方案例核對輸出。涉及對外承諾、重大決策或敏感資料，保留人工審核與必要授權。

**示範輸入**　「我怕漏接電話，桌上的文件一直沒看。」

**預期結果**　選第 4 章，確認來電能接通後，先讀一份隨時能放下的文件。

## 圖解與專案內容

<p align="center">
  <a href="docs/framework.md"><img src="assets/guide/01.png" alt="01 VAE 工程總覽" width="49%"></a>
  <img src="assets/guide/02.png" alt="02 決策與任務" width="49%">
</p>

<p align="center">
  <img src="assets/guide/03.png" alt="03 技能與風格" width="49%">
  <img src="assets/guide/04.png" alt="04 案例架構" width="49%">
</p>

<p align="center">
  <img src="assets/guide/05.png" alt="05 驗收與修正" width="49%">
  <img src="assets/guide/06.png" alt="06 陳董總結" width="49%">
</p>

[02 決策與任務](assets/guide/02.png) · [03 技能與風格](assets/guide/03.png) · [04 案例架構](assets/guide/04.png) · [05 驗收與修正](assets/guide/05.png) · [06 陳董總結](assets/guide/06.png)

六張為導讀教材。案例中的 1 個 Agent、11 個技能、14 張圖卡是該案例的配置，其他領域可自行調整。案例中的七步流程同樣可以替換。

- [docs](docs/) 收錄文章、方法與發布資料。
- [templates](templates/) 提供跨領域設計表。
- [examples](examples/) 收錄兩種應用。書籍案例另含 14 張圖卡、4 份 SVG 與 11 個技能。
- [tests](tests/) 提供案例、檢查指令與結果。

## VAE 系列專案

| Repository | 核心定位 | 解決問題 |
|---|---|---|
| [ai-to-agent-vae](https://github.com/draiagent/ai-to-agent-vae) | VAE 核心方法論 | 如何設計 Agent 工程？ |
| [ai-to-agent-vae-framework](https://github.com/draiagent/ai-to-agent-vae-framework) | VAE 通用工程框架 | 如何建立完整工程架構？ |
| [ai-to-agent-vae-hybrid](https://github.com/draiagent/ai-to-agent-vae-hybrid) | VAE 混合式協作工程 | 如何實現雲地互補與資源配置？ |
| [ai-to-agent-osd](https://github.com/draiagent/ai-to-agent-osd) | 多 Agent 協作決策模型 | 如何選擇協作模式？ |
| [ai-to-agent-re-agent](https://github.com/draiagent/ai-to-agent-re-agent) | 工作流程拆解與重組 | 如何優化現有工作流程？ |
| [ai-to-agent-output-review](https://github.com/draiagent/ai-to-agent-output-review) | 獨立驗收與品質管理 | 如何確保交付成果符合需求？ |
| [ai-to-agent-vae-playbook](https://github.com/draiagent/ai-to-agent-vae-playbook) | VAE 專案啟動手冊 | 如何啟動專案，並把經驗留給下次？ |
| [ai-to-agent-van](https://github.com/draiagent/ai-to-agent-van) | Agent 公司治理網路 | 一人公司如何用一支手機交辦、追蹤並驗收各部門的工作？ |

## 版本與後續

本框架保留 v0.1.0 教材與[初版驗證紀錄](tests/report.md)。[人生遊戲 AI 教練](https://github.com/draiagent/ai-to-agent-life-game)已於 2026-12-17 部署，限指定帳號。模擬路由與[五天真模型實測](https://github.com/draiagent/ai-to-agent-life-game/blob/8e90e4db1dd577d7a8bc778086fa8d28636d4790/docs/H-MVP-實測紀錄.md)分開驗收。

### 如何把實測結果寫回規格

| 關卡 | 通過條件 | 反例 |
|---|---|---|
| VAD 判斷 | 原話能支持選章，缺關鍵條件先追問 | 只看到「等」就判定工作停擺 |
| VAC 執行 | 追問前核對原文，保留已知限制 | 已有週五下午的約定，卻要使用者重訂時間 |
| VSC 技能 | 今日行動能落實章節定義 | 第 1 章要求查證差異，卻讓人猜活動結果 |
| 驗收 | 每輪由程式與 VAC 06 自檢，發布前及上線抽查另做獨立驗收 | 只看選章正確率，漏掉行動不可行 |

五天內選章正確 15/15，完全符合技能規格 13/15。每次修正請留下「原話 → 判斷依據 → 失敗原因 → 修正規則 → 同題重測 → 新句反例」。

應用版第 1、11、12、13、16、17、18、20 題依 B 定稿重新判定。比對時以[應用版路由測試](https://github.com/draiagent/ai-to-agent-life-game/blob/8e90e4db1dd577d7a8bc778086fa8d28636d4790/tests/g3.test.js)為準，保留舊欄位供追溯。

[版本紀錄](CHANGELOG.md) · [貢獻說明](CONTRIBUTING.md) · [授權](LICENSE)（保留所有權利） · [發布說明](docs/release.md)

## 作者

AI Coach 益力康陳董 x CGM Coach 血糖教練 | 2026 AI to Agent | 2027 AI to AGI Agent

素材來源與排除範圍見 [LICENSE](LICENSE)。
