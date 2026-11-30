---
title: "Zero Trust、OPA 與 DevSecOps：不可繞過的交付驗收閉環"
slug: "zero-trust-opa-devsecops"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-05-claude-code-sandboxing", "src-07-owasp-agent-security", "src-08-project-ppt-week02"]
related: ["guides-and-sensors", "sandbox-and-isolation", "kubernetes-agent-execution"]
---

# Zero Trust、OPA 與 DevSecOps：不可繞過的交付驗收閉環

> **白話比喻**：就算廚師（Agent）在防爆廚房（K8s 沙盒）裡做完菜，端給客人之前仍然必須經過「獨立檢驗站（DevSecOps CI/CD）」與「食安法規守門員（OPA）」——而且廚師本人**絕對沒有權限去改檢驗站的報告**。

## 一、Zero Trust：預設不信任任何 Agent 或外部資料

依據 [[src-07-owasp-agent-security]] 與 [[src-08-project-ppt-week02]] Slide 04，Zero Trust（零信任）在 Agentic 開發平台包含三個要求：
1. **明確授權與最小權限（NHI）**：給 Agent 的 Token 與工具預設只讀（Read-only），僅對當前任務發放短生命週期（Short-lived TTL）憑證；這也配合 [[src-05-claude-code-sandboxing]] 降低誤操作衝擊。
2. **外部輸入皆視為不可信**：Issue 內容、`README.md` 與工具回傳都可能夾帶間接提示詞注入。
3. **持續驗證（Continuous Verification）**：每一次產出都要重新驗證，不因前一次通過就永遠放行。

## 二、跨層政策決策：Policy-as-Code（OPA）

在 Agent 呼叫 Bash、寫檔或操作 MCP 工具前，可透過 **Open Policy Agent（OPA）** 將安全規則寫成機器可執行的 Rego 政策，由外部策略決策點即時回傳「允許（Allow）」或「拒絕（Deny）」——例如封鎖 `rm -rf`、禁止刪除資料庫或阻擋未授權外傳。

## 三、獨立安全交付與受控修復閉環（DevSecOps Security Gate）

對應 [[src-08-project-ppt-week02]] Slide 02 與 [[src-07-owasp-agent-security]] 的交付閘門流程：
1. Agent 在 [[kubernetes-agent-execution]] 完成修改後只能**提交 Pull Request（PR）**，無權自行合併。
2. 獨立的 CI/CD Pipeline 自動執行：**SAST（靜態程式掃描）**、**SCA（相依套件漏洞）**、**Secrets 掃描**與 **SBOM 組成清單**。
3. **驗證失敗 → 受控修復閉環**：將掃描錯誤回饋給 Agent 修正後重送 PR（即 [[guides-and-sensors]] 中的獨立 Sensor 閉環）。
4. **驗證通過 → 人工審查（HITL Security Gate）**：涉及資安模組或高風險設定時，必須由人類核准才能合併交付，同時完整保存可追溯的操作稽核證據。
