# Louness — Agent & Harness 實驗筆記 Wiki

**Louness** 是一個以 **Harness Engineering** 思維打造的個人知識庫與實驗筆記 Wiki。這個專案不只是單純的靜態網頁，而是透過 `AGENTS.md`（專案憲法）、`skills/`（任務技能包）與 `scripts/verify.py`（確定性驗證護欄）共同組成的 **AI 協作生產線**。

## 線上瀏覽（GitHub Pages）

- **Louness Wiki 首頁**：https://louis131355.github.io/louness-wiki/
- **LLM Wiki 12 頁互動教學簡報**：https://louis131355.github.io/louness-wiki/llm-wiki/slides/

## 專案特色

- **規則驅動（Rules-First）**：所有版面規範、權限邊界與新增流程都寫在 [`AGENTS.md`](./AGENTS.md)，任何 AI 接手都能穩定產出一致品質的頁面。
- **內容正本分離**：先撰寫結構化的 Markdown（`entries/<slug>.md`），再產出對應的靜態 Wiki 網頁（`pages/<slug>/index.html`），正本格式同時對齊 Notion 資料庫欄位。
- **零依賴純靜態 Wiki**：免 Node.js、免打包工具，支援即時站內搜尋、分類篩選、自動右側目錄（TOC）與底部雙向連結（Backlinks），直接放上 GitHub Pages 即可瀏覽。
- **確定性驗證護欄**：每次新增或修改頁面後執行 `python scripts/verify.py`，自動抓出命名錯誤、欄位缺失、索引不同步與斷鏈。

## 目錄一覽

```text
├── AGENTS.md                   # 專案憲法與 AI 協作規則
├── NOTES.md                    # 目前進度與待辦清單
├── LOG.md                      # 架構與規則決策紀錄
├── index.html                  # Wiki 總覽首頁
├── core/                       # 受保護核心樣式與互動腳本（style.css, site.js）
├── data/                       # 全站條目索引（wiki-index.js）
├── entries/                    # Markdown 內容正本（對應 Notion 資料庫結構）
├── pages/                      # 靜態 Wiki 條目網頁
├── skills/new-wiki-entry/      # 新增條目專用 Agent Skill（SKILL.md）
├── skills/llm-wiki-slides/     # LLM Wiki 教學簡報生成 Skill（SKILL.md）
├── scripts/verify.py           # 純 Python 3 驗證護欄腳本
└── llm-wiki/                   # LLM Wiki 工作區（8 份原始來源、14 篇編譯 Wiki、12 頁互動簡報與驗證腳本）
```

## 本機預覽與驗證

### 1. 本機預覽網頁
- **方式 A**：直接雙擊開啟根目錄的 `index.html`。
- **方式 B**：使用 Python 啟動本機伺服器：
  ```bash
  python -m http.server 8000
  ```
  接著在瀏覽器開啟 `http://localhost:8000/`。

### 2. 執行 Harness 驗證腳本
```bash
python scripts/verify.py
python llm-wiki/scripts/verify_wiki_slides.py
```
確認所有項目皆顯示 `[PASS]` 且回傳碼為 `0`，代表全站結構、雙向連結與規則完全符合規範。
