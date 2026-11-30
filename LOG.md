# LOG.md — Louness 架構與規則變更紀錄

> 只記錄「會影響未來檔案與協作方式」的重要決策，採只增不刪原則。

---

## 2026-11-23｜初始化 Louness Wiki 與 Phase 1 Harness 架構

- **網站定位**：定名為 **Louness**，採用編輯室風格的靜態 Wiki / Digital Garden 架構，作為個人 Agent & Harness 實驗筆記站，並預留未來銜接 Notion 同步與 LLM Wiki Agent 的結構。
- **目錄與權限分區**：
  - 設立「自由新增區（`entries/`、`pages/`）」、「受控更新區（`data/wiki-index.js`、`index.html` 卡片清單、`NOTES.md`、`LOG.md`）」與「受保護唯讀區（`core/`、`scripts/verify.py`）」。
- **無障礙開箱與 GitHub Pages 相容決策**：
  - 全站全面採用**相對路徑**（禁用開頭 `/`），確保本機 `file://` 直接雙擊與 GitHub Pages 子路徑都能正常運作。
  - 全站索引採 `data/wiki-index.js`（掛載 `window.WIKI_INDEX`）搭配靜態 `index.html` 卡片，避免本機 `file://` 環境下使用 `fetch()` 讀 JSON 觸發 CORS 阻擋。
- **確定性驗證護欄**：建立純 Python 3 標準庫撰寫的 `scripts/verify.py`（無需 Node.js 或第三方套件），強制檢核正本欄位、網頁結構、索引同步、斷鏈與路徑規範。
- **Notion 同步對齊**：在 `entries/*.md` 的 YAML Frontmatter 預先設計 `category`、`phase`、`date`、`status`、`tags`、`summary`、`links`、`notion_sync` 欄位，直接對應 Notion Database 屬性。

---

## 2026-11-23｜新增 `llm-wiki-slides` Skill 與獨立 `llm-wiki/` 知識庫及教學簡報工作區

- **Skill 擴充**：新增 `skills/llm-wiki-slides/SKILL.md`，讓 Louness Agent 能以 `llm-wiki/wiki/` 為唯一知識來源，遵循 `AGENTS.md` 色票與相對路徑規範產出教學型 HTML 簡報。
- **獨立工作區隔離**：於 `llm-wiki/` 建立三層架構（`raw/` 8 份原始來源、`wiki/` 8 篇來源筆記 + 6 篇綜合概念頁 + `index.md` + `log.md`、`slides/` 12 頁 `slide-plan.md` + `index.html`），不更動既有根目錄受保護核心 `core/` 與 `scripts/verify.py`。
- **Shift-Left 驗證護欄**：新增純 Python 3 標準庫驗證腳本 `llm-wiki/scripts/verify_wiki_slides.py`，把關 `[[wikilink]]` 完整性、概念頁跨來源引用數（`>= 2`）、`slide-plan.md` 前置檢查與單頁教學字數上限。
