# WIKI_SCHEMA.md — Louness LLM Wiki 知識庫結構與運作規範

> 這份文件定義 `llm-wiki/` 目錄的分層責任、Markdown Frontmatter 規格、雙向連結語法與三大核心操作（Ingest、Lint、Compile Slides）。

---

## 一、三層資料夾架構

```text
llm-wiki/
├── WIKI_SCHEMA.md              ← 本檔：知識庫格式與操作規範
├── WORKFLOW_GRAPH.md           ← Loop / Graph 流程設計與實作反思紀錄
├── raw/                        ← 【第 1 層：不可變原始資料區（唯讀）】
│   ├── 01-anthropic-building-effective-agents.md
│   ├── ...
│   └── 08-project-ppt-week02.md
├── wiki/                       ← 【第 2 層：LLM 編譯知識庫（核心記憶）】
│   ├── index.md                ← 全站條目總目錄與知識地圖
│   ├── log.md                  ← 逐篇 Ingest 與 Lint 執行紀錄（只增不刪）
│   ├── sources/                ← 單篇文獻精煉頁（src-01 ~ src-08）
│   └── concepts/               ← 跨文章綜合萃取的概念頁（6 篇以上）
├── slides/                     ← 【第 3 層：教學簡報輸出區】
│   ├── slide-plan.md           ← 逐頁教學大綱與 Wiki 來源對照稿
│   └── index.html              ← 可直接於瀏覽器執行的單檔教學簡報
└── scripts/
    └── verify_wiki_slides.py   ← 純 Python 3 確定性護欄腳本
```

---

## 二、Markdown Frontmatter 規格

### 1. 單篇來源頁（`wiki/sources/src-*.md`）

```yaml
---
title: "文獻標題"
slug: "src-01-short-name"
type: "source"
raw_file: "01-raw-filename.md"
author_org: "作者或發布機構"
url: "https://..."
ingested_at: "2026-11-23"
concepts: ["concept-slug-1", "concept-slug-2"]
---
```

### 2. 跨文獻概念頁（`wiki/concepts/*.md`）

```yaml
---
title: "概念完整標題"
slug: "concept-slug"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-01-short-name", "src-08-project-ppt-week02"]
related: ["other-concept-slug"]
---
```

- **Slug 命名鐵則**：必須為小寫英文 kebab-case，且與檔名（去掉 `.md`）完全一致。
- **跨來源綜合要求**：每篇 `wiki/concepts/*.md` 的 `sources` 欄位至少須引用 **2 篇以上**真實存在的 `src-*` 來源，確保概念頁不是單篇文章的重複抄寫，而是多來源對照後的知識結晶。
- **雙向連結語法**：正文中引用任何來源頁或概念頁時，一律使用 `[[target-slug]]` 格式，由 `verify_wiki_slides.py` 自動檢查有無斷鏈。

---

## 三、三大標準操作

1. **Ingest Loop（逐篇消化迴圈）**：
   - 一次只讀取 1 份 `raw/*.md`。
   - 先讀 `wiki/index.md` 掌握現有概念清單，避免重複建頁或定義打架。
   - 建立對應的 `wiki/sources/src-*.md`，並**新建或回頭更新**相關的 `wiki/concepts/*.md`（將新證據與邊界限制補進既有的概念頁中）。
   - 執行局部檢查後，將本次動作與異動清單追加到 `wiki/log.md` 與 `wiki/index.md`。
2. **Lint / Health Check（知識庫健檢）**：
   - 檢查所有 `[[wikilink]]` 是否都能解析到真實檔案。
   - 檢查概念頁是否都有 ≥ 2 篇來源支撐、是否有互相矛盾卻未標註的定義。
3. **Query & Compile Slides（查詢與教學簡報編譯）**：
   - 依教學受眾（零基礎新手）先規劃 `slides/slide-plan.md`，標明每頁引用的 Wiki slug，再編譯成 `slides/index.html`，最後交由 `verify_wiki_slides.py` 驗收。
