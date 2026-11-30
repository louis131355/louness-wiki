---
title: "OWASP：AI Agent Security Cheat Sheet 來源筆記"
slug: "src-07-owasp-agent-security"
type: "source"
raw_file: "07-owasp-ai-agent-security.md"
author_org: "OWASP Foundation"
url: "https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html"
ingested_at: "2026-11-23"
concepts: ["zero-trust-opa-devsecops", "sandbox-and-isolation"]
---

# OWASP：AI Agent Security Cheat Sheet

- **原始資料**：`raw/07-owasp-ai-agent-security.md`
- **連結**：https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

## 核心精要

1. **代理系統核心威脅**：間接提示詞注入（藏在 Issue / README / PR）、過度授權（Excessive Agency）與自主供應鏈投毒。
2. **Zero Trust 與最小權限憑證（NHI）**：所有外部文字視為不可信資料；工具預設最小能力並配置短時效（Short-lived TTL）專用憑證，詳見 [[zero-trust-opa-devsecops]]。
3. **Policy-as-Code（OPA / Rego）**：在 Agent 呼叫 Bash 或 MCP 工具前加上策略決策點，以程式規則攔截 `rm -rf`、危險資料庫動作與外洩路徑。
4. **執行隔離與強制 HITL / CI 閘門**：結合 [[sandbox-and-isolation]] 與 CI/CD 強制驗證（SAST / SCA / Secrets 掃描、Fork PR 隔離與高風險人工合併審批）。
