---
name: new-wiki-entry
description: 在 Louness 實驗筆記 Wiki 中新增一篇條目，包含撰寫 Markdown 正本、產出靜態 HTML 頁面、更新索引與首頁目錄，並執行 verify.py 護欄檢查。
---

# Skill：新增 Louness Wiki 條目（`new-wiki-entry`）

> 使用時機：當使用者要求在 **Louness** 新增一篇筆記、概念條目、架構文件或實驗紀錄時，必須嚴格遵守本流程。

---

## 執行前置檢查

1. 確認已完成閱讀 `AGENTS.md`、`NOTES.md` 與 `LOG.md`。
2. 確認即將使用的 `slug` 符合小寫英文 kebab-case（`^[a-z0-9]+(?:-[a-z0-9]+)*$`），且尚未被 `entries/` 或 `pages/` 佔用。
3. 確認不可修改受保護區域（`core/style.css`、`core/site.js`、`scripts/verify.py`）。

---

## 五步驟標準作業流程

### 步驟一：建立 Markdown 正本（`entries/<slug>.md`）

先撰寫內容正本，所有語句使用繁體中文全形標點（，。、：「」！？）。開頭必須包含完整 Frontmatter：

```markdown
---
title: "條目標題（例：03｜讓 Agent 接上 Notion MCP）"
slug: "your-entry-slug"
category: "Lab Log"
phase: "Phase 2"
date: "2026-11-23"
status: "Published"
tags: ["agent", "mcp", "notion"]
summary: "一句話摘要這篇條目的核心目的與重點。"
links: ["harness-blueprint", "concept-agent-vs-skill-vs-harness"]
notion_sync: "pending"
---

# 條目標題

> 一句話導讀（對應網頁上的 `.lead` 段落）。

## 一、小節標題

內文說明，站內引用其他條目時請同步使用雙向連結格式。

## 二、小節標題

實作細節或表格整理。
```

- `category` 僅能為：`Lab Log`、`Concept`、`Architecture`、`Tooling`。
- `phase` 僅能為：`Phase 1`、`Phase 2`、`Phase 3`。
- `status` 僅能為：`Seed`、`Growing`、`Evergreen`、`Published`。
- `links` 陣列中列出的每個 slug 都必須真實存在（或於同批次一起建立）。

---

### 步驟二：產出靜態 Wiki 網頁（`pages/<slug>/index.html`）

複製下方標準 HTML 骨架並填入對應內容，**切勿修改 `data-root`、`data-slug` 與核心腳本引用順序**：

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>條目標題｜Louness Wiki</title>
  <meta name="description" content="一句話摘要這篇條目的核心目的與重點。">
  <link rel="stylesheet" href="../../core/style.css">
</head>
<body data-root="../../" data-slug="your-entry-slug">
  <header id="wiki-header" class="wiki-header">
    <div class="header-left">
      <button id="sidebar-toggle" class="icon-btn" type="button" aria-label="開啟側邊導覽列" aria-expanded="false">☰</button>
      <a class="brand" href="../../index.html">
        <span class="brand-name">Louness</span>
        <span class="brand-badge">WIKI</span>
      </a>
    </div>
    <div class="header-search">
      <label class="sr-only" for="wiki-search-input">搜尋 Wiki 條目</label>
      <input id="wiki-search-input" class="search-input" type="search" placeholder="搜尋條目、標籤或概念…（按 / 聚焦）" autocomplete="off">
      <div id="wiki-search-results" class="search-results" hidden></div>
    </div>
  </header>

  <div id="sidebar-backdrop" class="sidebar-backdrop" hidden></div>

  <div class="wiki-layout">
    <aside id="wiki-sidebar" class="wiki-sidebar" aria-label="Wiki 知識目錄">
      <nav id="wiki-sidebar-nav" class="sidebar-nav"></nav>
    </aside>

    <main class="wiki-main">
      <article class="wiki-article">
        <nav class="breadcrumbs" aria-label="麵包屑導覽">
          <a href="../../index.html">Louness 首頁</a>
          <span aria-hidden="true">/</span>
          <span>Lab Log</span>
          <span aria-hidden="true">/</span>
          <span>your-entry-slug</span>
        </nav>

        <header class="article-header">
          <div class="article-meta-row">
            <span class="badge badge-accent">Lab Log</span>
            <span class="badge badge-teal">Phase 2</span>
            <span class="badge badge-neutral">Published</span>
          </div>
          <h1>條目標題</h1>
          <p class="lead">一句話摘要或導讀文字。</p>
        </header>

        <aside class="wiki-infobox" aria-label="條目資訊卡">
          <div class="infobox-title">條目資訊（Metadata）</div>
          <dl class="infobox-grid">
            <dt>Slug</dt><dd><code>your-entry-slug</code></dd>
            <dt>分類</dt><dd>Lab Log</dd>
            <dt>階段</dt><dd>Phase 2</dd>
            <dt>狀態</dt><dd>Published</dd>
            <dt>更新日期</dt><dd>2026-11-23</dd>
            <dt>Notion 同步</dt><dd><code>pending</code></dd>
          </dl>
          <div class="tag-list">
            <span class="tag">#agent</span>
            <span class="tag">#mcp</span>
          </div>
        </aside>

        <section>
          <h2>一、小節標題</h2>
          <p>內文說明。站內互連範例：<a class="wiki-link" href="../harness-blueprint/index.html">從 Agent 到 Harness</a>。</p>
        </section>

        <section id="wiki-backlinks" class="backlinks-panel" aria-label="雙向關聯條目"></section>
      </article>
    </main>

    <aside id="wiki-toc" class="wiki-toc" aria-label="本頁目錄">
      <div class="toc-title">本頁目錄</div>
      <nav id="wiki-toc-list" class="toc-list"></nav>
    </aside>
  </div>

  <script src="../../data/wiki-index.js"></script>
  <script src="../../core/site.js"></script>
</body>
</html>
```

---

### 步驟三：更新全站索引（`data/wiki-index.js`）

在 `window.WIKI_INDEX` 陣列中新增一筆合法的 JSON 物件（務必確保最後一筆後沒有多餘尾隨逗號）：

```json
{
  "slug": "your-entry-slug",
  "path": "pages/your-entry-slug/index.html",
  "title": "條目標題",
  "category": "Lab Log",
  "phase": "Phase 2",
  "date": "2026-11-23",
  "status": "Published",
  "tags": ["agent", "mcp", "notion"],
  "summary": "一句話摘要這篇條目的核心目的與重點。",
  "links": ["harness-blueprint", "concept-agent-vs-skill-vs-harness"]
}
```

---

### 步驟四：更新首頁條目卡片（`index.html`）

在 `index.html` 的 `<div class="card-grid" id="entry-card-grid">` 內新增對應的卡片（可加在最新位置或依編號排序）：

```html
<article class="entry-card" data-category="Lab Log">
  <div class="card-top">
    <span class="badge badge-accent">Lab Log</span>
    <span class="card-date">2026-11-23</span>
  </div>
  <h3><a href="pages/your-entry-slug/index.html">條目標題</a></h3>
  <p>一句話摘要這篇條目的核心目的與重點。</p>
  <div class="card-footer">
    <span class="badge badge-teal">Phase 2</span>
    <span class="card-link-hint">閱讀條目 →</span>
  </div>
</article>
```

---

### 步驟五：執行驗證護欄與更新白板

在專案根目錄執行：

```bash
python scripts/verify.py
```

1. 若出現任何 `[FAIL]`，必須立即修復直到全部輸出 `[PASS]` 且回傳碼為 `0`。
2. 通過驗證後，更新 `NOTES.md` 的已完成條目清單與下一步待辦。
