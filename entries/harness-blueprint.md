---
title: "01｜從 Agent 到 Harness：為什麼我先從 AGENTS.md 開始？"
slug: "harness-blueprint"
category: "Lab Log"
phase: "Phase 1"
date: "2026-11-23"
status: "Published"
tags: ["harness", "agents-md", "roadmap", "wiki"]
summary: "記錄 Louness 專案的起點：為什麼不直接 Vibe Coding 單頁網頁，而是先建立 AGENTS.md 與三階段 Harness 演進藍圖。"
links: ["concept-agent-vs-skill-vs-harness", "guardrails-and-verifier"]
notion_sync: "pending"
---

# 01｜從 Agent 到 Harness：為什麼我先從 AGENTS.md 開始？

> Vibe Coding 的重點是「把眼前這一個網頁做出來」；而 Harness Engineering 的重點是「建立一套規則與護欄，讓 AI 之後每次新增內容都能穩定複製同樣的品質」。

## 一、為什麼不直接做單頁網頁？

當專案只有一頁時，怎麼寫 Prompt 都能產出漂亮的 HTML；但只要進入第 3 頁、第 10 頁，沒有規範的 AI 協作很快就會失控：

1. **風格漂移**：今天寫藍白極簡、明天寫暗黑賽博龐克，整個網站像拼裝車。
2. **路徑與結構壞掉**：忘記同步更新首頁目錄、檔名混用中英文、在子目錄寫錯相對路徑。
3. **誤改核心檔案**：AI 好心幫你重寫整份 CSS，結果原本能看的舊頁面一起跑版。

因此，**Louness** 從第一天就選擇先寫一份清晰的 `AGENTS.md`，將它當成專案的憲法與生產線藍圖。關於名詞之間的精確分工，可參考核心概念頁：`concept-agent-vs-skill-vs-harness`。

## 二、Louness 三階段 Harness 演進路線

為了兼顧「先做出可瀏覽的 Wiki 原型」與「一路長成真正的 Agent Harness（包含未來的 LLM Wiki Agent 與 Notion 同步）」，專案規劃為三個階段：

- **Phase 1｜專案憲法與靜態護欄（進行中）**：建立 `AGENTS.md`、權限分區、Markdown 正本結構、`skills/new-wiki-entry/`，以及純 Python 寫成的確定性驗證腳本 `scripts/verify.py`。
- **Phase 2｜技能模組化與 Notion 串接**：將日常工作拆出更多獨立 `skills/`，透過 Notion MCP 把 `entries/*.md` 同步到 Notion 資料庫，讓筆記同時存在於網頁與 Notion。
- **Phase 3｜自製 Agent Loop 與 LLM Wiki Agent**：撰寫輕量級自製執行迴圈，讀同一套規範、掛載受限檔案工具與 `verify.py`，打造能自動整理知識、縫合雙向連結的 **LLM Wiki Agent**。

## 三、目前專案架構圖

```text
entries/<slug>.md (內容正本，對齊 Notion 欄位)
        │
        ▼  [AI 依 AGENTS.md + skills/new-wiki-entry/SKILL.md 執行]
pages/<slug>/index.html + data/wiki-index.js + index.html
        │
        ▼  [確定性護欄]
python scripts/verify.py  ──(Fail)──▶  打回修正直到全數 [PASS]
        │
      (Pass)
        ▼
本機瀏覽 / GitHub Pages 發布 / Notion 同步
```

## 四、下一步實驗紀錄

完成第一版架構設計後，緊接著需要解決的問題是：**只寫在 `AGENTS.md` 裡的文字規則，萬一 AI 忘記怎麼辦？** 這個設計細節整理在下一篇實驗紀錄：`guardrails-and-verifier`。
