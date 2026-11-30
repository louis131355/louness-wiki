# AGENTS.md — Louness 實驗筆記 Wiki 專案憲法

> 這份文件是 **Louness**（個人 Agent & Harness 實驗筆記 Wiki）的最高開發規範與協作邊界。
> 任何 AI Agent 或人類協作者在動手修改專案前，必須先閱讀本文件，並遵守權限分區與驗證迴圈。

---

## 一、專案定位與願景

- **網站名稱**：**Louness**（Agent & Harness 實驗筆記 Wiki）
- **核心目標**：用「**Markdown 正本（`entries/`）→ 靜態 Wiki 網頁（`pages/`）→ 自動化驗證護欄（`scripts/verify.py`）**」的生產線，持續累積 AI Agent、Harness Engineering、權限控管與知識圖譜的實驗紀錄。
- **雙重用途設計**：
  1. **Phase 1（目前）**：純靜態、零建置工具的 Wiki 網站（可雙擊本機 `file://` 開啟，也可直接部署於 GitHub Pages）。
  2. **Phase 2 / 3（預留擴充）**：同一份 `entries/*.md` 正本格式直接對應 Notion 資料庫屬性（方便 Notion MCP 同步），同時作為未來 **LLM Wiki Agent** 自動編寫、維護雙向連結（Backlinks）與知識庫的標準工作區。

---

## 二、開工前必讀順序

每次展開新對話或執行任務前，請依序讀取以下檔案：

1. `AGENTS.md`（本檔）：確認整體架構、設計系統、權限分區與禁止事項。
2. `NOTES.md`：查看目前專案進度、待辦清單與上次交辦細節。
3. `LOG.md`：確認近期是否調整過架構或規範決策。
4. 對應任務的 Skill（例如新增條目時必讀 `skills/new-wiki-entry/SKILL.md`）。

---

## 三、目錄結構與權限分區（Permission Zones）

本專案透過「分區權限」建立 Agent 操作的軟邊界，並搭配 `scripts/verify.py` 作為確定性驗證護欄：

```text
louness/                  （GitHub repo 根目錄，也是 GitHub Pages 發布根）
├── AGENTS.md             ← 【專案憲法】AI 必讀規則（非必要勿隨意刪改）
├── NOTES.md              ← 【現況白板】進度與待辦，每次收尾更新
├── LOG.md                ← 【決策歷史】架構與規則變更紀錄（只增不刪）
├── README.md             ← 【專案首頁說明】給 GitHub 訪客的說明
├── .nojekyll             ← 關閉 GitHub Pages Jekyll 處理
├── .gitignore            ← Git 忽略清單
├── index.html            ← 【Wiki 總覽首頁】含路線圖、篩選列與條目卡片清單
├── core/                 ← 🔴 受保護唯讀區（共用 CSS / JS 核心）
│   ├── style.css
│   └── site.js
├── data/                 ← 🟡 受控更新區（全站條目索引資料）
│   └── wiki-index.js
├── entries/              ← 🟢 自由新增區（Markdown 內容正本，Notion 同步來源）
│   └── <slug>.md
├── pages/                ← 🟢 自由新增區（對應的靜態 Wiki 網頁）
│   └── <slug>/
│       └── index.html
├── skills/               ← 【任務技能包】特定任務的詳細 SOP 與模板
│   └── new-wiki-entry/
│       └── SKILL.md
└── scripts/              ← 🔴 受保護唯讀區（確定性驗證護欄）
    └── verify.py
```

### 權限分區矩陣

| 權限等級 | 包含路徑 | 允許的操作規則 |
| :--- | :--- | :--- |
| 🟢 **自由新增區** | `entries/<slug>.md`<br>`pages/<slug>/index.html` | 可依規則自由建立與編輯條目內容；若需修改既有條目，必須保持 slug 不變並同步更新正本與網頁。 |
| 🟡 **受控更新區** | `data/wiki-index.js`<br>`index.html`（僅條目卡片區）<br>`NOTES.md`、`LOG.md` | 只能依固定格式**增補或更新**條目索引與狀態紀錄；禁止刪除既有未要求移除的條目或改壞版面結構；`LOG.md` 只增不刪。 |
| 🔴 **受保護唯讀區** | `core/style.css`<br>`core/site.js`<br>`scripts/verify.py` | **預設禁止修改**。除非使用者明確要求「修改核心樣式／互動功能／驗證規則」，否則任何內容更新不得更動這些檔案。 |

---

## 四、命名與路徑慣例

1. **Slug 命名鐵則**：
   - 一律使用**小寫英文 kebab-case**（正則：`^[a-z0-9]+(?:-[a-z0-9]+)*$`），只允許 `a-z`、`0-9` 與連字號 `-`，禁止空白、底線或中文字元。
   - 三處必須完全一致：`entries/<slug>.md`、`pages/<slug>/index.html`、`data/wiki-index.js` 中的 `"slug"` 與 `"path"`。
2. **全面使用相對路徑（禁止以 `/` 開頭）**：
   - 為了同時支援本機雙擊 `file://` 開啟與 GitHub Pages 子路徑（`https://<user>.github.io/<repo>/`），所有站內 `href` 與 `src` **禁止使用開頭斜線 `/`**。
   - 首頁 `index.html` 引用資源：`core/style.css`、`data/wiki-index.js`、`core/site.js`、`pages/<slug>/index.html`。
   - 條目頁 `pages/<slug>/index.html` 引用資源：`../../core/style.css`、`../../data/wiki-index.js`、`../../core/site.js`、`../../index.html`。
   - 條目互相連結（Wiki Link）：`../<target-slug>/index.html`（務必顯式寫出 `/index.html`，確保 `file://` 直接可點擊）。

---

## 五、Wiki 視覺設計系統與元件規範

視覺調性：**編輯室知識庫／數位花園（Editorial Wiki）**——低疲勞米白紙感底色、高對比深墨文字、鈷藍維基連結、左側固定知識樹、右側自動目錄與底部雙向連結（Backlinks）。

### 1. 色票（`:root` CSS 變數，嚴禁於頁面內覆蓋或硬編碼衝突色彩）

```css
--bg: #F8F7F4;           /* 全站背景（溫潤米白） */
--surface: #FFFFFF;      /* 卡片、內頁與資訊框底色 */
--surface-muted: #F1EFEA;/* 次要區塊、表格表頭、代碼框底 */
--ink: #1F242B;          /* 主文字（深炭墨） */
--ink-muted: #5C6672;    /* 次要說明、Metadata 文字 */
--border: #E2DFD7;       /* 細框線與分隔線 */
--accent: #1E5AA8;       /* 主強調色／Wiki 連結藍 */
--accent-soft: #EBF2FC;  /* 淺藍標籤與高亮底 */
--teal: #1D7A6E;         /* 技巧／進行中／Evergreen 狀態 */
--teal-soft: #E6F4F1;
--amber: #B26A00;        /* 警告／注意／Seed 狀態 */
--amber-soft: #FDF3E1;
--crimson: #B42318;      /* 紅線／禁止規則 */
--crimson-soft: #FDECEB;
```

### 2. 字體與標點慣例

- **字體棧**：無襯線與內文使用 `Inter` + `Noto Sans TC`（系統備援）；程式碼與路徑、指令、slug 標籤使用 `JetBrains Mono` 等寬字體。
- **中文標點**：繁體中文敘述一律使用**全形標點符號**（，。、：「」！？（）），中英文混排時保留清晰閱讀節奏。

### 3. 標準頁面元件 class

在 `<article class="wiki-article">` 中應優先復用 `core/style.css` 定義好的元件：

- **條目資訊卡（Wiki Infobox）**：`<aside class="wiki-infobox">`（呈現分類、階段、狀態、更新日期、標籤與 Notion 同步狀態）。
- **重點提示框（Callout）**：
  - `.callout.callout-note`（補充說明／藍）
  - `.callout.callout-tip`（實作技巧／綠）
  - `.callout.callout-warn`（注意事項／琥珀）
  - `.callout.callout-rule`（不可違反的規則／紅）
- **資料表格**：`<div class="table-wrap"><table class="wiki-table">...</table></div>`（必須包 `.table-wrap` 以避免手機版橫向溢出）。
- **程式碼／指令區塊**：`<pre class="code-block"><code>...</code></pre>`。
- **架構圖／ASCII 流程框**：`<pre class="diagram-box">...</pre>`。
- **站內 Wiki 雙向連結**：`<a class="wiki-link" href="../<target-slug>/index.html">條目名稱</a>`。

---

## 六、Markdown 正本格式與 Notion 資料庫欄位對應

每篇條目必須先在 `entries/<slug>.md` 建立正本，檔案開頭必須包含完整 YAML Frontmatter，結構直接對齊未來的 Notion Database 屬性：

```yaml
---
title: "條目完整標題"
slug: "english-kebab-case"
category: "Lab Log"
phase: "Phase 1"
date: "2026-11-23"
status: "Published"
tags: ["tag-one", "tag-two"]
summary: "一句話說明這篇條目的核心內容與實驗結論。"
links: ["related-slug-1", "related-slug-2"]
notion_sync: "pending"
---
```

### 欄位允許值與 Notion 對應表

| Frontmatter 欄位 | 型別／允許值 | 對應 Notion Database Property | Notion Property 型別 |
| :--- | :--- | :--- | :--- |
| `title` | 字串（條目標題） | `Name` | `Title` |
| `slug` | 小寫 kebab-case 字串 | `Slug` | `Rich Text` |
| `category` | `Lab Log` \| `Concept` \| `Architecture` \| `Tooling` | `Category` | `Select` |
| `phase` | `Phase 1` \| `Phase 2` \| `Phase 3` | `Phase` | `Select` |
| `date` | `YYYY-MM-DD` | `Date` | `Date` |
| `status` | `Seed` \| `Growing` \| `Evergreen` \| `Published` | `Status` | `Status` / `Select` |
| `tags` | 字串陣列（英文小寫或中文關鍵詞） | `Tags` | `Multi-select` |
| `summary` | 一行摘要文字 | `Summary` | `Rich Text` |
| `links` | 站內關聯條目的 `slug` 陣列 | `Related Entries` | `Relation`（或文字索引） |
| `notion_sync` | `pending` \| `synced` \| Notion Page ID | `Sync State` / `Page ID` | `Rich Text` |

---

## 七、新增一篇 Wiki 條目的標準流程（SOP）

> 詳細範本與貼上即用骨架請讀取 `skills/new-wiki-entry/SKILL.md`。

1. **寫正本（Content First）**：先在 `entries/<slug>.md` 完成 Frontmatter 與結構化 Markdown 內容，確定 `links` 中引用的所有 slug 都存在（或將在同批次建立）。
2. **生成網頁**：依 `skills/new-wiki-entry/SKILL.md` 的骨架建立 `pages/<slug>/index.html`，保留 `data-root="../../"`、`data-slug="<slug>"`、`.wiki-infobox` 與 `#wiki-backlinks`。
3. **登錄索引資料**：在 `data/wiki-index.js` 的 `window.WIKI_INDEX` 陣列中加入該條目的 JSON 物件，確保 `links` 與 Markdown 正本完全一致。
4. **更新首頁目錄**：在 `index.html` 的 `.card-grid` 內加入對應的 `<article class="entry-card" data-category="...">` 卡片，連結指向 `pages/<slug>/index.html`。
5. **執行確定性驗證**：在專案根目錄執行 `python scripts/verify.py`，必須出現全數 `[PASS]` 且回傳碼為 `0`；若有 `[FAIL]`，必須立即修正直到通過。
6. **收尾紀錄**：更新 `NOTES.md` 的目前進度與待辦；若有變更規範或新增架構決策，同步追加至 `LOG.md`。

---

## 八、AI 行為紅線（Do / Don't）

### ✅ 必須做到（Do）
- 每次新增或修改內容前，先檢查 `NOTES.md` 與 `LOG.md`。
- 產出網頁前，必須先寫好或同步更新 `entries/<slug>.md` 正本。
- 站內互連時，同時維護 `<a class="wiki-link">` 超連結與 Frontmatter / `wiki-index.js` 的 `links` 陣列，讓頁面底部的「連入此頁（Backlinks）」能正確顯示知識關聯。
- 改完任何檔案後，務必執行 `python scripts/verify.py` 驗證全站結構。

### ❌ 嚴禁事項（Don't）
- **禁止繞過驗證**：不可未經 `scripts/verify.py` 通過就宣稱任務完成，也不得為了讓驗證通過而私自弱化或修改 `scripts/verify.py`。
- **禁止跨區修改**：新增條目時，不得修改 `core/style.css` 與 `core/site.js`。
- **禁止使用動態建置依賴或 `fetch()` 讀本地 JSON**：本專案不引入 Node.js / npm / bundler，且為了確保雙擊 `file://` 可開啟，索引資料一律透過 `<script src="...data/wiki-index.js">` 掛載於 `window.WIKI_INDEX`。
- **禁止根絕對路徑**：任何 HTML 屬性中不可出現 `href="/..."` 或 `src="/..."`。
- **禁止使用未經授權的外部圖片連結**：避免圖床失效破圖；圖解優先使用 `.diagram-box` 或將靜態圖檔存放於專案本地相對路徑。

---

## 九、未來擴充接口（Phase 2 & 3：LLM Wiki Agent 演進預留）

本架構刻意設計為可無痛演進至完整 Agent Harness：

1. **Skill 擴充（`skills/`）**：未來新增「Notion 同步 Skill（`notion-sync`）」、「LLM Wiki 自動整理與雙向連結縫合 Skill（`wiki-gardener`）」時，均以獨立資料夾存放於 `skills/<skill-name>/SKILL.md`，保持本檔簡潔。
2. **LLM Wiki Agent 介面**：未來的 LLM Wiki Agent 將以 `entries/*.md` 作為純文字知識圖譜來源，自動計算與補全 `links` 關聯、維持 `Seed → Growing → Evergreen` 的知識演化，再觸發生成器產出 `pages/` 並以 `scripts/verify.py` 作為最後驗收閘門（Gatekeeper）。
