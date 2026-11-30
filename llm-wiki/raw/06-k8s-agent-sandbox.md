# Raw Source 06 — Kubernetes Blog: Running Agents on Kubernetes with Agent Sandbox

- **Title**: Running Agents on Kubernetes with Agent Sandbox
- **Author / Organization**: Kubernetes Official Blog（2026-03-20）
- **URL**: https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/
- **Captured Date**: 2026-11-23

---

## 核心摘要與重點整理

### 1. 為何傳統 Kubernetes Deployment 不適合跑 Coding Agent？
AI Coding Agent 會自主撰寫、下載並執行不可信的程式碼，與傳統無狀態 Web 服務完全不同：Agent 工作區往往是**有狀態（Stateful）、長時執行（Long-running）、單一實例（Singleton）**，需要持久儲存空間、穩定網路身分與嚴格的執行隔離邊界。若為每個任務手動拼裝大小為 1 的 StatefulSet、PVC 與 Headless Service，維運成本會急遽攀升。

### 2. Kubernetes `agent-sandbox`（SIG Apps）原生編排
`kubernetes-sigs/agent-sandbox` 提供專為 Agent 工作區設計的 CRD（自訂資源定義）與控制器：
- **`Sandbox`**：宣告式管理單一隔離 Pod，附帶持久儲存與穩定主機名稱／身分。
- **`SandboxTemplate` / `SandboxWarmPool` / `SandboxClaim`**：透過預熱池降低新工作區的冷啟動延遲。
- **生命週期休眠與喚醒**：閒置時可銷毀計算 Pod 但保留 PVC 儲存磁碟區，需要時再恢復執行。

### 3. 五層縱深防禦（Defense-in-Depth）安全藍圖
| 安全層級 | Kubernetes 元件 | 解決的安全問題 |
| :--- | :--- | :--- |
| **API 與生命週期** | `agent-sandbox` CRDs | 管理有狀態單一工作區、預熱池與休眠恢復 |
| **核心隔離（Runtime）** | `RuntimeClass`（**gVisor** / **Kata Containers**） | 標準 `runc` 共用宿主機 Linux Kernel；改用 gVisor 使用者空間攔截系統呼叫，或 Kata 輕量 MicroVM 獨立客體核心，防止容器逃逸 |
| **網路隔離** | `NetworkPolicy` + Egress Proxy | 限制 Pod 連入與連出，封鎖雲端 Metadata 位址（如 `169.254.169.254`），並強迫外連走網域白名單代理 |
| **Pod 執行權限** | **Pod Security Standards（Restricted）** | 強制 `runAsNonRoot: true`、移除所有 Linux Capabilities（`drop: ["ALL"]`）與唯讀根檔案系統（僅掛載可寫工作區） |
| **叢集授權控制** | **RBAC** | 為每個沙盒配發最小權限 `ServiceAccount`，權限嚴格限縮於專屬開發 Namespace，禁止存取其他 Namespace 的 Secret |
