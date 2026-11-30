# NOTES.md — Louness 實驗室現況白板

> 記錄目前專案狀態、已完成事項與下一步待辦。每次工作結束前更新。

## 目前狀態（2026-11-23）

- **Phase 1 網站原型（Louness）**：已完成本機建置並通過 `python scripts/verify.py`（32 passed, 0 failed）。
  - 既有 3 篇條目：`harness-blueprint`、`concept-agent-vs-skill-vs-harness`、`guardrails-and-verifier`。
  - 既有 Skill：`skills/new-wiki-entry/SKILL.md`。
- **LLM Wiki + 教學 HTML 簡報（`llm-wiki/`）**：已由 Louness Agent（搭配新增的 `skills/llm-wiki-slides/SKILL.md`）完成建置並通過 `python llm-wiki/scripts/verify_wiki_slides.py`（32 passed, 0 failed）。
  - `llm-wiki/raw/`：收錄 8 份原始資料（7 篇產業權威工程文獻 + Week 02 專題簡報）。
  - `llm-wiki/wiki/`：已編譯 8 篇來源筆記（`sources/`）、6 篇跨來源概念頁（`concepts/`）、`index.md` 與 `log.md`。
  - `llm-wiki/slides/index.html`：已產出 12 頁初學者互動教學簡報（含目錄總覽與 3 題即時批改測驗）。
  - `llm-wiki/WORKFLOW_GRAPH.md`：已完成 Loop / Graph 流程圖與實作反思紀錄。
  - `llm-wiki/LLM-Wiki-Progress-Report.pdf`（來源檔：`llm-wiki/report/llm-wiki-progress.html`）：已產出 4 頁純 LLM Wiki 進度報告 PDF（含 `raw/` 標題大綱、整理與查詢策略、HTML 生成流程與選材取捨理由）。
- **GitHub 上傳與公開網站部署（2026-11-30）**：
  - GitHub Repository：`https://github.com/louis131355/louness-wiki`（分支 `main`）。
  - Louness Wiki 首頁（GitHub Pages）：`https://louis131355.github.io/louness-wiki/`
  - LLM Wiki 12 頁教學簡報（GitHub Pages）：`https://louis131355.github.io/louness-wiki/llm-wiki/slides/`

## 下一步待辦（To-Do）

- [ ] 由使用者預覽 `llm-wiki/slides/index.html`（v1）與 `llm-wiki/wiki/index.md`，討論簡報內容、頁數或互動細節的下一輪微調。
- [ ] 由使用者檢視根目錄 Louness `index.html` 的風格與條目內容，決定是否將 `llm-wiki/` 成果也整合收錄為 Louness 條目。
- [x] 初始化 Git repository 並推上 GitHub，開啟 GitHub Pages 取得公開瀏覽網址。
- [ ] 透過已安裝的 Notion 插件（Notion MCP）建立對應的 Notion 資料庫，將 `entries/*.md` 同步過去並更新 `notion_sync` 欄位。
