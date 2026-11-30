# Raw Source 05 — Anthropic Engineering: Making Claude Code safer with sandboxing

- **Title**: Making Claude Code safer with sandboxing
- **Author / Organization**: Anthropic Engineering
- **URL**: https://www.anthropic.com/engineering/making-claude-code-safer-with-sandboxing
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. 審批疲勞（Approval Fatigue）與安全兩難
當 AI Coding Agent 具備執行 Shell 指令、讀寫檔案與修改程式碼的能力時，若每一行指令都要人類按確認，會引發嚴重的「審批疲勞」，逼使開發者乾脆開啟全自動放行（Blanket Permissions），反而帶來極大風險：
- **透過程式碼或文件觸發的 Prompt Injection**：當 Agent 讀取不可信的儲存庫、`README.md` 或外部 Issue 內容時，隱藏的惡意指令可能劫持 Agent 執行破壞性指令。
- **憑證竊取與資料外洩**：若沒有隔離保護，被劫持的 Agent 能輕易讀取本機敏感檔案（如 `~/.ssh/id_rsa`、環境變數中的雲端與 API 金鑰）並傳送至外部伺服器。
- **爆炸半徑過大（Blast Radius）**：誤下 `rm -rf`、修改系統設定或破壞專案外的檔案。

### 2. 雙重隔離支柱（Dual Isolation）缺一不可
Anthropic 強調，有效的執行沙盒必須透過作業系統原語或容器層強制實施，且**必須同時具備「檔案系統隔離」與「網路隔離」**：

1. **檔案系統隔離（Filesystem Isolation）**：
   - 將 Agent 的讀寫權限嚴格限制在指定的工作目錄或短暫生命週期的工作區內。
   - 明確封鎖專案範圍以外的目錄、系統設定檔、SSH 金鑰與憑證存放路徑。
2. **網路隔離（Network Isolation）**：
   - 預設阻斷所有對外網際網路連線，僅允許透過明確白名單連向受核准的伺服器或套件來源。
   - **關鍵理由**：即使 Agent 遭 Prompt Injection 操控而讀到了工作區內的機密，**沒有對外網路通道就無法將資料外洩（Exfiltrate）**，也無法任意下載未經授權的外部惡意載荷。

### 3. 主動邊界取代被動中斷，並走向短生命週期環境
- 在作業系統層先設定好「不能出去的邊界」，比事事跳窗問人類「這個 `bash` 可不可以跑」更能降低人類疲勞（Anthropic 實測可大幅減少八成以上的權限確認打擾），同時安全邊界是**由系統主動強制執行**，而非依賴人類或模型自律。
- 在高自主或企業環境中，建議採用**可拋棄式短生命週期環境（Ephemeral / Disposable）**（例如容器或 MicroVM）與自託管沙盒（Self-hosted Sandboxes），任務結束後即銷毀環境，清除殘留副作用。
