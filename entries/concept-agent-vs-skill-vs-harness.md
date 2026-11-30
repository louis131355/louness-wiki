---
title: "核心概念：Agent、AGENTS.md、Agent Skill 與 Harness"
slug: "concept-agent-vs-skill-vs-harness"
category: "Concept"
phase: "Phase 1"
date: "2026-11-23"
status: "Evergreen"
tags: ["agent", "skill", "harness", "permissions", "tools"]
summary: "釐清 Agent、AGENTS.md、Agent Skill 與 Harness 四個層級的分工，以及軟限制、硬限制與工具來源的設計原則。"
links: ["harness-blueprint", "guardrails-and-verifier"]
notion_sync: "pending"
---

# 核心概念：Agent、AGENTS.md、Agent Skill 與 Harness

> 把 AI 開發想像成一間實驗室：`Agent` 是動手做事的工程師，`AGENTS.md` 是實驗室憲法，`Agent Skill` 是特定任務的標準作業手冊，而 `Harness` 則是包含權限門禁與自動品管儀器的整座工廠。

## 一、四個核心層級的比較

剛開始接觸 AI 工程化時，很容易把「提示詞檔案」和「Agent 本體」混為一談。這四者的責任邊界如下：

| 層級 | 載入與運作方式 | 主要目的 | 在 Louness 中的對應 |
| :--- | :--- | :--- | :--- |
| **Agent** | 執行「思考 → 呼叫工具 → 觀察結果」迴圈的模型實體 | 負責理解目標並執行具體讀寫與檢查動作 | Antigravity / Claude Code，或未來的自寫 Python Agent |
| **`AGENTS.md`** | 每次進入專案**必定載入**的全域規範 | 定義專案定位、目錄結構、色票規範與行為紅線 | 根目錄 `AGENTS.md`（參考 `harness-blueprint`） |
| **Agent Skill** | **按需載入**的任務技能包（`SKILL.md`） | 封裝某項重複工作的完整步驟與貼上即用範本 | `skills/new-wiki-entry/SKILL.md` |
| **Harness** | 包住 Agent 的完整執行框架 | 結合規則、受限工具、狀態記憶與自動驗證迴圈 | `AGENTS.md` + 權限分區 + `scripts/verify.py` |

## 二、如何限制 Agent 的權限？軟限制 vs 硬限制

想讓 Agent 長期穩定維護一個 Wiki（尤其是未來要做自動編寫知識庫的 **LLM Wiki Agent**），權限設計必須分成兩道防線：

1. **軟限制（規則層）**：寫在 `AGENTS.md` 的權限分區與紅線，告訴 AI「`core/` 與 `scripts/` 是唯讀區，禁止修改」。軟限制讀起來清楚，但模型在長對話後仍可能「好心重構」而越線。
2. **硬限制（系統層）**：由外層程式或驗證腳本強制把關。例如：
   - **宿主工具白名單／沙盒**：限制模型只能存取指定目錄，或禁用危險終端指令。
   - **自寫工具最小權限**：進入 Phase 3 自製 Agent 時，只提供 `write_entry()` 與 `run_verify()` 函式，根本不暴露 `delete_file()`。
   - **確定性檢查門檻**：無論 AI 說了什麼，只要 `scripts/verify.py` 回傳失敗就不算完成（詳見 `guardrails-and-verifier`）。

## 三、Agent 能用的工具（Tools）從哪裡來？

建構 Harness 時，工具來源通常分為三個層次，實務上並不需要一開始就寫複雜架構：

1. **宿主內建工具（Built-in Tools）**：讀檔、寫檔、目錄搜尋、終端機執行。
2. **本地確定性腳本（Scripts as Tools）**：用 Python 撰寫的小型驗證器、索引產生器或連結檢查器，把容易出錯的檢查從「靠 AI 肉眼看」變成「靠程式算出來」。
3. **MCP Servers（Model Context Protocol）**：用來安全對接外部服務（例如透過 Notion MCP 將 `entries/*.md` 同步至 Notion 資料庫）。

## 四、對未來 LLM Wiki Agent 的意義

當這四層分工確立後，未來我們要開發「專門整理資料並寫成 Wiki 的 LLM Wiki Agent」時，就不必重新發明版面與儲存格式：Agent 只需要專心研究筆記、建立雙向關聯，其餘排版、索引與品管都交給這套現成的 Harness 承接。
