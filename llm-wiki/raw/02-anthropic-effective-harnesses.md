# Raw Source 02 — Anthropic Engineering: Effective harnesses for long-running agents

- **Title**: Effective harnesses for long-running agents
- **Author / Organization**: Anthropic Engineering
- **URL**: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. 長任務 Agent 為何會失敗？
跨越多小時或多天執行的 AI Coding Agent，每次開啟新 Context Window 時都會面臨「失憶」問題。Anthropic 觀察到樸素迴圈常因兩種錯誤模式而失敗：
- **過度野心（Over-ambition）**：試圖在單一輪次內把整個應用程式做完，導致 Context 耗盡、程式碼停在半成品或壞掉的狀態。
- **過早宣告勝利（Premature victory）**：Agent 看到專案裡已經存在部分程式碼或進度，就誤以為全部工作已經結束並提前停機。

### 2. 雙階段 Agent 架構（Two-Agent Architecture）
為了解決長任務的跨會話延續性，Anthropic 設計了由兩種角色組成的 Harness 架構：
- **Initializer Agent（初始化代理人）**：只在第一次啟動時執行，負責把使用者的需求拆解成完整規格、建立基礎開發環境、環境腳本與初始狀態清單。
- **Coding Agent（開發代理人）**：在後續每一輪乾淨的 Context Window 中重複執行，讀取外部留存的記憶檔，一次只挑一個未完成功能實作、驗證並提交後結束，避免 Context 膨脹。

### 3. 核心外部記憶產物（Persistent External Artifacts）
1. **結構化功能清單（`feature_list.json`）**：
   - 與其使用鬆散的 Markdown 勾選清單，Anthropic 實測發現 **結構化 JSON** 更可靠，因為模型較不會在編輯時誤改寫或覆蓋結構化資料。
   - 初始化階段會將需求切分為細粒度、端到端可驗證的功能項目（如 200 多條功能），每一項最初都標記為 `"passes": false`。
   - Coding Agent 每次只專注於一項 `"passes": false` 的功能，實作並通過端到端驗證後才能改為 `true`。
2. **進度紀錄檔（`claude-progress.txt`）**：Append-only 的實驗手札，記錄每一輪做了什麼、遇到什麼阻礙以及下一輪應注意的事項。
3. **環境啟動腳本（`init.sh`）**：標準化啟動開發伺服器與依賴服務的腳本，讓新啟動的 Agent 不必重新猜測執行指令。
4. **初始 Git 歷史紀錄**：每次交付都留下乾淨 commit，讓下一輪 Agent 能用 `git log --oneline` 快速對齊最新變更。

### 4. 每輪啟動協議（Bootstrapping Protocol）
1. 確認工作目錄（`pwd`）、檢視 `git log` 與 `claude-progress.txt`。
2. 讀取 `feature_list.json`，挑選優先順序最高且 `"passes": false` 的單一任務。
3. 執行 `init.sh` 啟動系統並透過瀏覽器或端到端測試確認基礎狀態。
4. 實作單一功能、跑完驗證、更新狀態與進度筆記、建立乾淨 Git Commit 後結束本輪。
