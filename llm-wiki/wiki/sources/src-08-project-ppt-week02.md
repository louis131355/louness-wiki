---
title: "專題實作簡報：Secure Agentic Development Platform（Week 02）來源筆記"
slug: "src-08-project-ppt-week02"
type: "source"
raw_file: "08-project-ppt-week02.md"
author_org: "使用者專題規劃（Week 02）"
url: "local://user-uploaded-ppt-week02"
ingested_at: "2026-11-23"
concepts: ["workflows-vs-agents", "coding-harness-architecture", "guides-and-sensors", "sandbox-and-isolation", "kubernetes-agent-execution", "zero-trust-opa-devsecops"]
---

# 專題實作簡報：Secure Agentic Development Platform（Week 02）

- **原始資料**：`raw/08-project-ppt-week02.md`
- **來源類型**：使用者上傳之 6 頁專題進度簡報

## 核心精要與架構對映

1. **專案總目標**：打造「可控、可驗證、可追溯」的 AI 自主開發流程，將安全控制導入開發環境與交付流程本身，而不只在成品補破網。
2. **三層分工與跨層治理**：
   - **Harness 控制層**：管理任務規劃、Context、工具呼叫與回饋重試（見 [[coding-harness-architecture]] 與 [[guides-and-sensors]]）。
   - **Kubernetes 執行層**：透過 Pod Security、RBAC 與 NetworkPolicy 提供隔離工作區（見 [[kubernetes-agent-execution]] 與 [[sandbox-and-isolation]]）。
   - **DevSecOps 交付驗證層 + 跨層治理（Zero Trust / OPA）**：PR 進入 SAST / SCA / Secrets / SBOM 與 Security Gate，失敗就進入受控修復閉環（見 [[zero-trust-opa-devsecops]] 與 [[workflows-vs-agents]]）。
3. **重要實務洞察（Slide 05）**：明確指出 **Coding Harness 本身「非強制安全邊界」**，且**標準容器隔離亦有邊界限制**，因此必須從單一 Agent 搭配 `kind` 最小 K8s 測試叢集（Week 03）起步，逐步疊加政策與 CI/CD 驗證。
