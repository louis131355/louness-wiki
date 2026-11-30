---
title: "Kubernetes Agent 執行層：Pod Security、RBAC 與 NetworkPolicy"
slug: "kubernetes-agent-execution"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-06-k8s-agent-sandbox", "src-08-project-ppt-week02"]
related: ["sandbox-and-isolation", "zero-trust-opa-devsecops"]
---

# Kubernetes Agent 執行層：Pod Security、RBAC 與 NetworkPolicy

> **白話比喻**：如果沙盒是一間防爆實驗室，那 **Kubernetes（K8s）** 就是整棟智慧大樓的管理系統——負責自動開出隔間（Pod / Job）、發放只能進特定樓層的門禁卡（RBAC）、鎖死對外網路管線（NetworkPolicy），並在任務結束後一鍵清理復原。

## 一、為什麼傳統 K8s Deployment 不適合跑 Coding Agent？

根據 [[src-06-k8s-agent-sandbox]]，傳統網站服務是「無狀態、隨時可砍掉重開」的；但 AI Coding Agent 需要在工作區內連續改檔、跑測試與保留中間狀態，屬於**有狀態（Stateful）、長時運行、單一實例（Singleton）**的工作負載。透過 `kubernetes-sigs/agent-sandbox` 提供的 `Sandbox`、`SandboxWarmPool` 與 `SandboxClaim` 等原生資源，可以解決單一工作區生命週期與冷啟動問題。

## 二、K8s 執行層的四道強制限制（整合 Week 02/03 專題規劃）

結合 [[src-08-project-ppt-week02]]（Slide 02、06）與 [[src-06-k8s-agent-sandbox]]，一個受控的 K8s Agent 執行層由四個機制構成：

| 防護面向 | K8s 機制 | 強制限制內容 |
| :--- | :--- | :--- |
| **核心與權限隔離** | **Pod Security（Restricted）** ＋ `RuntimeClass` | 強制非 Root 執行（`runAsNonRoot`）、丟棄所有 Linux Capabilities、唯讀根檔案系統；需要時可搭配 **gVisor / Kata** 克服傳統容器共核邊界 |
| **API 存取權限** | **RBAC + 專屬 ServiceAccount** | 將權限鎖定在單一測試 Namespace，禁止讀取其他 Namespace 的 Secret 或操作叢集級資源 |
| **網路連線控制** | **NetworkPolicy** | 限制工作負載對內與對外連線，封鎖雲端 Metadata 位址（`169.254.169.254`），僅允許經白名單代理連線 |
| **資源與紀錄管控** | **Job / Namespace / Resource Limits** | 限制 CPU 與記憶體上限避免無限迴圈耗盡資源，並保留完整執行狀態與 Logs 供事後稽核 |

## 三、從最小安全實驗環境起步（Week 03 落地路徑）

呼應 [[src-08-project-ppt-week02]] Slide 06 的務實路線：在還沒引入多 Agent 之前，應先以 `kind` 建立本地測試叢集與獨立 Namespace，親手驗證「不合規 Pod（例如試圖以 Root 啟動）確實會被 Pod Security 拒絕」，再逐步整合至整個 [[sandbox-and-isolation]] 與 [[zero-trust-opa-devsecops]] 架構。
