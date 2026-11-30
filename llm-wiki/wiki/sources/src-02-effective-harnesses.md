---
title: "Anthropic：Effective harnesses for long-running agents 來源筆記"
slug: "src-02-effective-harnesses"
type: "source"
raw_file: "02-anthropic-effective-harnesses.md"
author_org: "Anthropic Engineering"
url: "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"
ingested_at: "2026-11-23"
concepts: ["coding-harness-architecture"]
---

# Anthropic：Effective harnesses for long-running agents

- **原始資料**：`raw/02-anthropic-effective-harnesses.md`
- **連結**：https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents

## 核心精要

1. **長任務的兩大失敗模式**：Agent 常因為想一次做完整個專案而耗盡 Context（Over-ambition），或看到部分程式碼就誤以為完工而提前停機（Premature victory）。
2. **雙階段分工架構**：以 **Initializer Agent** 負責初始建置規格與環境，再交給重複執行的 **Coding Agent** 逐輪只做一個任務並留下乾淨 Git Commit，詳見 [[coding-harness-architecture]]。
3. **外部持久化記憶產物**：
   - `feature_list.json`：用 JSON 而非散文 Checklist，所有細粒度功能預設 `"passes": false`，防止模型誤改格式或跳過未測項目。
   - `claude-progress.txt`：只增不減的進度交接檔。
   - `init.sh`：讓每個新會話都能一鍵重現可執行環境。
