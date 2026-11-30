---
title: "Anthropic：Making Claude Code safer with sandboxing 來源筆記"
slug: "src-05-claude-code-sandboxing"
type: "source"
raw_file: "05-anthropic-claude-code-sandboxing.md"
author_org: "Anthropic Engineering"
url: "https://www.anthropic.com/engineering/making-claude-code-safer-with-sandboxing"
ingested_at: "2026-11-23"
concepts: ["sandbox-and-isolation", "zero-trust-opa-devsecops"]
---

# Anthropic：Making Claude Code safer with sandboxing

- **原始資料**：`raw/05-anthropic-claude-code-sandboxing.md`
- **連結**：https://www.anthropic.com/engineering/making-claude-code-safer-with-sandboxing

## 核心精要

1. **打破「審批疲勞 vs 放任授權」兩難**：頻繁跳窗確認指令會讓開發者直接全盤放行，導致 Prompt Injection、憑證外洩與大範圍破壞風險，詳見 [[sandbox-and-isolation]]。
2. **雙重隔離缺一不可（Dual Isolation）**：
   - **檔案系統隔離**：限制讀寫只落在專案工作區，封鎖 `~/.ssh` 與本機機密。
   - **網路隔離**：預設阻斷所有未核准外連，讓就算被注入的 Agent 也無法把機密外傳（Data Exfiltration）。
3. **系統強制邊界勝過人工被動確認**：把邊界交由作業系統與短生命週期沙盒強制執行，實測可大幅減少超過八成的確認中斷，且落實 [[zero-trust-opa-devsecops]] 的最小權限精神。
