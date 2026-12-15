# 【中文配音】C++ 搭配 GPT-6.3 Astra 的 AI 视频工作流（脑袋发芽转载 Chase AI《C++ Motion Guide》）

- 抖音作者：**脑袋发芽**（ShortId `29503028481`；浏览器页面显示粉丝 174、获赞 984；签名「知识进入大脑，了解更多AI知识」），本集为系列「海外AI资讯」第 17 集，页面标注 **「作者声明：内容为转载信息」**。
- 原始作者：**Chase AI**（YouTube 频道 `@Chase-H-AI`），原视频《C++ Motion Guide》/ WHITEOUT 教程：<https://www.youtube.com/watch?v=ezoixH2YtUQ>
- 视频 ID：`7719199350101904674`
- 短链：https://v.douyin.com/KUOrkBl2nJ0/
- 页面链接：https://www.douyin.com/video/7719199350101904674
- 分享链接（抖音 MCP `ShareInfo.Url` 原样）：
  https://www.iesdouyin.com/share/video/7719199350101904674/?region=CN&mid=7719199602238311231&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=wZBLJdxqOw1Ic3ee2lRX_3jDtOyR0PPC14DGwfK55Og-&share_version=400000&ts=1797328826&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D
- 发布时间：**2026-12-15 00:36:03（UTC+8）**，由 MCP `CreateTime=1797266163` 转换；浏览器页面显示「发布时间：2026-12-15 00:36」，分享页 meta 亦为 `20261215`。
  - 注：用户转发口令里的「06/03」是分享文本残留（与既往笔记中「01/27」同类），**不是发布日期**；本笔记以接口时间戳与页面可见发布时间为准。
- 视频时长：**14:06**（浏览器读取 `video.duration≈846.4s`），横屏录屏 + 英文原声中文字幕（双语硬字幕）。
- 页面文案（原样）：「【中文配音】C++搭配GPT-6.3 AstraAI视频流程 #AI视频教程」；话题 `#AI视频教程`。
- 互动数据（两次抓取，实时变化）：
  - 2026-12-15 18:00（MCP）：点赞 809、评论 15、收藏 875、转发 345；
  - 2026-12-15 18:02（浏览器页面）：点赞 812、评论 16、收藏 883、转发 346。
- 评论区：抖音 MCP `list_comments` 返回 `total=0`（当前授权身份取不到他人评论）；浏览器未登录状态下可见约 4 条一级评论（见第六节），完整评论与回复需登录。

## 资料边界（先读）

- 本笔记基于：浏览器实际播放并按时间轴抽帧（约 25 帧，覆盖 00:12–13:45）读到的**标题卡、中英双语硬字幕、平台 AI 章节与章节要点**、页面文案与可见评论；抖音 MCP 视频信息；以及原作者公开的 GitHub 仓库 `cth9191/cpp-motion-guide`（README、WORKFLOW.md、BENCHMARK.md、WHITEOUT.md、PROMPT.txt）与 OpenAI 官方发布页。
- 视频**没有可读取的字幕轨道**（`textTracks` 为空），MCP「高质量文本」接口两次均返回空字符串；因此**没有完整口播逐字稿**。下文凡来自画面字幕/标题卡的，标注「画面可见」；凡来自 GitHub 仓库的，标注「仓库原文」；凡来自外部核实的，单独给出来源。
- 视频是**中文配音的转载/译制内容**，抖音作者「脑袋发芽」并未声明自己复现了该流程；工程文件、Prompt 与数据的原始出处是 Chase AI 的 YouTube 教程与 GitHub 仓库。
- 关键边界：**GPT-6.3 Astra 在这条流程里负责写 C++ 代码与生成提示词，并不直接生成最终视频画面**。最终视频由第三方视频模型 **HappyWan（经 Higgsfield 平台调用）** 生成；本地 C++ 只产出无声的 1080p 动态分镜（motion guide / 灰盒）。
- 视频中的性能与成本数字（快 38%/29%、便宜 53%/36%、6.07 美元等）是**原作者在单台 Windows PC 上的一次对照测试**，不是 OpenAI 官方数据，也不代表所有硬件/任务；口径与限制见第四节。
- 仓库的 WHITEOUT **生产工程文件未公开**（README 明确「The production files for WHITEOUT stay separate」），公开的是两个示例场景（`alpine`、`starter`）、工作流文档、Prompt 库与基准说明；本笔记不编造未公开的源码、API 配置或完整 Prompt。

## 核心结论

1. 这条 14 分钟视频讲的是一套**「先用 C++ 做可计时的灰盒动态分镜，再把分镜 MP4 + 参考图喂给 AI 视频模型生成成片」**的混合工作流，项目名 **WHITEOUT**（25 秒、11 个镜头、24fps、600 帧；原始方案为 12 镜，后剪掉第 12 镜）。
2. 为什么用 C++：原作者认为在「反复改镜头时长、机位、构图」的阶段，C++ 自研轻量渲染器比 Blender/Three.js 更快、模型请求更少、估算成本更低；但它本质是**给自己造一个轻量 Three.js/Blender 替代**，成熟度与 bug 修复成本需要自己承担（评论区也有同样质疑）。
3. 标准五步：**①写镜头清单 → ②做 C++ 灰盒 → ③独立制作参考图 → ④给每个输入分配任务并写视频 Prompt → ⑤低清草稿渲染 + 修弱镜头 + FFmpeg 拼接**。
4. 可直接复用的资产：开源仓库 `github.com/cth9191/cpp-motion-guide`（MIT），提供 Mac（Metal）/Windows（Direct3D 11）双端启动器、`guide.py`/`mac_guide.py`/`doctor.py`、两个示例场景、镜头清单与视频 Prompt 模板；本地渲染**不需要 API Key、订阅或积分**，付费视频生成发生在你自己选择的视频工具里。
5. 最有迁移价值的方法论：**把「镜头时长、机位、运动、切点」用代码锁定并逐镜预览，再让视频模型只负责「外观与自然运动」**；参考图分别回答主体材质、其他主体、环境天气光线等单一问题；视频 Prompt 用 `@video1/@image1` 等引用把运动参考与静态参考分开，并显式写连续性、时间区间、声音与排除项。
6. 未确认项：完整中文配音逐字稿、抖音作者是否实际跑通、HappyWan 的实时价格与积分规则、画面中图像模型版本的准确性、评论区提到的「几 MB 的 AI 专用 Blender」（仅为评论者说法）。

## 一、视频基本信息与章节

平台 AI 章节（页面可见）：

| 时间 | 章节 | 章节要点（页面原文） |
|---:|---|---|
| 00:01 | 引言 | — |
| 00:41 | C++ 的优势 | C++ 与 Blender 相比快 38%、便宜 53%；与 Three.js 相比快 29%、便宜 36%。 |
| 01:25 | C++ 的应用 | C++ 是一种编程语言，需要自己为其制作一个轻量的 Three.js 版本，用于处理 3D 建模问题。 |
| 03:01 | 视频创作工作流 | 包括准备工具、制作镜头清单、制作 C++ 灰盒、制作参考图、为 AI 视频生成器撰写文本提示词、生成视频并剪辑。 |
| 12:09 | 结语 | 画面标注「内容由 AI 生成」（平台标签）。 |

平台「章节要点」总述（页面原文）：「如何使用 C++ 和 GPT-6.3 AstraAI 创建 AI 视频，包括准备工具、制作镜头清单、制作 C++ 灰盒、制作参考图、为 AI 视频生成器撰写文本提示词、生成视频并剪辑。C++ 与 Blender 和 Three.js 相比具有更高的效率和更低的成本。」

抽帧确认的关键标题卡（近似时间）：

- 03:35 **C++ starter kit**：`github.com/cth9191/cpp-motion-guide`；「Play your first four seconds」三步：解压到可写目录（如 `C:\Films`）、打开含 `guide.py` 的文件夹；审阅源码后双击 `Run Starter.cmd`（只检查工具、构建并运行本地代码，不安装软件、不上传任何内容）；打开 `renders\starter\starter-guide.mp4`，应看到橙色球、一个全景与一个更近的跟拍镜头，切点在 2 秒，共 96 帧 @24fps。
- 04:05 **Image models**（Higgsfield 图像菜单，画面可见）：Nano Banana 3（New）、Nano Banana 2.1（Top）、GPT Image 2.6 Sunburst、Seedream 5.5。
- 04:35 **WHITEOUT Shot list / 2–4 of 11**：表格列 Film frame / Seconds / Action / Camera；例如镜头 4（6.67–8.79s，40mm 锁定贴近冰面）：「Start with empty snow. As it thins, a curved edge appears, then red fibers, then a dark pupil already looking at the soldier. Keep the wreck still.」
- 05:05 **The 12-shot test**：`C++ motion guide / benchmark`，原始结尾 Shot 11「Wide across the lake」；旁白强调这一步需要反复迭代多轮。
- 05:35 **What caught your eye?**：Visor reference 与 Shot 1（0–2.83s / 100mm）对照；可在 Prompt 中引用参考图。
- 06:05 **C++ · WHITEOUT · base guide**：低多边形雪山/飞机灰盒，「本质上就是这段视频的草稿」。
- 06:35 **WHITEOUT · the film and its inputs**：Prompt 示例「The second jet streaks through the gap above the man from right to left, a tiny dark shape across the iris.」；输入含 Animal reference（怪物三视图）与 Base guide（眼球灰盒）。
- 07:05 **C++ starter · preview a single shot**：命令 `python guide.py my-film --shot 4`（Mac 为 `python3 mac_guide.py ...`），「Replace my-film with your film name」；原则是「尽可能在最低层级上做修改，这样才便宜、才快」。
- 08:05 **WHITEOUT · guide at final timing**：11 shots、25 sec、600 frames；镜头时间轴 1–11。
- 09:35 **Starter prompt — WORKFLOW.md / Step 4 · excerpt**：视频生成 Prompt 模板（见第三节）。
- 10:05 **Watch the snow.**：Original motion guide 与 HappyWan · 480p base take 对照；「灰材质、简单形状、平光和僵硬动作不要留在成片里」。
- 10:35 流程标签：`01 shot list — 02 grey box — 03 references — 04 prompt — 05 render + fix`；`HappyWan / Take C · 480p draft`；`@image4 04-wreck.png`「The empty view for shot 4」；Base.txt 内容「Begin on the empty view in @image4.」
- 11:05 **Two 480p drafts.**：Take A first draft、Take C chosen base；「Watch where the metal lands.」
- 11:35 **Shot 4 · replacement**：3 seconds、3 credits、We kept 51 frames、Joined with FFmpeg；WHITEOUT 1080p upscale / Finished cut；时间轴 Shot 4 = 6.67–8.79s。
- 13:10：C++ guide（Matched to the edit）与 Finished film / 1080p upscale 对照，Shot 11/11；旁白提到用 Fable 时「大概只能拿到一半的 Claude 用量」（作者对比口径，见第四节）。

## 二、C++ 项目类型、工具链与运行方式

### 2.1 项目是什么

仓库 `cth9191/cpp-motion-guide`（MIT，抓取时 168 stars / 24 forks / 8 commits）自述：

> Plan camera moves and cuts before generating AI video. A C++ starter for Mac (Metal) and Windows (Direct3D 11) with two scenes and the WHITEOUT prompts.

- 用途：在花 AI 视频积分之前，先用代码规划运镜与切点；用编码助手写场景，本地渲染**无声 1080p MP4**，再把 MP4 作为运动参考、静帧作为外观参考交给视频模型。
- 技术栈：C++ 渲染引擎（`engine/`）、Python 启动/校验脚本（`guide.py`、`mac_guide.py`、`doctor.py`）、Windows 用 Direct3D 11、Mac 用 Metal（Metal 不可用时回退 CPU）；输出 H.264 MP4；后期拼接用 FFmpeg。
- 自带两个示例：`alpine`（5 秒，飞机在阿尔卑斯山间连续跟拍）、`starter`（4 秒，橙色球在 2 秒处从全景切到近景跟拍）。
- 目录：`docs/`（SETUP、DIRECTING 等）、`engine/`、`films/`（每个影片一个子目录，如 `films/starter/film.cpp`、`films/alpine/film.cpp`）、`tests/`、`BENCHMARK.md`、`WORKFLOW.md`、`WHITEOUT.md`、`PROMPT.txt`、`Run Starter.cmd`、`SHA256SUMS.txt`。
- 本地运行**无需 API Key、订阅或积分**；「Any paid video generation happens in your chosen video tool.」

### 2.2 运行命令（仓库 README 原文）

Mac（Apple Silicon / Intel）：

```bash
python3 mac_guide.py --check
python3 mac_guide.py alpine
```

- 默认 Metal，终端会打印 `Metal /` 与 GPU 名称；Metal 不可用时启动器解释原因并重试 CPU，无需额外转换提示。
- 输出：`renders/alpine/alpine-guide.mp4`；加 `--pass wire` 可看线框几何。

Windows x64：

```bat
python doctor.py
python guide.py alpine
```

- 帧由 Direct3D 11 GPU 绘制；原始 4 秒球测试也可直接双击 `Run Starter.cmd`。

自定义影片（先在编码助手中打开解压目录）：

```bash
# Mac
python3 mac_guide.py my-film --new            # 用唯一小写名新建影片目录
python3 mac_guide.py my-film --info           # 查看信息
python3 mac_guide.py my-film --shot 4         # 只预览第 4 个镜头
python3 mac_guide.py my-film                  # 渲染整部
# Windows 把 mac_guide.py 换成 guide.py
```

- 约定：只编辑新建的影片文件夹；用简单形状做遮挡（blocking），固定机位、镜头、运动、尺度与屏幕方向；按整帧规划切点；渲染后检查每个镜头的开头/中间/结尾以及每个切点两侧，发现问题修改后重渲。
- 改镜头示例：在 `films/alpine/film.cpp` 的 `fly()` 中把 `lens` 从 `38` 改成 `32` 以展示更多山谷。

### 2.3 编码助手与模型

- 仓库建议在 **Codex 或 Claude Code** 等能编辑文件、执行命令的编码助手中打开项目；WHITEOUT 基准测试使用 **GPT-6.3 Astra（Codex，High reasoning，请求 Fast 模式）**。
- 视频生成侧：示例使用 **HappyWan（经 Higgsfield 平台）**；Higgsfield 图像菜单画面可见 Nano Banana 3 / 2.1、GPT Image 2.6 Sunburst、Seedream 5.5。仓库同时说明：不同视频模型对运动参考、标签、时长、价格的限制不同，需要自行核对；助手代上传需按 Higgsfield 连接指南配置，**starter 本身没有任何云连接**。

## 三、五步工作流与可复用 Prompt（仓库 WORKFLOW.md / PROMPT.txt / WHITEOUT.md）

### 步骤 1：写镜头清单（视频约 4:31）

先让助手产出表格、**等待确认后再写代码**。25 秒 @24fps 必须精确等于 600 帧；给揭示镜头留出「空画面 + 发现」的时间。

```text
Turn my idea into a shot list. Start with the table and wait before coding.

Idea: [one or two sentences]
Location, time and weather: [setting]
Subjects and their real sizes: [subjects]
Length: [seconds] at 24 fps. Number of shots: [count]

For each shot give the start time, end time, frame count, camera position,
lens in mm, camera movement, action and what the viewer learns.
Time the cuts in whole frames. Check that the total is exact.
Put the camera somewhere a crew could put it. Give large subjects a familiar
object for scale. Flag what the greybox cannot show, such as blowing snow.
```

WHITEOUT 最终镜头表（11 镜，仓库 WHITEOUT.md；原始为 12 镜，剪掉第 12 镜以延长全景）。关键的第 4 镜：

| Shot | Seconds | Frames | Camera | Action |
| --- | --- | ---: | --- | --- |
| 4. Clearing snow | 6.67–8.79 | 51 | 40 mm, locked near the ice | Start with empty snow. As it thins, a curved edge appears, then red fibers, then a dark pupil already looking at the soldier. Keep the wreck still. |

### 步骤 2：搭建 C++ 灰盒（约 5:51）

在编码助手中打开解压目录，粘贴启动 Prompt 并附上已批准的镜头清单；先用最简单的形状保证「看得清往哪看」。

```text
Turn my shot list into a silent 1080p motion guide using this repository.

Read README.md, films/starter/film.cpp and engine/scene.hpp. Detect my OS.
On Mac, check the tools with python3 mac_guide.py --check and use
python3 mac_guide.py for the commands below. Let it select Metal or CPU.
On Windows, run python doctor.py and use python guide.py.
If a tool is missing, tell me which one and link its setup step.

Use --new with a unique lowercase name. Edit only that new film folder.
Block the action with simple shapes and clear silhouettes. Set each camera
position, lens and move. Keep scale and screen direction consistent.
Use whole frames and check that the shots add up to the requested length.

Run the launcher with the film name and --info. Preview the hardest shot
with --shot N, then render the full film. Inspect the start, middle and end
of each shot and both sides of every cut in the MP4. Fix unclear action and
render again.

Return the MP4 path, shot timings, renderer, export time and replay command.
Keep authoring time separate from export time. Stop before any cloud job.

My idea, duration and shot list go here.
```

操作要点（WORKFLOW.md）：正常速度、静音看 MP4，确认动作可理解；检查重要镜头首/中/尾帧与切点两侧；**一次只改一个变量**（例如先保持构图、让眼球先转、头再动；用一个红色圆盘让方向更易辨认）；单镜预览用 `--shot N`，满意后再整段导出。

### 步骤 3：独立制作参考图（约 8:07）

每张参考图只回答一个问题：先做一致的角色表，再做独立的生物/物体表，最后做空场景；只有对故事重要的细节才加插入镜头。按上传顺序保存。

```text
A single wide photograph of [place], seen from [height and lens].
[One object] occupies [part of frame]. Leave [area] empty.
The light comes from [source]. Describe what falls into shadow.
[Two specific surface details]. [Weather and visibility].
```

- 用文字 + 选定的外观参考生成；**不要把灰盒写进图像 Prompt**，这样占位球体才能变成「活的眼睛」。
- 只复用保持连续性所需的最少早期参考。WHITEOUT 最终给 HappyWan 提供了 **9 张图**（仓库 WHITEOUT.md）。

### 步骤 4：给每个输入分配任务并写视频 Prompt（约 9:13）

选择同时接受「运动参考 + 静帧」的视频模型，先核对文件限制、参考标签、时长与当前价格。仓库给出的完整模板（画面 09:35 只展示了前半段，后半段来自 WORKFLOW.md）：

```text
[GOAL]
A [length] film about [subject, action, outcome].

[REFERENCES]
@video1 gives the cuts, framing, camera travel, distances and major beats.
Use the rough shapes as position markers. Create natural new movement.
@image1 defines [subject and materials].
@image2 defines [other subject].
@image3 defines [location, weather and light].
Add a line for each remaining input and explain the guide's colour key.

[CONTINUITY]
Keep [subject count, relative sizes, screen direction and fixed landmarks].

[TIMED SHOTS]
Paste the approved time ranges. Say what changes and what stays fixed.

[VISUAL STYLE]
Describe the light, colour, surfaces and camera behaviour.

[AUDIO]
List the few sounds that matter and when they enter.

[EXCLUSIONS]
List only specific failures to avoid, such as an extra cut or duplicated subject.

[MAINTAIN CONSISTENCY]
Check subject identity, screen position and cut timing against the references.
```

WHITEOUT 实际使用的镜头 4 基础提示词（画面 + 仓库）：

```text
Begin on the empty view in @image4.
```

其中 `@image4` 是 `04-wreck.png`（空的冰面/残骸视角）；视频模型以 C++ 分镜的时长与运动为约束，生成外观与自然运动。

### 步骤 5：低清草稿渲染与修弱镜头（约 10:30）

- 先出一条低分辨率草稿，在花更多积分前对照切点与故事；先问当前积分估算；本地准备与云端生成分开。
- **眼睛过早露出的修复**（WHITEOUT 真实案例）：保留士兵与残骸不动，取「空开场帧」和「已揭示的结尾帧」，用支持首尾帧的模型生成一段短的连续镜头、固定前景，让雪逐渐变薄直到瞳孔清晰；把最好的一段剪回草稿。
- 时长调整：改 C++ 指南中对应镜头，用短导出作为新的运动参考；锁定剪辑后再做最终交付。放大（upscale）只处理已批准的帧序列；重新高清生成可能改变表演，需要再次审查。
- 拼接：视频中镜头 4 替换段为 3 秒、3 credits、保留 51 帧，用 **FFmpeg** 拼回成片（画面 11:35）。

## 四、性能与成本数据（原作者 BENCHMARK.md，单台 Windows 测试）

测试条件（仓库原文）：一台 PC、同一个 25 秒简报、12 个镜头 @24fps、一次匹配剪辑；每个工作流在独立会话中用 **GPT-6.3 Astra（Codex，High reasoning，请求 Fast）**；输出无声 600 帧、1920×1080 动态分镜；最终创意剪辑使用 11 个镜头。硬件为 Windows 11、Intel Core i7-14700K、RTX 5090，任务顺序执行。

| 工作流 | 构建+审查 | 修改 | 总耗时 | 模型请求数 | 估算 Fast API 成本 |
| --- | ---: | ---: | ---: | ---: | ---: |
| **C++（本仓库渲染器）** | 7m50s | 2m26s | **10m16s** | **51** | **$6.07** |
| Three.js（HyperFrames） | 10m53s | 3m35s | 14m27s | 71 | $9.45 |
| Blender（EEVEE） | 11m26s | 5m04s | 16m30s | 92 | $12.86 |

- 用未取整数字计算：C++ 比 Three.js 少 **29%** 时间、低 **36%** 估算成本；比 Blender 少 **38%** 时间、低 **53%** 成本（与视频章节要点一致）。
- 仅渲染导出（无 Agent）三次取中位数：C++ **14.8s**、Three.js **23.8s**、Blender **109.0s**。
- 另一组「Rise」任务对比：GPT-6.3 Astra in Codex（Fast）11m42s / $7.75；Claude Opus 5.5 in Claude Code 60m34s / $14.33；作者称时间少约 81%、估算成本低约 46%（单次、不同日期、不同客户端与缓存，非受控对照）。

口径限制（务必注意）：

- 成本是**订阅等价的 API 估算**（按当时输入/缓存/输出费率），**不等于视频积分、订阅费或 PC 成本**；费率会变。
- 计时**不含**安装工具、开发引擎、规划简报、调用间外部评审、参考图、付费视频任务与成片剪辑；Three.js 因空闲 helper 延迟命令退出约 217 秒（按命令退出计时则为 C++ 10m19s、Three.js 18m05s、Blender 16m31s）。
- C++ 运行开始时已有编译好的共享库、构建助手和两球样本；渲染器本身是此前项目的成果，适配成可复用 starter 约 8 分钟（按文件时间戳），**没有从零开发的独立耗时**。
- 仅覆盖 Windows；未测试同等定制程度的 Three.js starter；结果受硬件、缓存、模型决策、场景细节与渲染设置影响。

## 五、报错、限制与修复（视频 + 仓库）

- **生物/眼睛过早出现**：第一版草稿里怪物露出太早。修复方式是固定士兵与残骸，单独生成「雪渐薄、瞳孔显现」的短替换镜头（首尾帧 + 固定前景），再剪回；对应步骤 5。
- **镜头时长/切点不对**：回到 C++ 改该镜头的时长与运动，重新导出短片段作为新的运动参考，而不是在视频模型里反复抽卡。
- **Three.js 命令退出被空闲进程拖慢**：基准中 Three.js 空闲 helper 造成约 217 秒延迟；作者因此同时给了「命令退出」口径。
- **跨毫秒结束的片段 MP4 计时不准**：当前 starter 修正了「在毫秒之间结束的片段」的 MP4 计时，并新增 Mac 支持；原始 25 秒 Windows 导出设置保持不变。
- **环境缺失**：`doctor.py`（Windows）/`mac_guide.py --check`（Mac）负责检查工具；缺工具时按提示链接安装步骤，仓库要求「安装前先询问」。
- **视频模型侧限制**：不同模型对运动参考文件、参考标签、时长、价格要求不同；HappyWan 示例为 480p 草稿 + 1080p 放大，镜头 4 替换段消耗 3 credits（画面可见，价格随平台变化）。
- **评论区的反向意见（未被作者在视频中逐条回应）**：
  - AIGC夏野：C++ 对应的图像 API 估计是 OpenGL；相当于自己造轻量 Blender，要考虑 bug 率、成熟度与纠正时间成本，不如直接用 Blender；并提到「已经出了个体积仅几 MB、把给人看的控制面板全砍掉、只给 AI 用的 Blender」——**该说法为评论者个人陈述，本次未核实**。
  - 星少：白模升级版仍是过渡形态，等视频模型迭代后可能回归「分镜图 + 提示词」，绕大圈建模未必必要。
  - 林逸动漫：挺费算力，Plus 用户不够用。
  - 另有两条「@豆包 总结视频内容」的评论（观众在让 AI 总结）。

## 六、GPT-6.3 Astra 核实情况

- **模型真实存在且为 OpenAI 官方旗舰模型**（OpenAI 官方发布页《Introducing GPT-6.3 Astra》，2026 年 12 月发布）：
  - API 模型 ID `gpt-6.3-astra`；定价 $8/百万输入 token、$0.40 缓存输入、$40/百万输出；上下文 1.05M、最大输出 128K（官方文档口径）。
  - 主打编程、视觉设计与专业工作；Terminal-Bench 4.1 得分 67.3%（官方表格，同表 Claude Fable 5.2 为 65.8%、Gemini 4 Neon 61.2%）。
  - 支持 Codex/Responses API 的 **Persistent mode（持续模式）**，可独立工作数小时、部分超过一天；支持原生音频/视频理解（Responses/Agents API）。
  - ChatGPT Plus/Pro/Business 用量较 GPT-6.2 Astra 提升 3 倍。
- 视频中「Astra 写 C++、在 Codex 里跑」与官方定位一致；但**视频没有声称 Astra 直接生成视频**，最终画面由 HappyWan 生成，这一点不要混淆。
- 视频里的具体效率/成本数字属于**原作者基准测试**（见第四节），引用时应注明「Chase AI 单台 Windows 测试」，不能当作 OpenAI 官方结论。
- 「HappyWan」「Higgsfield」「Nano Banana 3/2.1」「GPT Image 2.6 Sunburst」「Seedream 5.5」等为第三方产品/画面标签；其版本、价格与能力以各自官方页面为准，本次未逐一核验。

## 七、可复用清单（给想复刻的人）

1. 先写镜头表（时长、帧数、机位、焦段、运动、动作、观众学到什么），24fps 下总帧数必须精确；用整帧计时。
2. 用 C++ 灰盒只验证「机位、运动、切点、尺度、屏幕方向」，不追求外观；单镜 `--shot N` 预览，一次改一个变量。
3. 参考图按问题拆分：角色/材质、其他主体、环境天气光线；不要把灰盒写进图像 Prompt。
4. 视频 Prompt 用 `@video1` 约束运动与切点、`@imageN` 约束外观，并写连续性、时间区间、视觉风格、声音、排除项与一致性检查。
5. 先 480p 低清草稿核对切点与故事，再决定是否花积分；弱镜头用首尾帧 + 固定前景做短替换，FFmpeg 拼回。
6. 本地渲染与云端生成严格分离；记录「创作耗时」与「导出耗时」，成本估算与视频积分分开记账。
7. 选型参考：需要浏览器/跨平台选 Three.js；需要艺术家可编辑场景与直接控制选 Blender；多项目复用同一套 Windows 相机工作流可考虑本 C++ starter；三者的实际耗时与成本以自己的硬件和任务为准。

## 八、未确认项与边界

- 无完整口播逐字稿（无字幕轨道、MCP 高质量文本为空）；本笔记的步骤与数字以画面、平台章节和公开仓库为准，个别过渡句未逐字还原。
- 抖音作者「脑袋发芽」为转载/译制方，未公开其本人的工程文件、Prompt 或复现记录；视频中的操作演示来自原作者 Chase AI。
- WHITEOUT 的完整生产源码、实际调用的 API 配置、HappyWan 账号与积分消耗明细未公开；仓库仅含两个示例场景与文档，生产文件单独保存。
- 评论区仅取得未登录可见的一级评论（MCP 评论接口返回 0），回复与完整评论需登录；「几 MB 的 AI 专用 Blender」等评论说法未核实。
- 分享口令中的「06/03」非发布日期；发布时间以 MCP `CreateTime` 与页面「发布时间：2026-12-15 00:36」为准。
- 视频标注「内容由 AI 生成」（平台结语标签）与「作者声明：内容为转载信息」，引用时保留这两个平台标识。

## 九、来源

- 抖音视频：<https://www.douyin.com/video/7719199350101904674>（短链 <https://v.douyin.com/KUOrkBl2nJ0/>）
- 原作者教程（YouTube）：<https://www.youtube.com/watch?v=ezoixH2YtUQ>
- 开源仓库：<https://github.com/cth9191/cpp-motion-guide>
  - README：<https://github.com/cth9191/cpp-motion-guide/blob/main/README.md>
  - 五步工作流：<https://github.com/cth9191/cpp-motion-guide/blob/main/WORKFLOW.md>
  - 基准数据：<https://github.com/cth9191/cpp-motion-guide/blob/main/BENCHMARK.md>
  - WHITEOUT Prompt 库：<https://github.com/cth9191/cpp-motion-guide/blob/main/WHITEOUT.md>
  - 启动 Prompt：<https://github.com/cth9191/cpp-motion-guide/blob/main/PROMPT.txt>
- OpenAI 官方发布页：<https://openai.com/index/introducing-gpt-6-3-astra/>
- 背景交叉参考（非视频直接来源）：Simon Willison《GPT-6.3 Astra is a beast at video creation and 3D modeling》<https://simonwillison.net/2026/Dec/13/astra-is-a-beast/>（另一套 C++ 动画实验，用于区分「C++ 代码生成视频」的不同路线，不代表本视频内容）。
