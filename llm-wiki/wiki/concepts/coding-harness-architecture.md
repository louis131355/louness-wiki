---
title: "Coding Harness 架構：Agent = Model + Harness"
slug: "coding-harness-architecture"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-02-effective-harnesses", "src-03-openai-harness-engineering", "src-04-fowler-harness-engineering", "src-08-project-ppt-week02"]
related: ["workflows-vs-agents", "guides-and-sensors", "sandbox-and-isolation"]
---

# Coding Harness 架構：Agent = Model + Harness

> **白話比喻**：再聰明的大腦（`Model`），如果沒有辦公桌、工作手冊、待辦清單和自動驗收儀器，進到陌生工廠一樣會手忙腳亂。圍繞在大腦外面的那整套「工作環境、規則、記憶檔與檢查機制」，就是 **Harness**。

## 一、為什麼 Harness 比一直調 Prompt 更關鍵？

綜合 [[src-03-openai-harness-engineering]] 與 [[src-04-fowler-harness-engineering]] 的一線實踐，AI Coding Agent 的實力可以用一條公式概括：

$$\text{Agent} = \text{Model} + \text{Harness}$$

- **工程師的角色轉變（「Humans Steer, Agents Execute」）**：OpenAI 團隊在五個月內零手寫程式碼完成百萬行級產品的經驗指出，當 Agent 一直卡住或犯錯時，把 Prompt 越寫越長往往無效；真正有效的解法是**升級 Harness**（補齊檔案地圖 `AGENTS.md`、明確模組邊界或補上自動測試）。
- **Agent Legibility（可讀性）**：專案裡的規則與設計若只存在人類腦中，對 Agent 就等於不存在；必須寫成可漸進揭露的 Repo 內建文件。

## 二、解決長任務「失憶症」的雙階段與外部記憶

根據 [[src-02-effective-harnesses]]，Coding Agent 在跨會話長任務中最常因**過度野心（想一次做完卻耗盡 Context）**與**過早宣告勝利**而失敗。解法是透過 Harness 維持外部持久化記憶：

1. **雙角色分工**：先由 **Initializer Agent** 建立基準環境、啟動腳本（`init.sh`）與功能清單；後續每一輪 **Coding Agent** 只領取單一功能，實作並驗證後提交 Git Commit 即退場。
2. **結構化狀態檔（`feature_list.json` + 進度日誌）**：用 JSON 鎖定細粒度驗收狀態（預設 `"passes": false`），搭配只增不減的進度交接檔，防止模型跨輪失憶或誤改目標。

## 三、重要邊界認知：Harness ≠ 安全防線

綜整 [[src-08-project-ppt-week02]] Slide 05 的關鍵選型分析：**Coding Harness 擅長管理任務、Context、工具呼叫與回饋重試，但它「非強制安全邊界」**。若要防止惡意提示詞注入或系統破壞，必須向下銜接 [[sandbox-and-isolation]] 與執行環境隔離。
