# Raw Source 07 — OWASP: AI Agent Security Cheat Sheet

- **Title**: AI Agent Security Cheat Sheet（搭配 Secure Coding with AI Cheat Sheet & OWASP GenAI Security）
- **Author / Organization**: OWASP Foundation
- **URL**: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. 為何 AI Coding Agent 會打破傳統資安假設？
當 LLM 從單純產出文字轉變為能「讀取不可信儲存庫、執行 Shell 指令、安裝套件與推送分支」的自主代理人時，開發者與審查者的傳統邊界被壓縮，衍生三大核心風險（對應 OWASP Top 10 for Agentic Applications 如 `ASI01`、`ASI02`、`ASI04`）：
- **間接提示詞注入（Indirect Prompt Injection）**：攻擊者透過 Issue、PR 敘述、`README.md` 或套件相依說明夾帶隱藏指令，劫持 Agent 的執行目標。
- **過度授權與權限濫用（Excessive Agency）**：Agent 往往繼承了本機開發者權限或過寬的 CI Token，一旦遭誘導便可能執行破壞性指令或外洩機密。
- **自主供應鏈投毒**：若開啟自動接受模式，Agent 可能自行引入具漏洞的套件或竄改建置腳本。

### 2. Zero Trust 與四大核心防護支柱
OWASP 建議對代理系統採取 **Zero Trust（零信任）** 原則——預設不信任任何 Agent 行為、外部文件或工具回傳值：

1. **提示詞注入與邊界隔離**：將所有外部文字（網頁、文件、Repo 內容、API 回傳）視為**不可信資料（Untrusted Data）**，利用結構化輸出（JSON Schema）與明確指令層級，禁止模型直接把未經驗證的輸出送進原生執行指令。
2. **工具最小權限（Least Privilege Tool Access）**：
   - 嚴格縮減可用工具面，避免提供無限制的原生 Shell 或任意 SQL 工具。
   - 採用短生命週期（Short-lived TTL）、僅針對單次任務授權的 **非人身分憑證（NHI）**（如在 CI/CD 中預設唯讀，僅對特定動作短暫提升權限並隨即撤銷）。
3. **Policy-as-Code（OPA / Rego）策略攔截**：
   - 在 Agent 呼叫工具（如 Bash 或 MCP Server）前設置獨立的策略決策點（PDP），透過 **Open Policy Agent（OPA）** 以機器可讀的 Rego 規則即時攔截危險指令（例如 `rm -rf`、`DROP DATABASE`、非允許的套件來源或疑似含機密的外傳封包）。
4. **沙盒隔離與強制人工審查門檻（HITL + CI/CD Verification）**：
   - 所有程式執行皆須放在具檔案與網路出口限制的沙盒內。
   - **CI/CD 安全驗收與人工閘門（HITL）**：嚴格控制 Fork PR 觸發權限避免存取機密，結合 SAST、SCA、Secrets 掃描與行為稽核日誌；凡涉及權限設定、資安模組或不可逆高風險動作，強制要求人類工程師介入審批合併（Merge Gate）。
