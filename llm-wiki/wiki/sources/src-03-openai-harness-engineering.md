---
title: "OpenAI：Harness engineering (Codex) 來源筆記"
slug: "src-03-openai-harness-engineering"
type: "source"
raw_file: "03-openai-harness-engineering.md"
author_org: "OpenAI (Ryan Lopopolo & Team)"
url: "https://openai.com/index/harness-engineering"
ingested_at: "2026-11-23"
concepts: ["coding-harness-architecture", "guides-and-sensors"]
---

# OpenAI：Harness engineering: leveraging Codex in an agent-first world

- **原始資料**：`raw/03-openai-harness-engineering.md`
- **連結**：https://openai.com/index/harness-engineering

## 核心精要

1. **核心公式 `Agent = Model + Harness`**：OpenAI 團隊在五個月內透過 Codex 生成約百萬行程式與 1,500 個 PR，證明瓶頸已從模型智商轉移到外圍的 Harness 基礎設施，詳見 [[coding-harness-architecture]]。
2. **工程師的新定位「Humans Steer, Agents Execute」**：當 Agent 犯錯時，不要只把 Prompt 寫更長，而應該去修復 Harness（補齊約束、工具或自動化驗證）。
3. **Agent Legibility（可讀性）與內建知識**：把 Repo 當成新進隊友的入職手冊，用 `AGENTS.md` 與漸進式揭露傳達規則，屬於典型的 [[guides-and-sensors]] 前饋控制。
4. **Doc-gardening（文件除草）**：透過背景 Agent 自動修復過期文件與架構漂移，防止知識腐化。
