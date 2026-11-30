# Louness LLM Wiki 操作與 Ingest 日誌（`wiki/log.md`）

> 採只增不刪原則，記錄每一次 Ingest Loop 迭代、概念縫合異動與 Lint 驗證結果。

---

## 2026-11-23｜Ingest Loop 逐篇執行紀錄（第 1 輪 ～ 第 8 輪）

- **Iter 01｜Ingest [[src-01-building-effective-agents]]**（來源：`raw/01-anthropic-building-effective-agents.md`）
  - 動作：建立來源筆記；建立概念頁 [[workflows-vs-agents]]（Simplicity First、Workflow 與 Agent 分界、Evaluator-Optimizer）。
  - Gate 1 Lint：通過（待後續來源補充跨文獻對照）。
- **Iter 02｜Ingest [[src-02-effective-harnesses]]**（來源：`raw/02-anthropic-effective-harnesses.md`）
  - 動作：建立來源筆記；建立概念頁 [[coding-harness-architecture]]（長任務雙失敗模式、Initializer/Coding Agent、`feature_list.json` 與 `claude-progress.txt`）。
  - Gate 1 Lint：通過。
- **Iter 03｜Ingest [[src-03-openai-harness-engineering]]**（來源：`raw/03-openai-harness-engineering.md`）
  - 動作：建立來源筆記；**更新** [[coding-harness-architecture]]（補充 `Agent = Model + Harness` 公式與工程師修復 Harness 心法），並建立概念頁 [[guides-and-sensors]]（`AGENTS.md`、漸進式揭露與 Doc-gardening）。
  - Gate 1 Lint：通過，未產生重複概念頁。
- **Iter 04｜Ingest [[src-04-fowler-harness-engineering]]**（來源：`raw/04-fowler-harness-engineering.md`）
  - 動作：建立來源筆記；**更新** [[guides-and-sensors]]（引入方向 Guides/Sensors × 執行型別 Computational/Inferential 四象限與品質左移），並於 [[coding-harness-architecture]] 補強 Outer Harness 定義。
  - Gate 1 Lint：通過。
- **Iter 05｜Ingest [[src-05-claude-code-sandboxing]]**（來源：`raw/05-anthropic-claude-code-sandboxing.md`）
  - 動作：建立來源筆記；建立概念頁 [[sandbox-and-isolation]]（審批疲勞兩難、Prompt Injection 與檔案＋網路雙重隔離）。
  - Gate 1 Lint：通過。
- **Iter 06｜Ingest [[src-06-k8s-agent-sandbox]]**（來源：`raw/06-k8s-agent-sandbox.md`）
  - 動作：建立來源筆記；建立概念頁 [[kubernetes-agent-execution]]（`agent-sandbox` CRDs、Pod Security、RBAC、NetworkPolicy 與 gVisor/Kata `RuntimeClass`），並**回頭更新** [[sandbox-and-isolation]] 說明容器共核限制。
  - Gate 1 Lint：通過。
- **Iter 07｜Ingest [[src-07-owasp-agent-security]]**（來源：`raw/07-owasp-ai-agent-security.md`）
  - 動作：建立來源筆記；建立概念頁 [[zero-trust-opa-devsecops]]（Zero Trust、NHI 短效憑證、OPA/Rego 策略攔截與強制 HITL/CI 閘門），並於 [[sandbox-and-isolation]] 補強間接提示詞注入威脅。
  - Gate 1 Lint：通過。
- **Iter 08｜Ingest [[src-08-project-ppt-week02]]**（來源：`raw/08-project-ppt-week02.md`）
  - 動作：建立來源筆記；**全面縫合更新既有全部 6 篇概念頁**：將使用者 Week 02 專題簡報的三層架構、M1–M6 路線圖、Week 03 `kind` 驗收目標，以及關鍵技術洞察（「Coding Harness 非強制安全邊界」、「容器隔離有邊界」）併入對應概念頁並同步更新 `wiki/index.md`。
  - Gate 1 Lint：通過，6 篇概念頁皆具備 2～4 篇獨立來源支撐。
