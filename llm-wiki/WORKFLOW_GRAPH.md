# WORKFLOW_GRAPH.md — LLM Wiki 與教學簡報的 Loop / Graph 設計與反思

> 本文件對應作業「步驟三：說明你的 loop / graph 設計」與「步驟四：進行反思」，完整記錄 **Louness Agent** 如何從 8 份原始資料建構 LLM Wiki，並編譯出初學者教學簡報。

---

## 一、整體流程圖（Graph v1 → v2）

整個作業流程分為兩個串接的子圖：**Part A（知識建構迴圈）** 負責把原始文章煉成結構化知識；**Part B（簡報編譯圖）** 則只讀取編譯後的 Wiki，將知識轉化為低門檻的教學簡報。

```text
═══════════════════════════════════════════════════════════════════════
  Part A：Wiki 建構迴圈（Ingest Loop — 對 raw/01 ~ 08 逐篇重複執行）
═══════════════════════════════════════════════════════════════════════

  [A1] 讀取 1 份 raw/*.md（保持原始檔案唯讀）
         │
         ▼
  [A2] 查詢 wiki/index.md 與既有 concepts/*.md（確認已有概念，防止重複造頁）
         │
         ▼
  [A3] 生成 wiki/sources/src-*.md + 建立／縫合更新 wiki/concepts/*.md（補 [[wikilink]]）
         │
         ▼
  ◆ [Gate 1：Wiki Lint 檢查]
     ・來源 URL 與歸屬有無漏標？
     ・所有 [[slug]] 是否皆存在？
     ・新資料是否推翻或補充既有概念（例如 PPT 指出 Harness 非強制邊界）？
         ├── [不通過] ──▶ 退回 [A3] 修補連結或更新概念衝突說明
         └── [通過]   ──▶ [A4] 追加紀錄至 wiki/log.md & 更新 wiki/index.md
                              │
                              └──▶ (若仍有下一篇 raw) 回到 [A1] 繼續迴圈

═══════════════════════════════════════════════════════════════════════
  Part B：教學簡報編譯圖（Slides Graph — 由 Louness Agent + Skill 執行）
═══════════════════════════════════════════════════════════════════════

  [B1] 依新手認知順序查詢 wiki/（動機 → 定義 → Harness → 隔離 → K8s/CI → 閉環）
         │
         ▼
  [B2] 先撰寫 slides/slide-plan.md（逐頁目標、生活比喻、要點、字數預算、Wiki 來源）
         │
         ▼
  ◆ [Gate 2（Shift-Left 前置審查）]  ◀── ★ v2 新增提前檢查節點
     ・每頁是否明確列出真實存在的 Wiki slug？
     ・單頁規劃是否超過新手閱讀上限（<= 650 字元）？
     ・專有名詞是否先給白話比喻再進技術名詞？
         ├── [不通過] ──▶ 退回 [B1/B2] 拆頁或刪減過密重點（不浪費成本改 HTML）
         └── [通過]   ──▶ [B3] 依 AGENTS.md 設計系統生成 slides/index.html
                                │
                                ▼
                          ◆ [Gate 3：Deterministic Verifier（verify_wiki_slides.py）]
                             ・計數投影片是否與 slide-plan.md 一致
                             ・檢查每頁 data-wiki-sources 與 wiki/ 一對一存在
                             ・實際計算每頁可見字數是否爆量
                             ・檢查 Louness 色票變數、語系與零根絕對路徑 '/'
                                ├── [不通過] ──▶ 依精確報錯退回 [B2] 或 [B3] 修正
                                └── [通過]   ──▶ 交付 v1 簡報並紀錄實測反思
```

---

## 二、步驟三說明：設計邏輯與迴圈／檢查點分工

### 1. 哪些步驟會重複執行？
- **Ingest Loop（`[A1] → [A2] → [A3] → [Gate 1] → [A4]`）** 會針對 8 份原始資料重複執行 8 輪。第 1～4 輪主要在建立控制層概念（`workflows-vs-agents`、`coding-harness-architecture`、`guides-and-sensors`）；第 5～7 輪則建立安全隔離與治理概念；到了第 8 輪消化使用者的 Week 02 PPT 時，Agent 不會另外開一篇孤島文章，而是回頭把「Harness 非強制安全邊界」與「K8s `kind` 六個月實驗規劃」縫合進前面已建好的 6 篇概念頁裡。
- **生成與驗證迴圈（`[B2]/[B3] → [Gate 3]`）**：一旦自動化驗證腳本回報字數過多、引用 slug 拼錯或結構缺漏，流程就會被打回上一節點修正並重跑驗證，直到全數通過。

### 2. 哪些地方需要檢查或重新生成？
- **Gate 1（Wiki 知識一致性檢查）**：確保 `[[wikilink]]` 不會指向不存在的頁面、概念頁真的整合了多篇來源，以及後進的資料不會和先前的條目互相打架。
- **Gate 2（`slide-plan.md` 前置教學檢查）**：在寫任何 HTML 標籤前，先檢查「初學者讀不讀得懂」、「有沒有憑空編造 Wiki 裡沒有的內容」、「一頁會不會塞太多字」。
- **Gate 3（`verify_wiki_slides.py` 確定性驗收）**：用純程式檢查取代肉眼檢查，強制把關 HTML 結構、資料來源屬性與單頁字數上限。

### 3. 為什麼這樣設計？
- **解耦「知識整理」與「簡報排版」**：把 raw 資料先煉成 Wiki，AI 做簡報時只需要查精煉過的概念頁，不會被 8 篇長文塞爆 Context Window，也確保每一頁簡報都有明確知識出處。
- **避免過早生成 HTML 的浪費**：先經過 `slide-plan.md` 再生成單檔靜態網頁，一旦發現章節順序不順或某頁太擠，改文字大綱的成本遠低於重寫 HTML/CSS 排版。
- **把「模糊規則」轉成「確定性腳本」**：延續 Louness 的 Harness 核心精神，由 `verify_wiki_slides.py` 作為最後閘門，不讓 AI 在沒確認品質前就自行宣告完成。

---

## 三、步驟四反思：實作觀察與把檢查往前移（v1 → v2）

### 1. 本次實際執行後，哪一個節點最常出錯或最脆弱？
- **最脆弱節點 A — Ingest Loop 的 `[A3] 雙向連結與總目錄同步`**：
  在 8 篇資料逐篇消化並縫合 6 篇概念頁的過程中，總共產生了 14 個 slug 與多處 `[[wikilink]]`。實作 `wiki/log.md` 時就曾出現把總目錄寫成 `[[wiki-index]]` 的誤標（但 `wiki/index.md` 並不在 `sources/` 或 `concepts/` 可解析條目內）。一旦沒有自動檢查，這類細微的命名漂移很容易留下斷鏈或漏登錄條目。
- **最容易失控節點 B — 簡報生成階段的「資訊過載與無根據擴寫」**：
  面對 8 份技術含量高的來源（特別是 K8s Security、OPA Rego 與 OWASP），如果直接叫 AI 產出 `slides/index.html`，模型很容易把概念頁的表格與條列全文搬進投影片，導致單頁破千字、初學者看不懂，或為了湊版面而寫進 Wiki 沒記錄的說法。

### 2. 我發現問題後，把檢查往前移到了哪一個步驟？
- **將雙向連結與索引覆蓋檢查綁進每輪 Ingest（Gate 1）與 `verify_wiki_slides.py`**：
  在撰寫 `wiki/log.md` 發現 `[[wiki-index]]` 容易造成誤判後，立刻將其改為明確檔案路徑 `` `wiki/index.md` ``，並透過 `verify_wiki_slides.py` 掃描全部 16 份 `wiki/*.md` 的 `[[slug]]` 與 `index.md`／`log.md` 覆蓋率，確保 14 個來源與概念 slug 零斷鏈、零遺漏。
- **把「知識出處核對」與「字數上限控管」從 HTML 驗收（Gate 3）左移至 `slide-plan.md`（Gate 2）**：
  在寫出任何 HTML 標籤前，先在 `slides/slide-plan.md` 強迫每頁列出「白話破題＋字數預算＋`Wiki 來源：`」。因為先過了 Gate 2，後續編譯出的 12 頁 `slides/index.html` 在初次跑 `python llm-wiki/scripts/verify_wiki_slides.py` 時，單頁最高字數僅 **445 字元**（遠低於 700 字元上限），**32 項檢查一次全數 `[PASS]`（0 failed）**，完全免去重寫 HTML 排版的返工成本。

### 3. 我有沒有因此修改 Workflow / Graph？為什麼？
- **有，從 Graph v1 演進為 Graph v2（並將新規則固化進 `skills/llm-wiki-slides/SKILL.md`）**：
  - **新增 Gate 2（Shift-Left 前置審查）**：不允許從 Wiki 直接跳去生成 `index.html`，一定要先生成帶 `Wiki 來源：` 標註與字數預算的 `slide-plan.md`。
  - **新增雙層驗證器分離**：根目錄保留 Louness 全站護欄 `scripts/verify.py`，並在 `llm-wiki/scripts/verify_wiki_slides.py` 獨立實作 LLM Wiki 的 `[[wikilink]]` 檢驗、概念頁跨來源（`>= 2` sources）強制檢查，以及投影片字數預算與 `data-wiki-sources` 稽核。
  - **原因**：符合我們從 `AGENTS.md` 延續下來的 Harness 核心原則——把「靠人工盯」的規則轉成「提前攔截 + 確定性腳本自動把關」，後續不管新增第 9 篇 raw 資料還是重新生成 v2 教學簡報，品質都能穩定重現。
