---
title: "Kubernetes Blog：Running Agents on Kubernetes with Agent Sandbox 來源筆記"
slug: "src-06-k8s-agent-sandbox"
type: "source"
raw_file: "06-k8s-agent-sandbox.md"
author_org: "Kubernetes Official Blog"
url: "https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/"
ingested_at: "2026-11-23"
concepts: ["kubernetes-agent-execution", "sandbox-and-isolation"]
---

# Kubernetes Blog：Running Agents on Kubernetes with Agent Sandbox

- **原始資料**：`raw/06-k8s-agent-sandbox.md`
- **連結**：https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/

## 核心精要

1. **為何 Deployment 不適合跑 Coding Agent**：Coding Agent 是有狀態、長時運行且須持久化工作區的單例負載，`kubernetes-sigs/agent-sandbox` 透過 `Sandbox`、`SandboxWarmPool` 與 `SandboxClaim` 等 CRD 解決編排與冷啟動問題，詳見 [[kubernetes-agent-execution]]。
2. **彌補標準容器共核風險**：傳統 `runc` 容器共用宿主機 Kernel，可透過 `RuntimeClass` 改用 **gVisor** 或 **Kata Containers**（MicroVM）強化核心層隔離，呼應 [[sandbox-and-isolation]]。
3. **K8s 原生執行防護組合**：搭配 **Pod Security Standards（Restricted / 非 Root）**、**RBAC（Namespace 級最小權限）** 與 **NetworkPolicy（Egress 白名單 + 封鎖 `169.254.169.254` Metadata）**，構成完整執行層防線。
