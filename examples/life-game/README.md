# 人生遊戲贏家法則Agent｜從一本書到一個 Agent

把章節當成選用清單。使用者不用知道章名，也不必先讀完整本書。這個教學案例依《人生遊戲贏家法則》相關圖卡整理，聚焦日常反思，不提供診斷、投資決定或成功保證。

## 怎麼試

開啟能讀取專案檔案的 Agent，讓它讀取[總調度指令](skills/life-game-agent/SKILL.md)及所選章節。可直接輸入下列任務，無須連接外部服務。

> 請依 examples/life-game/skills/life-game-agent/SKILL.md 執行。按章節名稱讀取同層技能資料夾內的 SKILL.md。我的困擾是「我總是錯過機會，這次面試一定也會失敗。」

### 示範追問與交付

「總是」和「一定」只能提示候選章。先問「你現在最想先處理哪件事？」避免替使用者假定目標。

假設他補充「昨天錯過報名，我總是錯過機會。現在只剩十分鐘，所以面試一定失敗。我想先用好這十分鐘。」

- **主章 10**　剩十分鐘是事實，面試一定失敗是推論。
- **輔章 03**　把「總是錯過」縮回能確認的那一次經驗。
- **今日行動**　用這十分鐘挑一道最擔心的面試題，開口試答一次。

這是教學示例。驗收時核對時間限制、是否只交付一件事，以及有沒有承諾錄取。若回報「試答完成，但講不出具體貢獻」，接著核對實際經歷，不代寫不存在的成績。

[對照五天實測中的追問與修正](https://github.com/draiagent/ai-to-agent-life-game/blob/8e90e4db1dd577d7a8bc778086fa8d28636d4790/docs/H-MVP-實測紀錄.md)

## 從圖卡找到執行規格

[整體架構](cards/01-VAE.png) → [判斷分支](cards/02-VAD.png) → [七步任務](cards/03-VAC.png) → [總調度 VSC](cards/04-VSC-Dispatcher.png)

[四張可編輯 SVG](cards/editable/) · [十章備份規格](skills/life-game-agent/references/)

|章節圖卡|對應技能|
|---|---|
|[01 人生是一場遊戲](cards/05-VSC-01.png)|[life-game](skills/life-game/SKILL.md)|
|[02 富裕法則](cards/05-VSC-02.png)|[prosperity](skills/prosperity/SKILL.md)|
|[03 語言的力量](cards/05-VSC-03.png)|[power-of-words](skills/power-of-words/SKILL.md)|
|[04 不抵抗法則](cards/05-VSC-04.png)|[non-resistance](skills/non-resistance/SKILL.md)|
|[05 因果報應法則與寬恕法則](cards/05-VSC-05.png)|[karma-forgiveness](skills/karma-forgiveness/SKILL.md)|
|[06 拋下重擔](cards/05-VSC-06.png)|[release-burden](skills/release-burden/SKILL.md)|
|[07 愛的法則](cards/05-VSC-07.png)|[law-of-love](skills/law-of-love/SKILL.md)|
|[08 遵循直覺的指導](cards/05-VSC-08.png)|[intuition](skills/intuition/SKILL.md)|
|[09 完美的自我表現](cards/05-VSC-09.png)|[self-expression](skills/self-expression/SKILL.md)|
|[10 拒絕與認可](cards/05-VSC-10.png)|[denial-affirmation](skills/denial-affirmation/SKILL.md)|

先讀獨立技能，無法取得時才使用相應的內附規格，並標明來源。技能更新時同步比對 VSC 及內附版本。技能目錄中的介面設定由相容平台選用，下載檔案不會自動安裝。

## 換成自己的課程

保留「從原話找依據、需要時追問、只交付一件可行動的事」的設計。將章名換成課程能力，改寫啟動條件、反例和驗收標準。例如簡報課可以把「內容太多」和「臨場緊張」拆成不同技能，前者練刪減訊息，後者練開場。先從兩個容易混淆的需求開始。
