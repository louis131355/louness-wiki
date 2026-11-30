---
title: "Martin Fowler：Harness engineering for coding agent users 來源筆記"
slug: "src-04-fowler-harness-engineering"
type: "source"
raw_file: "04-fowler-harness-engineering.md"
author_org: "Birgitta Böckeler (MartinFowler.com)"
url: "https://martinfowler.com/articles/harness-engineering.html"
ingested_at: "2026-11-23"
concepts: ["coding-harness-architecture", "guides-and-sensors"]
---

# Martin Fowler：Harness engineering for coding agent users

- **原始資料**：`raw/04-fowler-harness-engineering.md`
- **連結**：https://martinfowler.com/articles/harness-engineering.html

## 核心精要

1. **Outer Harness 控制理論心智模型**：開發者可沿著「控制方向」與「執行類型」兩個維度建立對 AI Coding Agent 的系統性信任，詳見 [[guides-and-sensors]]。
2. **Guides（前饋）vs. Sensors（回饋）**：
   - **Guides** 在動手前導正方向（如 `AGENTS.md`、Skills、架構藍圖），避免盲目試錯。
   - **Sensors** 在動手後偵測錯誤（如測試、編譯檢查、AI Review），提供自癒訊號。
3. **Computational（計算型）vs. Inferential（推論型）**：前者快速且確定（Linter、單元測試、架構斷言）；後者彈性高但具機率性（LLM-as-a-judge、Critic Agent）。
4. **品質左移（Shift Left）**：越早把規則與驗證往前放在 [[coding-harness-architecture]] 裡，進入人工 Code Review 的負擔就越低。
