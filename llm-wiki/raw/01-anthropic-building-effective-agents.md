# Raw Source 01 — Anthropic Engineering: Building effective agents

- **Title**: Building effective agents
- **Author / Organization**: Anthropic Engineering
- **URL**: https://www.anthropic.com/engineering/building-effective-agents
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. Simplicity First（從最簡單的架構起步）
Anthropic 強調在建置 LLM 系統時，應優先選擇最簡單、可解決問題的方案，避免過度堆疊複雜的框架。許多任務不需要一開始就打造高度自主的 Agent，而是透過清楚的結構化呼叫就能穩定達成。

### 2. Workflows vs. Agents 的核心差異
- **Workflows（工作流程）**：透過**預先定義且確定性的程式碼路徑**來編排 LLM 與工具的執行順序。因為路由與步驟寫死在程式中，結果具有高度可預測性與一致性。
- **Agents（代理人）**：由 LLM **動態決定自己的執行流程、工具呼叫與完成時機**。Agent 以迴圈方式運作，根據環境與工具回傳的結果決定下一步動作，具備高度彈性，適合開放式問題，但代價是不可預測性較高且 Token 消耗較大。

### 3. 常見 Workflow 設計模式
Anthropic 將結構化 LLM 協作分為基本組塊與進階工作流模式（包含 Prompt Chaining、Routing、Parallelization），並特別解析兩種適合複雜任務的模式：

1. **Orchestrator-Workers（協調者－工作者）**：
   - 由中央 LLM（Orchestrator）動態拆解複雜任務、指派子任務給專門的 Worker LLM，最後再彙整所有結果。
   - 適用場景：無法在執行前就預知需要拆成幾個子步驟的任務（例如多檔案軟體工程修復、多來源深度研究）。
2. **Evaluator-Optimizer（評估者－最佳化器）**：
   - 形成一個回饋迴圈：第一個 LLM 負責產出內容，第二個 LLM（或扮演審查者角色）根據明確標準給予具體評估與修改建議，再由產出者逐輪改進。
   - 成功前提：任務存在清晰的評分或驗收標準，且透過回饋迭代能明確提升品質（例如技術文件潤飾、程式修補與品質驗證閉環）。
