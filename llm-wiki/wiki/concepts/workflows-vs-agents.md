---
title: "Workflow vs. Agent：從固定腳本到自主回饋迴圈"
slug: "workflows-vs-agents"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-01-building-effective-agents", "src-08-project-ppt-week02"]
related: ["coding-harness-architecture", "guides-and-sensors"]
---

# Workflow vs. Agent：從固定腳本到自主回饋迴圈

> **白話比喻**：`Workflow` 就像照著食譜按表操課的微波餐點，步驟 1→2→3 事先寫死；`Agent` 則像一位自己進廚房的廚師——先試吃、發現太淡就補鹽、火太旺就轉小火，直到菜色達到標準才端上桌。

## 一、核心定義與差異對照

根據 [[src-01-building-effective-agents]] 的定義，區分 LLM 應用是否需要升級為「Agent」，關鍵在於**控制權在誰手上**：

| 比較維度 | Workflow（工作流程） | Agent（自主代理人） |
| :--- | :--- | :--- |
| **流程控制權** | 由開發者事前寫死的確定性程式碼路徑決定 | 由 LLM 根據環境回饋動態決定下一步 |
| **典型運作方式** | 固定串接（Prompt Chaining、Routing、Parallelization） | 「理解 → 呼叫工具 → 觀察結果 → 修正」迴圈 |
| **優點** | 結果高度可預測、成本低、易於除錯 | 能處理步驟無法預知的高自由度任務（如跨檔案改 Bug） |
| **風險與成本** | 缺乏彈性，遇到未預料分支會直接失敗 | 結果不穩定、Token 消耗較高，且可能執行錯誤操作 |

## 二、兩者並非二選一：常見混搭模式

在實際開發平台中，往往會把兩者結合使用：
- **Evaluator-Optimizer 迴圈**（來自 [[src-01-building-effective-agents]]）：用一個生成的步驟產出結果，再由評估步驟給出具體批改建議並進入下一輪修正。
- **在專題架構中的位置**（來自 [[src-08-project-ppt-week02]]）：專題裡讓 **AI Agent** 負責理解需求、改程式與跑測試（享受自主修正能力），但外圍必須套上 [[coding-harness-architecture]] 與 [[guides-and-sensors]] 來約束它的行為，避免「結果不穩定與錯誤操作」失控。

## 三、初學者判斷口訣

1. 步驟固定、輸入輸出明確 → 用 **Workflow**（Simplicity First）。
2. 步驟動態、需要邊做邊改邊查錯 → 用 **Agent**，而且必須同步設計外圍護欄。
