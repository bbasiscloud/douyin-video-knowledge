# DeskDive：16.3 MB 纯 Rust 开源桌面 Agent，对标 OpenAI Skydive（视频解析笔记）

## 一、视频基本信息

| 项目 | 内容 |
|---|---|
| 视频标题 | 16MB纯Rust！开源平替Skydive，全平台桌面控屏 |
| 作者 | 极客阁楼（抖音号 51506648827），签名：浏览 GitHub 和 HN，分享优质开源项目 |
| 分享链接 | https://www.iesdouyin.com/share/video/7719702603176611114/ |
| 原始短链 | https://v.douyin.com/0cz3_s9mAfY/ |
| 视频 ID | 7719702603176611114 |
| 发布时间 | 2026-12-16 09:08:52（UTC+8；由 CreateTime=1797383332 转换） |
| 互动数据（抓取时） | 点赞 231、评论 9、收藏 289、分享 76；评论列表接口返回空 |
| 话题标签 | #GitHub #Rust #AI控屏 #DeepSeek #宝藏经验分享计划 |

> 说明：抖音高质量文本提取接口返回空；本笔记事实以视频文案（Desc/Caption）为线索，再与公开 GitHub 仓库 README、Hacker News 原文及 OpenAI 官方帮助中心逐一核实。视频口播/画面中未在文案与上游 README 出现的数字，不写成确定事实。

## 二、视频声称要点（与上游核实结果对照）

| 视频文案声称 | 上游 README / 官方核实结果 | 结论 |
|---|---|---|
| GitHub 新项目 DeskDive（v0.1.0），纯 Rust 编写，只有 16.3 MB | 仓库 `lymvista/DeskDive`，Release v0.1.0；release 剥离 ELF 二进制 16,306,952 字节（16.3 MB）；主语言 Rust；无 Electron / Chromium 外壳 | 属实 |
| 不绑浏览器内核，全平台都能跑 | 预编译包覆盖 Linux x86_64 / Linux ARM64、macOS Apple Silicon / Intel、Windows x64；Linux X11 为主测环境，Wayland 为特性门控开发中 | 基本属实；注意 Wayland 输入控制尚未完成（见第六节限制） |
| 直连 DeepSeek 和本地 Ollama | 支持 DeepSeek（`deepseek-chat` fast / low reasoning）、Gemini 4 Live、本地 Ollama、任意 OpenAI 兼容端点、本地 CUDA worker | 属实 |
| 系统底层切窗监听 2.3 微秒 | README：OS 窗口焦点谓词 `FocusChanged` 2.3 µs p50（0.0023 ms，n=19，X11） | 属实，但为 Linux X11 实测值 |
| 1080p 共享内存抓屏 5.74 毫秒 | README：1920×1080 MIT-SHM 抓屏 5.74 ms p50 / 8.71 ms p95（n=20，X11） | 属实，X11 实测 |
| RTX 4090 跑 0.8B 点击推理 24.83 毫秒 | README：`SteelmanLabs/Dexter-1-0.8B` 在 RTX 4090 上冷启动 RTT 40.97 ms，配对缓存后 24.83 ms（约 40 步/秒） | 属实；24.83 ms 为缓存后数值，非冷启动 |
| 2B 复核弹窗 12 次全对约 400 毫秒 | README：`omlab/VLX-Decide-1.0-2B` 视觉复核 403.71 ms p50，12/12 判定准确（关闭对话框与未变 UI 检查） | 属实；样本量为 12 次，非大规模评测 |
| 内置 MCP 协议一行命令挂进 Claude Code | 内置 stdio MCP server；`deskdive mcp --print-config` 输出配置片段，可接入 Claude Code、Codex、Cursor、OpenCode | 属实 |
| 动键鼠秒交权，双击 Esc 十毫秒急停 | 移动物理鼠标越过死区或按任意键立即暂停；双击 Escape 或点 Stop，停止应答 10.74 ms（Cancel 应答 15.89 ms） | 属实 |
| 高危操作锁定 Reviewing，必须桌面点 Confirm | 破坏性操作停在本地 `Confirm` 按钮前；MCP 调用无法清除 Reviewing 状态 | 属实 |

## 三、项目定位

DeskDive 是一个原生 Rust 编写的开源桌面 Agent（GUI / computer-use agent）：把屏幕画面与语音或文本命令流转给用户自选的 AI 模型，由模型给出动作，本地执行鼠标点击、键盘输入、窗口聚焦等桌面操作，并保留人工接管与安全确认门禁。

核心设计思路：**把云端规划（planner）与毫秒级本地执行拆开**。传统截图循环型 computer-use Agent 每次点击都卡在云端往返；DeskDive 将规划、本地执行、OS 状态校验、安全门禁分层，各阶段可在 TOML 配置中热替换。

## 四、上游核实到的项目档案

| 字段 | 内容 |
|---|---|
| 仓库地址 | https://github.com/lymvista/DeskDive |
| 项目主页 / 对比页 | https://lymvista.github.io/DeskDive/ |
| 发布版本 | v0.1.0（GitHub Releases，附 SHA256SUMS） |
| 许可证 | 双许可：MIT OR Apache-2.0 |
| 主语言 | Rust（README 徽章要求 Rust 1.89+） |
| 二进制体积 | 16,306,952 字节（16.3 MB，剥离 release ELF） |
| 支持平台 | Linux（X11 实测；Wayland 特性门控）、Windows、macOS |
| 可接入模型 | DeepSeek（fast / low reasoning）、Gemini 4 Live（双向语音 WebSocket）、Ollama、任意 OpenAI 兼容 HTTP 端点、自定义路由网关；可选本地 CUDA worker：Dexter-1-0.8B（指针控制）、VLX-Decide-1.0-2B（动作后视觉复核） |
| MCP 集成 | 原生 `deskdive mcp` stdio JSON-RPC server，面向 Claude Code / Codex / Cursor / OpenCode |
| HN 讨论 | Show HN: DeskDive – 16 MB Rust open-source alternative to OpenAI Skydive（item id 50905062，2026-12-15） |

### 预编译产物（v0.1.0）

| 目标三元组 | 产物 | 平台 |
|---|---|---|
| `x86_64-unknown-linux-gnu` | `deskdive-x86_64-unknown-linux-gnu.tar.gz` | Linux x86_64 |
| `aarch64-unknown-linux-gnu` | `deskdive-aarch64-unknown-linux-gnu.tar.gz` | Linux ARM64 |
| `aarch64-apple-darwin` | `deskdive-aarch64-apple-darwin.tar.gz` | macOS Apple Silicon |
| `x86_64-apple-darwin` | `deskdive-x86_64-apple-darwin.tar.gz` | macOS Intel |
| `x86_64-pc-windows-msvc` | `deskdive-x86_64-pc-windows-msvc.zip` | Windows x64 |

## 五、安装与运行命令（来自上游 README）

### 1. 直接安装二进制

Linux / macOS：

```sh
curl -fsSL https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.sh | sh
```

Windows（PowerShell）：

```powershell
irm https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.ps1 | iex
```

### 2. 源码编译（Rust 1.89+）

```sh
cargo install --locked --git https://github.com/lymvista/DeskDive
```

Wayland 特性需显式开启：

```sh
cargo install --locked --features wayland --git https://github.com/lymvista/DeskDive
```

### 3. 配置与启动

```sh
# 本地存放 API Key（权限 700 目录 / 600 文件，不进 git）
mkdir -p ~/.config/deskdive && chmod 700 ~/.config/deskdive
printf 'GEMINI_API_KEY=...\nDEEPSEEK_API_KEY=...\n' > ~/.config/deskdive/env
chmod 600 ~/.config/deskdive/env

# 体检：显示采集、音频工具、模型就绪情况
deskdive doctor
deskdive doctor --json

# 语音 + 屏幕会话（设置 GEMINI_API_KEY 时使用 Gemini 4 Live）
deskdive run
# 纯文本会话（无麦克风；设置 DEEPSEEK_API_KEY 时优先 DeepSeek）
deskdive run --text-only --prompt "Describe the active window."
# 从 TOML 加载配置档
deskdive run --config deskdive.example.toml
# 输出非破坏性 stdio MCP 配置片段
deskdive mcp --print-config
# 本地抓屏与模型基准测试
deskdive bench --output runs/local --json
```

也可让编码 Agent 自行安装：`npx skills add lymvista/DeskDive`，或将 README 中 60 秒引导段落粘贴给 Claude Code / Codex / Cursor / OpenCode。

## 六、实测性能数据（上游基准环境，注意适用范围）

基准环境：Intel Core i9-14900KF（24 核 32 线程）+ NVIDIA RTX 4090（24 GiB VRAM），Linux X11（内核 5.15.0-204-generic，驱动 615.71.09）。数据由 `deskdive bench` 与真实桌面采集得到。

### 运行时、抓屏与安全延迟

| 测量项 | 条件 | 结果 |
|---|---|---|
| Release 二进制体积 | 剥离 ELF `target/release/deskdive` | 16,306,952 字节（16.3 MB） |
| 1920×1080 抓屏（MIT-SHM） | 实时 X11 桌面，n=20 | 5.74 ms p50 / 8.71 ms p95 |
| OS 窗口焦点谓词（FocusChanged） | 活动 X11 显示，n=19 | 2.3 µs p50（0.0023 ms） |
| 隔离 `os_gui_20` 控制循环 | 1280×720 Xvfb，n=20 | 49.32 ms p50（约 20 动作/秒）/ 78.09 ms p95 |
| 真实 Chrome + Excalidraw HUD Stop 应答 | 1440×900、30 fps 演示，284 帧 | 10.74 ms（Cancel 应答 15.89 ms） |

### 本地 GPU 与云端模型

| 组件 / 模型 | 硬件 / 配置 | 实测延迟与备注 |
|---|---|---|
| `SteelmanLabs/Dexter-1-0.8B`（engine/dexter） | RTX 4090，峰值显存 3,082 MiB | 冷启动 RTT 40.97 ms → 配对缓存 24.83 ms（-39.4%，约 40 步/秒）；握手 41.79 ms |
| `omlab/VLX-Decide-1.0-2B`（engine/vlx） | RTX 4090，峰值显存 5,700 MiB | 403.71 ms p50；12/12 判定准确（关闭对话框、未变 UI 检查） |
| `deepseek-chat`（fast，deepseek-flash 后端） | API 会话，n=5 | TTFT 1,358.83 ms p50（实时轮次 1,451.0 ms） |
| `deepseek-chat`（低推理，thinking=true, low） | API 会话，n=5 | TTFT 1,489.22 ms p50（多轮工具调用 2,785.21 ms） |
| `models/gemini-4-live`（16 kHz PCM 输入 / 24 kHz 输出） | 实时双向 WebSocket | 文本提示：建立 1,622.71 ms，首音频 2,426.12 ms；语音提示：建立 1,281.46 ms，首音频 2,983.55 ms |

## 七、DeskDive 与 OpenAI Skydive 对比

### Skydive 官方事实（OpenAI 帮助中心 / 官方公告，2026-12）

- Skydive 是 ChatGPT 桌面 App 内的桌面操控 Agent，**仅提供于 macOS 版 ChatGPT 桌面应用**（需 macOS 26 或更高版本；Windows 版暂无日期）。
- 订阅门槛：ChatGPT Pro（Pro 100 / Pro 200 / Pro 500，月费 100 / 200 / 500 美元）或 Business Premium（125 美元/席/月）；Free、Go、Plus、Business 标准席位不含；个人 Pro 在 EEA、英国、瑞士不可用。
- 用量与 ChatGPT 工作、Codex 共享额度；Pro 500 另有 Fastest 速度档，消耗额度更快。
- 模型仅限 OpenAI 模型；安全控制由 ChatGPT 桌面 App 内部管理。

### 对比表（上游 README 口径，2026 年 12 月核实）

| 维度 | DeskDive v0.1.0 | OpenAI Skydive |
|---|---|---|
| 许可证 | MIT OR Apache-2.0（开源） | 专有（Proprietary） |
| 模型 | 任意模型：DeepSeek、Gemini 4 Live、Ollama、OpenAI 兼容 API、本地 CUDA worker | 仅 OpenAI 模型 |
| 平台 | Linux（X11 实测；Wayland 特性门控）、Windows、macOS | 仅 ChatGPT macOS 桌面 App |
| 分发与成本 | 单个 16.3 MB Rust 二进制；自带 API Key 或本地 GPU | ChatGPT Pro（100–500 美元/月）或 Business Premium（125 美元/席/月）；有每周时长上限 |
| MCP 与脚本化 | 原生 `deskdive mcp` stdio JSON-RPC server + `doctor --json` + `bench --json` | 消费级桌面 UI |
| 安全控制 | 鼠标/键盘即时接管；双击 Escape / HUD Stop（10.74 ms）；本地 Confirm 门禁，MCP 调用无法绕过 | 在 ChatGPT 桌面 App 内部托管 |

## 八、架构与安全机制要点

- **规划器 / 语音路由**：预置配置档支持 `deepseek-chat` fast（`fast`）、低思考（`reason`）、Gemini 4 Live 双向语音（`live`）、OpenAI 兼容端点、本地 Ollama、自定义网关路由（`router`，经 `DESKDIVE_ROUTER_KEY`）。
- **点击穿透 Rust HUD**：顶部浮动胶囊停靠在工作区中央，渲染可点击焦点矩形；HUD 本身被排除在 DeskDive 自身 MIT-SHM 抓屏帧之外（README 称像素级一致）。
- **微秒级 OS 校验 + 可选 RTX 4090 CUDA worker**：快速本地窗口焦点谓词在微秒级校验常规动作；可选本地 GPU worker 提供 Dexter-1-0.8B 指针步进与 VLX-Decide-1.0-2B 动作后视觉复核。
- **安全门禁**：物理鼠标越过死区或按任意键立即暂停；双击 Escape 或点 Stop 停止；破坏性操作冻结在 Reviewing 状态，必须在本地桌面覆盖层点击 Confirm，模型与 MCP 调用均不能清除该状态。

## 九、限制与未确认项（避免把视频宣传当成既定事实）

1. **Wayland 支持尚未完成**：原生 Wayland 目前可抓屏（依赖 `grim`），但尚不能移动鼠标或按键，也没有 HUD；无输入控制的会话会拒绝一切作用于桌面的动作（点击、输入、打开 URL、启动应用、聚焦窗口），仅允许观察、标注与停止。提供 XWayland 的 Wayland 桌面仍走 XWayland。
2. **基准数据环境单一**：所有延迟数字来自 i9-14900KF + RTX 4090 的 Linux X11；macOS、Windows、Wayland 上的性能与稳定性上游尚未给出同等实测。
3. **小样本复核**：VLX-Decide-1.0-2B 的 12/12 准确基于 12 次判定，不代表大规模生产环境可靠性。
4. **24.83 ms 为缓存后数值**：Dexter-1-0.8B 冷启动 RTT 为 40.97 ms；视频文案只引用了缓存后的 24.83 ms。
5. **仓库热度与成熟度**：HN 发布于 2026-12-15，版本 v0.1.0，属早期项目；Star 数、issue 活跃度、长期维护情况需另行观察。本笔记未独立克隆仓库审查源码实现，README 自述的安全隔离与像素排除等结论以项目文档为准。
6. **视频评论区**：接口返回空评论列表，未取得观众反馈或补充链接；视频字幕/口播中若出现 README 未记载的第三方模型名或命令，本笔记不予收录。
7. **同类开源项目**（搜索中出现，与本项目区分，勿混淆）：`saadkamal/opensky`（JavaScript/Electron）、`BOT-HARI-01/opendive`（TypeScript）等也是 Skydive 风格桌面 Agent，仓库与许可证各自独立。

## 十、一句话结论

视频介绍的 **DeskDive** 是真实存在的开源 Rust 桌面 Agent（`github.com/lymvista/DeskDive`，MIT OR Apache-2.0，v0.1.0，16.3 MB 单二进制），定位为跨平台、模型中立的 OpenAI Skydive 开源替代；其文案中的体积、平台、模型接入、MCP 集成与安全门禁均能在上游 README 得到对应，但性能延迟主要是 Linux X11 单机实测，Wayland 输入控制与 macOS/Windows 稳定性仍是待验证项。

## 参考来源

- 抖音视频：https://www.iesdouyin.com/share/video/7719702603176611114/
- DeskDive 仓库：https://github.com/lymvista/DeskDive
- DeskDive README（raw）：https://raw.githubusercontent.com/lymvista/DeskDive/main/README.md
- 项目主页：https://lymvista.github.io/DeskDive/
- HN 讨论：https://news.ycombinator.com/item?id=50905062
- OpenAI Skydive 官方公告：https://openai.com/index/meet-skydive/ （经搜索摘要归档）
- OpenAI 帮助中心：在 Mac 上使用 Skydive：https://help.openai.com/zh-hans-cn/articles/20001745-using-skydive-on-your-mac
