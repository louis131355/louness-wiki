---
name: llm-wiki-slides
description: 讓 Louness Agent 以 llm-wiki/wiki/ 作為唯一知識來源，先產出結構化 slide-plan.md 並通過前置檢查，再生成遵循 Louness 設計系統與雙向來源標註的教學型單檔 HTML 簡報。
---

# Skill：從 LLM Wiki 生成教學型 HTML 簡報（`llm-wiki-slides`）

> 本 Skill 延伸自 Louness 專案憲法（`AGENTS.md`），專責把 `llm-wiki/wiki/` 內已驗證的知識編譯為「零基礎新手也看得懂」的互動式教學 HTML 簡報。

---

## 一、繼承自 `AGENTS.md` 的硬性規範

1. **設計系統色票（必須完整定義於簡報 `<style>` 的 `:root`）**：
   - `--bg: #F8F7F4`、`--surface: #FFFFFF`、`--surface-muted: #F1EFEA`
   - `--ink: #1F242B`、`--ink-muted: #5C6672`、`--border: #E2DFD7`
   - `--accent: #1E5AA8`、`--accent-soft: #EBF2FC`
   - `--teal: #1D7A6E`、`--teal-soft: #E6F4F1`
   - `--amber: #B26A00`、`--amber-soft: #FDF3E1`
   - `--crimson: #B42318`、`--crimson-soft: #FDECEB`
2. **字體與標點**：無襯線內文使用 `Inter` + `Noto Sans TC`，程式碼與 slug 標籤使用 `JetBrains Mono`；繁體中文一律使用全形標點符號（，。、：「」！？（））。
3. **純靜態與相對路徑鐵則**：
   - 不使用外部 JS 框架或 `fetch()` 讀取本機檔案，確保雙擊 `file://` 與 GitHub Pages 皆可直接操作。
   - 任何本地 `href` / `src` 嚴禁以 `/` 開頭。
4. **權限邊界**：嚴禁修改根目錄的 `core/style.css`、`core/site.js`、`scripts/verify.py` 或既有 Louness 頁面；所有原始資料 `llm-wiki/raw/` 皆為唯讀。

---

## 二、核心原則：知識邊界與左移檢查（Shift-Left）

1. **Wiki 作為唯一知識來源（Single Knowledge Source）**：
   - 簡報所有技術論點、數據與架構名詞都必須能追溯至 `llm-wiki/wiki/concepts/` 或 `llm-wiki/wiki/sources/` 的具體條目，不得憑空腦補未經收錄的主張。
   - HTML 內每一張投影片 `<section class="slide">` 必須明確標註 `data-wiki-sources="slug-a,slug-b"`，並在投影片底部呈現對應的 Wiki 來源徽章。
2. **內容與大綱先行（`slide-plan.md`）**：
   - 不可跳過大綱直接寫 HTML。必須先產出 `llm-wiki/slides/slide-plan.md`，逐頁寫明：
     - 教學目標（Teaching Goal）
     - 白話比喻或破題引導（Beginner Analogy）
     - 精簡重點（字數預算控管在每頁 `<= 650` 可見字元內，互動測驗頁放寬至 `<= 950`）
     - `Wiki 來源：`（明確列出對應 slug）
3. **教學可讀性守則（Beginner-First）**：
   - 每頁只講一個核心問題，優先用「兩欄對照表、流程圖框、三層卡、Callout 提示框」取代大段密集文字。
   - 遇到專有名詞（如 `Harness`、`Pod Security`、`Policy-as-Code`、`gVisor`）必須先給生活化比喻或一句白話解釋，再放工程定義。

---

## 三、標準執行流程（SOP）

1. **讀取現況與 Schema**：先閱讀 `llm-wiki/WIKI_SCHEMA.md`、`llm-wiki/wiki/index.md` 與 `llm-wiki/WORKFLOW_GRAPH.md`。
2. **查詢 Wiki 挑選出題素材**：依初學者理解順序（問題動機 → 基本模型 → Harness 控制機制 → 隔離與安全邊界 → 整合閉環 → 實作測驗），從 `wiki/concepts/` 與 `wiki/sources/` 選出每頁素材。
3. **撰寫並預檢 `llm-wiki/slides/slide-plan.md`**：
   - 檢查每頁是否有白話破題。
   - 檢查每頁 `Wiki 來源：` 的 slug 是否皆存在於 `wiki/`。
   - 檢查單頁預計字元量是否低於上限，若過長則在寫 HTML 前先拆頁或精簡。
4. **生成自包含簡報 `llm-wiki/slides/index.html`**：
   - `<html lang="zh-Hant">`，包含頂部工具列（頁碼顯示、目錄總覽切換 `O`、上一頁／下一頁、進度條）、鍵盤快捷鍵（`ArrowLeft` / `ArrowRight` / `Space` / `Home` / `End` / `O` / `Escape`）、URL `#slide-N` 狀態同步，以及一頁可即時批改的互動小測驗。
5. **執行確定性護欄驗證**：
   - 執行 `python llm-wiki/scripts/verify_wiki_slides.py`，確認字數預算、Wiki 來源引用、投影片數量同步、Louness 色票與路徑規則全數顯示 `[PASS]`（回傳碼 `0`）。
   - 若本專案根目錄有既有網站驗證，同步確認 `python scripts/verify.py` 維持全數 `[PASS]`。
