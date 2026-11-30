# Raw Source 04 — Martin Fowler: Harness engineering for coding agent users

- **Title**: Harness engineering for coding agent users
- **Author / Organization**: Birgitta Böckeler（MartinFowler.com，2026-04）
- **URL**: https://martinfowler.com/articles/harness-engineering.html
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. Outer Harness 的控制理論模型
Thoughtworks 傑出工程師 Birgitta Böckeler 提出，開發者在使用商業或開源 Coding Agent（如 Claude Code、Codex CLI）時，必須在專案外圍打造一層 **Outer Harness**，透過控制理論（Cybernetic Governor）的雙向閉環來建立對 AI 產出的信任。

這套心智模型沿着兩個維度拆解 Harness 控制機制：**控制方向（Direction）** 與 **執行類型（Execution Type）**。

### 2. 控制方向：Guides（前饋）vs. Sensors（回饋）
- **Guides（Feedforward Controls／前饋引導）**：在 Agent 動手**之前**預判可能犯的錯並加以引導，目標是提高 AI「第一次就做對」的機率。
  - *範例*：`AGENTS.md` 中的專案規範、特定任務的 Agent Skills、架構藍圖與 IDE 語言伺服器（LSP）提示。
- **Sensors（Feedback Controls／回饋感測）**：在 Agent 動手**之後**觀測結果並發出訊號，讓 Agent 自我修正或提醒人類工程師。
  - *範例*：自動化測試套件、編譯器錯誤、架構相依性檢查與自動審查迴圈。

### 3. 執行類型：Computational（計算型）vs. Inferential（推論型）
- **Computational Controls（確定性／CPU 驅動）**：速度快（毫秒到秒級）、結果確定且一致（二元通過或失敗）。
  - *範例*：Linter、型別檢查器、單元測試、架構規則斷言（如 ArchUnit）與客製化驗證腳本。
- **Inferential Controls（推論性／LLM 驅動）**：由大模型執行語意層級的審查，速度較慢且具非確定性，但能理解語意脈絡與設計意圖。
  - *範例*：AI Code Review、獨立的 Critic / Janitor Agent 與 LLM-as-a-judge 評估。

### 4. 為何兩者缺一不可？與「品質左移（Shift Left）」
- **只有 Feedback 沒有 Guides**：Agent 會在不清楚規則的情況下不斷重蹈覆轍，浪費時間與 Token 在盲目試錯。
- **只有 Guides 沒有 Sensors**：無法驗證 Agent 是否真的遵守規範，文字規則最終形同虛設。
- **Shift Left Quality**：設計良好的 Outer Harness 能將格式、邏輯與架構違規攔截在開發階段，大幅減少 Pull Request 進入人工 Code Review 時的審查疲勞。
