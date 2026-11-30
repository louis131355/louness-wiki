# Raw Source 03 — OpenAI: Harness engineering: leveraging Codex in an agent-first world

- **Title**: Harness engineering: leveraging Codex in an agent-first world
- **Author / Organization**: OpenAI（Ryan Lopopolo 與團隊）
- **URL**: https://openai.com/index/harness-engineering
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. 工程典範轉移：`Agent = Model + Harness`
OpenAI 分享了一個歷時五個月的內部實驗：一個小型工程團隊使用 Codex Agent 打造出包含約一百萬行程式碼、經歷約 1,500 個 Pull Requests 的正式產品，且**過程中人類沒有手寫任何一行應用程式碼**。這項實踐確立了核心公式：模型是推理引擎，而圍繞模型的所有架構與護欄才是決定專案成敗的 **Harness**。

### 2. 人類工程師的新角色：「Humans Steer, Agents Execute」
當程式碼全部交給 Agent 撰寫時，人類工程師的工作重心從「手寫語法」轉移到：
- 設計可重複且隔離的工作環境（如 worktrees、沙盒與自訂 CLI 工具）。
- 建置自動化回饋迴圈（Linters、型別檢查、全流程測試與審查 Agent）。
- **重點洞察**：當 Agent 卡住或不斷犯錯時，單純「把 Prompt 寫得更長」往往沒有效率；工程師應該去**修復 Harness 本身**（補齊工具、明確約束或新增自動檢查），讓 Agent 下一次嘗試自然成功。

### 3. Agent Legibility（Agent 可讀性）作為首要設計指標
在傳統開發中，程式碼主要是寫給人類工程師看；但在 Agent-First 的儲存庫中，系統設計必須優先考慮 **Agent 可讀性**。任何架構規範、依賴邊界或商業規則，如果無法被 Agent 在 Context 中直接查閱與理解，對 Agent 而言就等於不存在。

### 4. 儲存庫內建知識與文件保鮮（In-Repo Knowledge）
- 將儲存庫本身視為給新隊友看的入職手冊：透過根目錄的規範文件（如 `AGENTS.md`）、結構化文件目錄與**漸進式揭露（Progressive Disclosure）**，避免一次把所有資訊灌入 Context Window 造成干擾。
- 部署專責的 **Doc-gardening（文件除草 / Garbage Collection）Agent**，定期掃描儲存庫中過期文件、架構違規或死掉的程式碼並自動送出修復 PR，對抗知識腐化。
