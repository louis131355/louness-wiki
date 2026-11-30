---
title: "沙盒與雙重隔離：為什麼 Harness 不能取代系統安全邊界"
slug: "sandbox-and-isolation"
type: "concept"
status: "Growing"
updated: "2026-11-23"
sources: ["src-05-claude-code-sandboxing", "src-06-k8s-agent-sandbox", "src-07-owasp-agent-security", "src-08-project-ppt-week02"]
related: ["coding-harness-architecture", "kubernetes-agent-execution", "zero-trust-opa-devsecops"]
---

# 沙盒與雙重隔離：為什麼 Harness 不能取代系統安全邊界

> **白話比喻**：`Coding Harness` 就像是給 AI 戴上的「工作規定說明書」，但要防止它誤拆承重牆或把公司機密寄出去，必須把它放進「沒有對外窗戶、門外還有保全的防爆實驗室」——這就是 **沙盒（Sandbox）**。

## 一、問題根源：審批疲勞與間接提示詞注入

綜合 [[src-05-claude-code-sandboxing]] 與 [[src-07-owasp-agent-security]]，讓 AI Agent 直接在本機執行命令會遇到兩難：
1. **審批疲勞（Approval Fatigue）**：每次執行 `bash` 都跳窗叫人類確認，工程師最後會直接按「全部允許」。
2. **間接提示詞注入（Indirect Prompt Injection）**：一旦 Agent 讀取到藏有惡意指令的 `README.md`、Issue 或相依套件，在沒有隔離的環境下就能直接讀取 `~/.ssh` 金鑰或發動破壞性刪除（`rm -rf`）。

這也直接印證了 [[src-08-project-ppt-week02]] Slide 05 的核心判斷：**[[coding-harness-architecture]] 僅負責任務流程控制，「並非強制安全邊界」**。

## 二、Anthropic 雙重隔離支柱（Dual Isolation）

根據 [[src-05-claude-code-sandboxing]]，真正有效的沙盒必須在作業系統或容器層**同時強制實施兩件事**，缺一不可：

1. **檔案系統隔離（Filesystem Isolation）**：只允許讀寫該專案的指定工作區，嚴格封鎖家目錄設定檔、SSH 金鑰與系統機密目錄。
2. **網路出口隔離（Network Egress Isolation）**：預設切斷對外網際網路，只開放受核准的白名單網域或 Proxy——**即使攻擊者透過注入誘導 Agent 讀到工作區內部的字串，沒有對外網路也無法把資料外洩（Exfiltrate）**。

## 三、從本機沙盒到容器隔離的邊界提醒

- **短生命週期環境**：任務完成即銷毀的可拋棄式環境（Ephemeral Containers / MicroVM），能徹底清除殘留檔案或異常背景行程。
- **容器隔離的真實邊界**：如同 [[src-08-project-ppt-week02]] Slide 05 與 [[src-06-k8s-agent-sandbox]] 共同指出，一般容器（`runc`）仍共用宿主機 Kernel；若要承受不可信程式碼執行，需要進入 [[kubernetes-agent-execution]] 搭配更強化的 Runtime（如 gVisor / Kata）與 [[zero-trust-opa-devsecops]] 策略治理。
