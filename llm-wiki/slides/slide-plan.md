# 教學簡報逐頁大綱（`slide-plan.md`）

- **簡報標題**：AI Coding Agent 與 Harness 入門：如何安全地讓 AI 幫你寫程式？
- **目標受眾**：完全沒接觸過 Agent Engineering 或 Kubernetes 安全架構的初學者
- **知識來源**：`llm-wiki/wiki/`（6 篇綜合概念頁 + 8 篇來源筆記）
- **單頁預算**：一般教學頁可見內文 `<= 650` 字元（互動測驗頁 `<= 950` 字元）

---

### Slide 01｜封面與學習地圖
- **教學目標**：建立閱讀期待，點出四個核心問題（Agent 是什麼、為何需要 Harness、為何要隔離、怎麼安全驗收）。
- **白話破題**：把「會自己打開電腦改程式碼的 AI」比喻成剛進團隊的新手實習生——你需要給他規範、安全工位和驗收流程。
- **Wiki 來源**：`workflows-vs-agents`, `coding-harness-architecture`, `src-08-project-ppt-week02`

### Slide 02｜問題起點：當 AI 從「聊天」變成「自己改程式」
- **教學目標**：讓新手理解「聊天機器人」與「能執行指令的 Coding Agent」在風險上的本質差異。
- **白話破題**：聊天 AI 頂多答錯一句話；Coding Agent 卻能執行 `bash`、改檔案、裝套件，若失控或遇到藏在文件裡的惡意指令（Prompt Injection），可能直接刪錯檔案或外洩金鑰。
- **Wiki 來源**：`workflows-vs-agents`, `sandbox-and-isolation`, `src-08-project-ppt-week02`

### Slide 03｜先分清楚：Workflow（照食譜）vs. Agent（自主迴圈）
- **教學目標**：透過日常比喻分清固定流程與自主代理人的差別與適用時機。
- **白話破題**：`Workflow` 像照固定食譜微波加熱；`Agent` 像廚師邊試吃邊微調火候。
- **關鍵要點**：Anthropic 建議 Simplicity First；步驟固定用 Workflow，需要邊改邊測才用 Agent，且必須搭配外圍控制。
- **Wiki 來源**：`workflows-vs-agents`, `src-01-building-effective-agents`

### Slide 04｜核心公式：`Agent = Model + Harness`
- **教學目標**：用一句話講懂「Harness」是什麼，以及為什麼工程師重點不在寫更長 Prompt。
- **白話破題**：模型（Model）是大腦；圍繞大腦的辦公桌、SOP 手冊、工具箱與品管儀器，全部合稱 **Harness**。
- **關鍵要點**：引用 OpenAI Codex 經驗（`Humans Steer, Agents Execute`）——Agent 犯錯時要修 Harness（補規則與檢查），而不是只把 Prompt 拉長。
- **Wiki 來源**：`coding-harness-architecture`, `src-03-openai-harness-engineering`

### Slide 05｜長任務為何翻車？Initializer + Coding Agent 解救失憶
- **教學目標**：解釋 AI 跨輪對話會「忘記進度」的兩種失敗模式與解決方法。
- **白話破題**：每次開新對話都像失憶的工讀生，靠桌上的「專案交接本」和「打勾清單」才能接力完成工作。
- **關鍵要點**：過度野心 vs. 過早宣告勝利；Anthropic 用 Initializer + Coding Agent 搭配 `feature_list.json`（預設 `passes: false`）與 `claude-progress.txt` 穩定推進。
- **Wiki 來源**：`coding-harness-architecture`, `src-02-effective-harnesses`

### Slide 06｜Harness 的雙控制桿：Guides（前饋）vs. Sensors（回饋）
- **教學目標**：介紹 Martin Fowler 的控制理論模型，說明規則與自動檢查為何缺一不可。
- **白話破題**：開工前給看的作業圖卡是 **Guides**；完工後把關的雷射量測儀是 **Sensors**。
- **關鍵要點**：Guides（如 `AGENTS.md`、Skills）提高第一次做對機率；計算型 Sensors（Linter、測試、`verify.py`）將品質左移、抓出違規。
- **Wiki 來源**：`guides-and-sensors`, `src-04-fowler-harness-engineering`

### Slide 07｜關鍵轉折：Harness 不是強制安全邊界，為什麼需要雙重沙盒？
- **教學目標**：帶出本專題最關鍵的架構轉折——規則不等於安全隔離。
- **白話破題**：規定「請勿進入機房」只是貼在牆上的告示牌（Harness）；真正防止闖入靠的是實體門鎖與防爆玻璃（Sandbox）。
- **關鍵要點**：破解人類「審批疲勞」；Anthropic 雙重隔離（檔案系統隔離 + 網路出口隔離）缺一不可，阻斷資料外洩路徑。
- **Wiki 來源**：`sandbox-and-isolation`, `src-05-claude-code-sandboxing`, `src-08-project-ppt-week02`

### Slide 08｜Kubernetes 執行層：把 Agent 關進受控工作區
- **教學目標**：讓不熟 K8s 的初學者看懂為什麼要用 Kubernetes 來跑 Agent，以及它限制了什麼。
- **白話破題**：把 K8s 想成智慧大樓管理處——自動開出隔間（Pod/Job）、發放限定樓層門禁卡（RBAC）、鎖死對外水管線（NetworkPolicy）。
- **關鍵要點**：有狀態單例沙盒（`agent-sandbox`）、Pod Security（非 Root）、解決容器共核限制（gVisor / Kata）、Week 03 用 `kind` 先建最小安全實驗環境。
- **Wiki 來源**：`kubernetes-agent-execution`, `src-06-k8s-agent-sandbox`, `src-08-project-ppt-week02`

### Slide 09｜最後防線：Zero Trust、OPA 政策攔截與 DevSecOps 獨立驗收
- **教學目標**：說明「就算在沙盒裡寫完程式，為什麼還不能直接合併上線」。
- **白話破題**：廚師就算在安全廚房裡做完菜，端出去前還是要過食安法規守門員（OPA）和獨立檢驗站（CI/CD）。
- **關鍵要點**：Zero Trust（短時效憑證、外部資料皆不可信）、OPA 攔截高風險工具呼叫、SAST/SCA/Secrets/SBOM 掃描與人工審批門檻（HITL）。
- **Wiki 來源**：`zero-trust-opa-devsecops`, `src-07-owasp-agent-security`, `src-08-project-ppt-week02`

### Slide 10｜一張圖串起全部：三層安全 AI 開發架構與修復閉環
- **教學目標**：整合前面 9 頁所有概念，讓讀者看懂整座安全 AI 開發平台的資料流向與修復閉環。
- **關鍵要點**：三層分工（Harness 控制層 → K8s 執行層 → DevSecOps 驗證層）＋跨層 OPA/Zero Trust 治理 ＋ 失敗自動回流受控修復。
- **Wiki 來源**：`src-08-project-ppt-week02`, `coding-harness-architecture`, `kubernetes-agent-execution`, `zero-trust-opa-devsecops`

### Slide 11｜新手快篩互動測驗（3 題即時批改）
- **教學目標**：透過 3 題情境題確認讀者理解 Workflow vs. Agent、Guides vs. Sensors、Harness 非強制安全邊界。
- **互動設計**：點選選項後立即顯示對錯顏色、對應 Wiki 概念的簡短白話解析與總分計數。
- **Wiki 來源**：`workflows-vs-agents`, `guides-and-sensors`, `sandbox-and-isolation`

### Slide 12｜總結與本簡報的 LLM Wiki 生成流程（Loop & Graph）
- **教學目標**：呼應本次作業重點，展示這份簡報如何透過「8 篇 Ingest Loop → 6 篇概念頁 → `slide-plan.md` 左移檢查 → HTML 簡報 → `verify_wiki_slides.py`」產出。
- **Wiki 來源**：`coding-harness-architecture`, `guides-and-sensors`, `src-08-project-ppt-week02`
