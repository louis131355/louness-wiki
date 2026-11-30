---
title: "Louness LLM Wiki 總目錄"
slug: "wiki-index"
type: "index"
updated: "2026-11-23"
---

# Louness LLM Wiki 總目錄（Knowledge Index）

> 主題：**AI Coding Agent、Harness Engineering 與安全執行隔離架構**  
> 本知識庫由 8 份原始資料（7 篇產業權威工程文獻 + 1 份 Week 02 專題簡報）經逐篇 Ingest 迴圈編譯而成，並作為教學 HTML 簡報的唯一知識來源。

---

## 一、核心概念知識地圖（Concept Map）

```text
  [src-01 ~ src-08 原始資料]
             │
             ▼  (Ingest Loop 逐篇縫合)
  [[workflows-vs-agents]] ──▶ [[coding-harness-architecture]] ──▶ [[guides-and-sensors]]
                                          │                                │
                                          ▼ (Harness 非強制邊界)             ▼ (獨立驗證閉環)
                            [[sandbox-and-isolation]] ──▶ [[kubernetes-agent-execution]] ──▶ [[zero-trust-opa-devsecops]]
```

---

## 二、綜合概念條目（`wiki/concepts/` — 6 篇）

| Slug | 條目標題 | 綜合來源數 | 核心定位 |
| :--- | :--- | :--- | :--- |
| [[workflows-vs-agents]] | Workflow vs. Agent：從固定腳本到自主回饋迴圈 | 2 篇 | 釐清固定流程與自主代理人的界線與取捨原則 |
| [[coding-harness-architecture]] | Coding Harness 架構：Agent = Model + Harness | 4 篇 | 解釋長任務失憶解法、外部記憶與工程師角色轉移 |
| [[guides-and-sensors]] | Guides vs. Sensors：Harness 的前饋引導與回饋檢查機制 | 4 篇 | 建構確定性／推論型雙向控制迴圈與品質左移 |
| [[sandbox-and-isolation]] | 沙盒與雙重隔離：為什麼 Harness 不能取代系統安全邊界 | 4 篇 | 說明審批疲勞、Prompt Injection 與檔案＋網路雙重隔離 |
| [[kubernetes-agent-execution]] | Kubernetes Agent 執行層：Pod Security、RBAC 與 NetworkPolicy | 2 篇 | 建立有狀態 Agent 沙盒與 K8s 四道原生限制 |
| [[zero-trust-opa-devsecops]] | Zero Trust、OPA 與 DevSecOps：不可繞過的交付驗收閉環 | 3 篇 | 統整最小權限、Policy-as-Code 與獨立 CI/CD 修復閉環 |

---

## 三、原始文獻精煉頁（`wiki/sources/` — 8 篇）

| Slug | 文獻 / 來源名稱 | 發布機構／出處 | 連結概念頁 |
| :--- | :--- | :--- | :--- |
| [[src-01-building-effective-agents]] | Building effective agents | Anthropic Engineering | [[workflows-vs-agents]], [[guides-and-sensors]] |
| [[src-02-effective-harnesses]] | Effective harnesses for long-running agents | Anthropic Engineering | [[coding-harness-architecture]] |
| [[src-03-openai-harness-engineering]] | Harness engineering: leveraging Codex in an agent-first world | OpenAI | [[coding-harness-architecture]], [[guides-and-sensors]] |
| [[src-04-fowler-harness-engineering]] | Harness engineering for coding agent users | MartinFowler.com | [[coding-harness-architecture]], [[guides-and-sensors]] |
| [[src-05-claude-code-sandboxing]] | Making Claude Code safer with sandboxing | Anthropic Engineering | [[sandbox-and-isolation]], [[zero-trust-opa-devsecops]] |
| [[src-06-k8s-agent-sandbox]] | Running Agents on Kubernetes with Agent Sandbox | Kubernetes Blog | [[kubernetes-agent-execution]], [[sandbox-and-isolation]] |
| [[src-07-owasp-agent-security]] | AI Agent Security Cheat Sheet | OWASP Foundation | [[zero-trust-opa-devsecops]], [[sandbox-and-isolation]] |
| [[src-08-project-ppt-week02]] | Secure Agentic Development Platform（Week 02 PPT） | 使用者專題簡報 | 貫穿全部 6 篇概念頁 |
