---
title: "02｜把規則變成護欄：權限分區、驗證腳本與新增流程"
slug: "guardrails-and-verifier"
category: "Lab Log"
phase: "Phase 1"
date: "2026-11-23"
status: "Published"
tags: ["guardrails", "verify-py", "notion-schema", "sop"]
summary: "記錄 Louness 第一道自動化護欄的實作：權限分區設計、verify.py 檢查項目、Notion 欄位對應，以及新增頁面的完整流程。"
links: ["harness-blueprint", "concept-agent-vs-skill-vs-harness"]
notion_sync: "pending"
---

# 02｜把規則變成護欄：權限分區、驗證腳本與新增流程

> 光靠文字提醒 AI「不要改壞版面」是不夠的；真正可靠的 Harness，必須擁有一支不帶主觀判斷的確定性驗證腳本（Deterministic Verifier）。

## 一、三級權限分區設計

在 `AGENTS.md` 中，我們把 Louness 專案的檔案依風險分成三個區域，對應 `concept-agent-vs-skill-vs-harness` 所談的軟限制基礎：

- **🟢 自由新增區（`entries/`、`pages/`）**：AI 在新增筆記時可自由建立新檔案，但必須遵守小寫英文 kebab-case slug 命名。
- **🟡 受控更新區（`data/wiki-index.js`、`index.html`、`NOTES.md`、`LOG.md`）**：只能依照既有格式增補新條目或進度狀態，不得任意刪除既有結構。
- **🔴 受保護唯讀區（`core/style.css`、`core/site.js`、`scripts/verify.py`）**：除非使用者明確下令改版，否則 AI 在日常新增內容時完全禁止修改這三個核心檔案。

## 二、`scripts/verify.py` 檢查了哪些項目？

這支僅依賴 Python 3 標準庫的腳本，會在每次改動後進行 7 項自動化稽核：

1. **核心檔案完整性**：確認 `AGENTS.md`、`NOTES.md`、`LOG.md`、`core/`、`data/wiki-index.js` 與 `skills/new-wiki-entry/SKILL.md` 均存在。
2. **受保護設計變數檢查**：驗證 `core/style.css` 仍完整保留核心色票 CSS 變數。
3. **Markdown Frontmatter 稽核**：檢查每份 `entries/*.md` 的檔名 slug 格式、必填欄位、`category` 與 `status` 允許值，以及 `YYYY-MM-DD` 日期格式。
4. **正本與網頁一對一對應**：確保每一份 `entries/<slug>.md` 都有對應的 `pages/<slug>/index.html`，且不存在沒有正本的孤兒頁面資料夾。
5. **條目 HTML 結構與路徑檢查**：確認 `<body data-root="../../" data-slug="<slug>">`、核心 CSS/JS 引用、`wiki-infobox` 存在，且禁止出現以 `/` 開頭的根絕對路徑與本地斷鏈。
6. **全站索引同步與雙向連結檢查**：解析 `data/wiki-index.js`，驗證與 `entries/*.md` 數量與 slug 完全一致，且所有 `links` 指向的目標 slug 皆真實存在。
7. **首頁卡片覆蓋檢查**：確認 `index.html` 已連向每一篇已建立的條目網頁，且站內連結無破圖。

## 三、為什麼 Markdown 正本要對齊 Notion 欄位？

為了讓後續透過 Notion MCP 同步實驗進度時不需要人工重貼整理，`entries/*.md` 的 Frontmatter 欄位直接對應 Notion Database 的屬性設計：

| Markdown 欄位 | Notion 屬性名稱 | Notion 欄位型別 | 設計用途 |
| :--- | :--- | :--- | :--- |
| `title` | `Name` | `Title` | 筆記主標題 |
| `category` | `Category` | `Select` | 區分 Lab Log / Concept / Architecture / Tooling |
| `phase` | `Phase` | `Select` | 追蹤屬於 Harness 第幾階段進度 |
| `status` | `Status` | `Status` / `Select` | 追蹤知識成熟度（Seed → Evergreen / Published） |
| `tags` | `Tags` | `Multi-select` | 跨主題關鍵字標籤 |
| `notion_sync` | `Page ID` | `Rich Text` | 記錄 `pending` 或同步後的 Notion Page ID |

## 四、如何驗證這套規則真的有用？

本頁（`guardrails-and-verifier`）本身就是依照 `AGENTS.md` 與 `skills/new-wiki-entry/SKILL.md` 的五步驟流程寫入，最後再透過 `python scripts/verify.py` 確認與 `harness-blueprint` 的雙向連結（Backlinks）、首頁卡片與索引全部一致。這證明只要規則與驗證器同時就位，後續無論交給哪一個 AI 接手擴充，都能維持一致的品質。
