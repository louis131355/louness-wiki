# Raw Source 08 — 專題實作簡報：Secure Agentic Development Platform（Week 02）

- **Title**: Secure Agentic Development Platform — Project Update（Week 02, 06 Slides）
- **Author / Organization**: 使用者專題規劃簡報（Week 02）
- **URL**: local://user-uploaded-ppt-week02
- **Captured Date**: 2026-11-23

---

## 逐頁內容忠實記錄

### Slide 01｜專案概述與研究目標
- **定位**：以「安全 AI 開發平台」為主，範例程式作為驗證載體，建立「**可控、可驗證、可追溯**」的 AI 自主開發流程（將安全控制導入開發環境與交付流程，而不只是在成品網站上增加防護）。
- **四大核心組件**：
  1. **AI Agent**：執行需求理解、程式修改、測試與修正。
  2. **Coding Harness**：管理任務、上下文（Context）、工具呼叫及回饋流程。
  3. **Kubernetes**：提供工作負載管理、隔離及權限控制。
  4. **DevSecOps**：建立獨立掃描、驗證、審查與交付機制。
- **預期成果**：受控執行環境、安全交付流程、自動修復閉環、可稽核實驗證據。

### Slide 02｜系統架構與安全開發流程
- **核心原則**：Harness 管理工作流程；Kubernetes 強制環境限制；CI/CD 獨立驗證。
- **執行流向**：`開發需求 / 任務` → **Harness 控制層**（任務規劃、Context、工具管制）→ **Kubernetes 執行層**（Agent Job、隔離工作區）→ `提交 PR` → **獨立安全交付驗證**。
- **開發執行保護（Kubernetes）**：Pod Security（限制高風險容器設定）、RBAC / 身分（限制 K8s API 存取）、NetworkPolicy（限制工作負載連線）。
- **獨立安全交付驗證（DevSecOps）**：SAST / SCA（程式與依賴套件掃描）、Secrets / SBOM（機密掃描與組成清單）、Security Gate（必要檢查與人工審核）。
  - 驗證失敗 → 受控修復、重新驗證。
  - 驗證通過 → PR 審查、核准交付。
- **跨層治理**：Policy-as-Code（OPA）、最小權限、操作稽核、可追溯證據。

### Slide 03｜六個月學習與實作規劃（M1–M6）
- 先完成可運作的最小平台，再增加治理與自動化能力：
  - M1：需求分析與架構設計（Agent / Harness 基礎）
  - M2：Agent 在 K8s 中受控執行（K8s 與受控工作區）
  - M3–M4：政策治理與安全交付流程（身分、政策與操作限制 + DevSecOps / CI/CD）
  - M5：供應鏈與稽核機制 + 受控修復與回饋
  - M6：整合 PoC 與測試報告（整合實驗及成效評估）

### Slide 04｜第二週進度｜技術概念與架構理解
- **AI Agent**：自主使用工具、編寫與修改程式（開發任務執行者）。
- **Coding Harness**：Context、工具操作、任務管理與回饋（控制 Agent 開發行為）。
- **Kubernetes**：Pod、Job、Namespace、工作負載管理（提供受控開發環境）。
- **Zero Trust**：明確授權、最小權限、持續驗證（設計安全控制原則）。
- **OPA**：依照政策進行允許或拒絕判斷（支援操作政策決策）。
- **DevSecOps**：將測試與安全驗證整合到交付流程（建立獨立安全檢查）。
- **主要收斂結果**：以 Harness 管理任務、K8s 控制執行環境、DevSecOps 驗證交付，形成三層分工。

### Slide 05｜第二週成果｜技術選型與優缺點
- **AI Coding Agent**：優點是可操作程式、測試與工具；限制是**結果不穩定、可能錯誤操作**。
- **Coding Harness**：優點是流程可控、支援回饋重試；限制是**需額外設計、非強制安全邊界**。
- **Kubernetes**：優點是工作負載、權限與資源管理；限制是**維運複雜、容器隔離有邊界**。
- **DevSecOps**：優點是自動掃描、驗證結果可追溯；限制是**誤報、維護成本與執行時間**。
- **初步決策**：以單一 Agent 與受控 K8s 工作區起步，先驗證基本安全邊界，再逐步加入政策與 CI/CD。

### Slide 06｜第三週預期工作與驗收目標
- 主軸：以建立 Kubernetes 最小安全實驗環境為主，暫不擴張至多 Agent 或完整平台。
  1. **建立 K8s 測試環境**：使用 `kind` 建立 Cluster、Namespace（驗收：`kubectl` 可查看節點與工作負載）。
  2. **熟悉 Pod / Job 運作**：部署測試 Job、查看執行狀態與 Logs（驗收：能重複執行並取得操作紀錄）。
  3. **導入基本安全限制**：設定非 Root、Pod Security、資源限制（驗收：不合規工作負載遭拒，限制有效）。
  4. **整理 Agent 整合需求**：確認工作區、模型連線與必要權限（驗收：完成開發容器需求與限制清單）。
- **預期交付**：可運作的 K8s 測試叢集 + 具安全限制的 Job 範例 + Agent 執行需求清單。
