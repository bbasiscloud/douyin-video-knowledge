# Freefall：开源复刻风格的 Skydive 桌面语音屏幕 Agent（抖音视频解析笔记）

## 一、视频基本信息

| 项目 | 内容 |
|---|---|
| 视频标题 | Skydive被复刻出来个freefall |
| 作者 | neer的AI库（抖音号 / UniqueId：81481952195） |
| 作者简介 | AI自动化改造✘青少年教育✘AI架构✘解决方案；最新《小辣椒·智能组织》项目已开源，持续开源一系列项目 |
| 视频文案 Desc | Skydive被复刻出来个freefall 这玩意真是人机交互的分水岭啊。小豆还是可惜了#小豆 #freefall #skydive |
| 字幕 Caption | 这玩意真是人机交互的分水岭啊。小豆还是可惜了#小豆 #freefall #skydive |
| 话题标签 | #小豆 #freefall #skydive |
| 视频 ID | 7721392605884237440 |
| 原始短链 | https://v.douyin.com/jsyCpLudCY0/ |
| 完整分享链接 | https://www.iesdouyin.com/share/video/7721392605884237440/?region=CN&mid=7721392595917949759&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=p3qsWzWW6eSyNqtuaVKHULgqQSTvd6VqDQDFwCkkow0-&share_version=400000&ts=1797843210&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D |
| 发布时间 | 2026-12-20 22:26:57（UTC+8；由 CreateTime=1797776817 转换） |
| 视频时长 | 01:32（抖音页面播放器显示） |
| 互动数据（工具返回时） | 点赞 202、评论 24、收藏 104、分享 93 |
| 高质量文本接口 | 返回空；视频口播 / 画面 OCR 未取得，本笔记上游事实以 README、GitHub 页面和 OpenAI 官方公告交叉核实 |

> 说明：视频页面登录弹窗遮挡了画面细节；可读取到的公开信息只有标题、文案、标签、播放器状态、评论和作者回复。视频演示中具体使用了哪个模型、API、快捷键顺序和任务步骤，未在元数据中公开，下文不补造。

## 二、视频声称要点与上游核实结果

| 视频文案 / 页面可见信息 | 上游 README / GitHub / OpenAI 官方核实结果 | 结论 |
|---|---|---|
| Skydive 被复刻出来个 Freefall | Freefall 是 OpenAI Skydive 的开源替代方案（open-source alternative），不是 OpenAI 官方复刻版；仓库为独立 MIT 项目，未获得 OpenAI、ChatGPT 或 Skydive 认可 | 定位属实；“复刻”应理解为同类桌面 Agent 的开源平替 |
| 这玩意是人机交互的分水岭 | 这是作者观点与视频评价；OpenAI 官方将 Skydive 描述为把语音 / 文字转为桌面操作的新界面，并用连续实时视频流和音频流替代旧截图循环 | “分水岭”属主观判断；实时语音 + 屏幕操作的产品方向有官方资料支撑 |
| Freefall 可接入不同模型 | README：规划模型支持 OpenAI、Anthropic、Google Gemini、OpenRouter、Ollama、LM Studio、vLLM、任意 OpenAI 兼容服务；也可通过已登录的 Codex CLI 使用 ChatGPT 方案；另有快速决策模型后端 | 属实 |
| 评论区询问“接什么模型 / API” | README 不绑定单一厂商；云端模型按 token 计费，本地模型取决于硬件；视频本身未展示所选模型或 API | 模型与 API 信息在视频中未公开 |
| 作者回复：未来语音交互场景可能比自己按手机还重要 | Freefall README 提供按住快捷键说话、部分语音转写、可选 Live 全双工语音预览；Skydive 官方也支持语音或文字下达任务 | 语音控制方向属实；“比按手机更重要”仍是作者推断 |
| 页面搜索联想出现“freefall手机版” | README 当前客户端为 Mac 原生应用、Windows MSI 预览版、Linux AppImage 预览版；未核实到 iOS / Android 手机 App | 不能把视频当成手机端工具；移动版本状态未确认 |

## 三、Freefall 项目档案（GitHub README，2026-12-21 读取）

| 字段 | 内容 |
|---|---|
| 仓库地址 | https://github.com/walidboulanouar/freefall |
| 项目主页 | https://freefall.run/ |
| 当前版本 | v0.3.0（README 标注 2026-12-17 发布；指南页面仍列 v0.2.0，以仓库 README 为准） |
| 许可证 | MIT |
| 仓库热度（读取时） | Star 37.2k、Fork 6.3k；Issues 397、Pull Request 1.8k |
| 产品定位 | 语音 + 屏幕桌面 Agent：流式读取屏幕和语音，由规划模型生成命令，快速决策模型处理边界判断，本地执行鼠标与键盘操作 |
| 平台支持 | Mac：macOS 14+、Apple 芯片；Intel Mac 不支持。Windows MSI 与 Linux x86_64 AppImage 为预览版；屏幕标注等部分能力目前主要支持 macOS |
| 支持模型 | OpenAI、Anthropic、Gemini、OpenRouter、Ollama、LM Studio、vLLM、OpenAI 兼容服务；决策模型可使用 OpenAI Decisions、任意厂商结构化输出、TypeSafe Jev、本地启发式规则或自有服务器模型 |
| 本地语音 | 可选本地 Whisper 语音识别；音频只发送到本机回环地址；Live 模式开启时本地语音模型会被关闭 |
| 自动化接入 | `freefall mcp` MCP 服务器，可供 Claude Code、Codex、Cursor 等其他 Agent 通过同一套安全门禁观察屏幕并发起任务；另有 Python CLI 与本地 brain server |

### 项目能力摘要

- **四种运行模式**
  - Dry-run：基于真实屏幕生成计划，展示将要操作的位置，但不发出输入。
  - Background：在目标应用内操作，保持用户指针自由；应用默认使用 Background 模式。
  - Drive：使用真实鼠标和键盘，需要在设置中主动开启。
  - Guide：只解释、指示和标注，不执行操作。
- **安全停止**：1 秒内连按两次 Esc 停止全部操作；触碰鼠标或键盘会暂停 Agent。发送、删除、付款、凭据输入等不可逆操作先请求确认；密码框不会被读取。
- **屏幕与语音输入**：ScreenCaptureKit 只发送带时间戳的变化帧；语音使用部分转写片段，请求完成后即可启动执行。Private 模式可只捕获选定的单个应用。
- **命令执行流程**：规划模型逐行写出命令（`click`、`type`、`press`、`drag`、`scroll` 等）；每一行写完成即可执行；边界问题交给快速决策模型；每行经过安全门禁后由本地执行器操作鼠标键盘；新帧再回流给模型。
- **离线 Demo**：脚本化 Demo 模型无需 API Key、无需网络；首次引导可先做无捕获、无外发的 dry run。
- **安装方式**：一行安装脚本校验 SHA-256 后安装；也可克隆仓库后 `make app` 构建。Mac 首次运行需授予屏幕录制、辅助功能和麦克风权限；应用尚未使用 Apple Developer ID 签名或公证。

## 四、OpenAI Skydive 官方事实（对照背景）

| 字段 | OpenAI 官方公告内容 |
|---|---|
| 发布日期 | 2026-12-14；2026-12-18 更新：Skydive 已在 ChatGPT Windows 桌面应用中提供 |
| 产品定位 | ChatGPT 桌面应用内的电脑操作界面；用户通过语音或文字下达目标，Skydive 查看屏幕并点击、输入、导航应用 |
| 模型基础 | GPT-6 模型家族；官方速度对照中提到 GPT-6.1 Terra |
| 输入方式 | 语音或文字；同一会话内可切换；可在描述任务时先启动第一步 |
| 屏幕反馈 | 可在屏幕上层叠加图形、简单视觉元素或应用标注；用户可随时观察、反馈并改变方向 |
| 实时架构 | 旧版 computer use 采用“请求截图 → 发送截图 → 执行动作 → 再截图”的循环；Skydive 发送桌面实时视频流，语音作为音频流直接进入模型 |
| 速度口径 | Default 档比旧版 ChatGPT computer use 快 17 倍；Fastest 档快 26 倍；OSWorld 2.1 任务平均约 2 分钟，旧版约 11 分钟 |
| 可用方案 | 发布时面向 EEA、英国、瑞士以外的 Pro 用户，以及全球 Business Premium 用户；用量与 ChatGPT、Codex 额度共享 |
| 停止方式 | 屏幕 Stop 按钮、连按两次 Esc，或启动会话的同一快捷键；鼠标输入优先于 Agent 输入 |
| 官方限制 | 应用和网页加载速度、应用自身操作频率限制仍会影响 Agent 速度；部分场景仍需持续完善 |

## 五、视频评论区可见信息

| 评论者 | 可见内容 | 备注 |
|---|---|---|
| 羽少如雪 | 大概还是要接这个 API 吧，你们用什么模型去接 | 询问模型 / API；视频元数据未给出答案 |
| 超越梦想 | 测一下这个 | 观众想看实测；本笔记未代替运行测试 |
| neer的AI库（作者回复） | 意思是未来语音的交互场景，可能比自己按手机还重要 | 作者对语音交互趋势的判断，不是产品参数 |
| 泷泽lol | 接什么模型 | 与上一条同类问题 |
| BIG-ZHANG | 好的 可以实现全自动化了 | 观众评价；README 仍保留人工确认、停止和接管机制，并非无监督全自动 |

## 六、未公开与未核实边界

1. **视频演示模型未知**：元数据和评论区只说明“可以接模型”，未显示演示使用 OpenAI、Anthropic、Gemini、本地模型还是 ChatGPT 方案；不能据此判断视频任务由哪一个模型完成。
2. **画面 OCR 缺失**：高质量文本接口返回空，页面登录弹窗遮挡视频帧；除播放器、标题、标签和评论外，画面中的按钮、命令、步骤文字未取得可靠 OCR。
3. **“小豆”含义未解释**：标签 #小豆 在视频文案中没有展开；笔记不推断它指向哪个产品、功能或竞品，也不写成优劣结论。
4. **手机端未确认**：页面搜索联想为“freefall手机版”，但 README 当前公开产物是 Mac、Windows 预览、Linux 预览；iOS / Android 客户端未在仓库 README 中核实。
5. **性能对比需看场景**：Skydive 的 17× / 26× 是 OpenAI 官方对照旧版 ChatGPT computer use 的口径；Freefall README 提供本地计时日志和基准工具，但视频未展示 Freefall 与 Skydive 的同任务跑分。
6. **早期版本与权限风险**：Freefall v0.3.0 迭代很快；Mac 应用尚未签名公证，Windows / Linux 为预览版。桌面 Agent 需要屏幕录制、辅助功能、麦克风等敏感权限，实际使用前应核对权限范围、数据外发对象和停止机制。
7. **本笔记未运行实测**：未在本机安装 Freefall，未复现视频中的桌面任务；安装命令、模式、模型列表和限制均来自仓库 README 与官方文档。

## 七、一句话结论

这条视频介绍的 **Freefall** 是真实存在的开源桌面语音屏幕 Agent（`github.com/walidboulanouar/freefall`，MIT，v0.3.0），定位为模型中立、可接云端或本地模型的 Skydive 同类替代；它通过变化帧屏幕流、语音转写、规划模型逐行命令、快速决策模型、安全门禁和本地鼠标键盘执行完成桌面操作。视频本身未公开演示模型、API、任务步骤和手机端状态；“人机交互分水岭”与“语音比按手机更重要”属于作者观点，需与产品参数分开看待。

## 参考来源

- 抖音视频：https://www.iesdouyin.com/share/video/7721392605884237440/
- Freefall GitHub 仓库：https://github.com/walidboulanouar/freefall
- Freefall 项目主页：https://freefall.run/
- Freefall 独立指南（中文，v0.2.0 口径）：https://freefall.sh/zh/
- OpenAI Skydive 官方公告：https://openai.com/index/meet-skydive/
- OpenAI Skydive 帮助中心：https://help.openai.com/articles/20001745
