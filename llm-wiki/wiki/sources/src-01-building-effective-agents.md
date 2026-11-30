---
title: "Anthropic：Building effective agents 來源筆記"
slug: "src-01-building-effective-agents"
type: "source"
raw_file: "01-anthropic-building-effective-agents.md"
author_org: "Anthropic Engineering"
url: "https://www.anthropic.com/engineering/building-effective-agents"
ingested_at: "2026-11-23"
concepts: ["workflows-vs-agents", "guides-and-sensors"]
---

# Anthropic：Building effective agents

- **原始資料**：`raw/01-anthropic-building-effective-agents.md`
- **連結**：https://www.anthropic.com/engineering/building-effective-agents

## 核心精要

1. **從最簡單方案出發（Simplicity First）**：能用固定程式編排的就不需要硬上高度自主的 Agent，以降低延遲與不確定性。
2. **區分 Workflow 與 Agent**：Workflow 走確定性程式碼路徑；Agent 則讓模型在迴圈中自主決定工具使用與停止條件，詳見 [[workflows-vs-agents]]。
3. **Evaluator-Optimizer 模式**：一個角色生成輸出、另一個評估者給回饋與修正，這正是後來演進為 [[guides-and-sensors]] 中「回饋感測迴圈」與自動修復閉環的基礎模式。
4. **Orchestrator-Workers 模式**：由中央協調者動態拆解子任務並指派給專責工作者，適合無法事前寫死步驟的跨檔案修改。
