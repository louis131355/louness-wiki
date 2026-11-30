---
title: "Guides vs. Sensors：Harness 的前饋引導與回饋檢查機制"
slug: "guides-and-sensors"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-01-building-effective-agents", "src-03-openai-harness-engineering", "src-04-fowler-harness-engineering", "src-08-project-ppt-week02"]
related: ["coding-harness-architecture", "zero-trust-opa-devsecops"]
---

# Guides vs. Sensors：Harness 的前饋引導與回饋檢查機制

> **白話比喻**：在工廠裡，作業員開工前先看的「標準作業圖卡」叫做 **Guides（前饋引導）**；做完之後立刻經過的「雷射尺寸測量儀與品管員」叫做 **Sensors（回饋感測）**。

## 一、控制理論四象限（整合 Martin Fowler 模型）

依據 [[src-04-fowler-harness-engineering]]，一個成熟的 Outer Harness 必須沿著「控制方向」與「執行類型」同時佈局：

| 控制方向 \ 執行類型 | Computational（確定性／程式快速算） | Inferential（推論型／AI 語意判斷） |
| :--- | :--- | :--- |
| **Guides（動手前引導）** | 型別定義、IDE LSP 提示、固定指令與腳本範本 | `AGENTS.md` 憲法、Agent Skills（`SKILL.md`）、架構設計藍圖 |
| **Sensors（動手後感測）** | Linter、單元測試、架構斷言、確定性驗證腳本（如 `verify.py`） | Critic Agent、LLM-as-a-judge（[[src-01-building-effective-agents]] Evaluator 模式）、Doc-gardening Agent（[[src-03-openai-harness-engineering]]） |

## 二、為什麼 Guides 和 Sensors 缺一不可？

1. **只有 Sensors、沒有 Guides**：Agent 會在不清楚規範的狀況下反覆碰壁、不斷觸發錯誤再重試，浪費大量 Token 與執行時間。
2. **只有 Guides、沒有 Sensors**：文字規範只是「君子協定」，一旦對話變長，AI 仍可能忽略或曲解規則。唯有透過確定性 Sensors 驗收，才能把規則真正變成護欄。

## 三、品質左移（Shift Left）與專題閉環對映

- **品質左移**：越早將常見錯誤（例如格式錯誤、引用來源不存在、違反模組依賴）在進入 PR 或人工審核前由計算型 Sensors 攔下，人類的 Code Review 負擔就越輕。
- **銜接專題架構**：在 [[src-08-project-ppt-week02]] 中，Harness 層透過 Guides/Sensors 引導開發與重試；而在提交 PR 之後，再由獨立的 [[zero-trust-opa-devsecops]]（SAST/SCA/Security Gate）執行不可繞過的外部驗收，形成真正的受控修復閉環。
