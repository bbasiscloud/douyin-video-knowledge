# 网页版 Nanite：WebGPU 虚拟几何体引擎 webgpu-virtual-mesh 拆解（浏览器上亿三角实时渲染）

- 作者：RepinSky（抖音唯一标识 RepinSKY；签名：《游戏工程侦探》｜Unity 开发者｜独立游戏 / 3D 渲染 / 仿真 / Blender / ThreeJS / WebGPU / 3DGS）
- 用户分享短链：https://v.douyin.com/puPP4Bko3Vw/
- 视频页：https://www.iesdouyin.com/share/video/7719085040931573018/
- 视频 ID：7719085040931573018
- 分类：实时渲染 / WebGPU / 虚拟几何体（Virtualized Geometry）/ Nanite 思路移植 / 开源项目拆解
- 风格标签：技术科普、开源项目核实、架构拆解、性能口径辨析、边界提醒
- 关联话题：#WebGPU #Nanite #网页3D #游戏开发 #图形学 #实时渲染 #独立游戏 #前端图形
- 发布时间：2026-12-14 17:12:25（UTC+8；接口 CreateTime=1797239545 秒，本地时区转换所得）
- 解析日期：2026-12-17
- 互动数据（接口返回时点）：点赞 534、收藏 662、分享 156；评论计数元数据为 3，但一级评论列表接口返回空数组（has_more=0），正文评论未能取得，属接口可见性限制，不代表评论数为 0。

## 口播文案（高质量文本提取，未删减）

> 已开源。
> 兄弟们，网页也实现虚拟几何体了。就在前几天，开发者 Eric 开源了 webgpu-virtual-mesh，直接把类似虚幻 Nanite 的虚拟几何技术搬到浏览器，单个峡谷场景就能塞进超过 1 亿三角形，五个世界加起来 2.5 亿。但显存只用三五十兆，稳态帧率直接飙到七八百。
> 它靠微集群 DAG 和静态文件流式加载，只下载相机看得见的那部分几何，画质几乎和完整模型没区别，而且完全零服务器，纯 CDN 就能跑，还是 Apache 开源的。这波真是把网页 3D 的天花板给掀翻了，以后在浏览器里跑超高细节开放世界可能真不是梦。
> 客观来讲，它是网页端很亮眼的开源方案，但跑分是高端硬件结果，上亿三角式场景总容量，不是每帧都在渲染这么多。它只是几何流式演示，并非完整游戏引擎，技术值得研究，但网页端想对标原生 AAA 还有很长的路。
> 关注游戏工程侦探，下期继续拆。

## 结构骨架

- **开场钩子**：“已开源”——先抛结论，再用“网页也实现虚拟几何体了”对标玩家熟悉的虚幻 Nanite。
- **规模与性能卖点**：单场景 >1 亿三角、五世界合计约 2.5 亿；显存三五十兆；稳态帧率七八百。
- **机制一句话**：微集群 DAG + 静态文件流式加载；只下载相机可见几何；画质接近完整模型；零服务器、纯 CDN；Apache 开源。
- **展望**：浏览器跑超高细节开放世界“可能不是梦”。
- **客观边界（作者自述）**：跑分基于高端硬件；总三角形 ≠ 每帧渲染量；只是几何流式演示，不是成品游戏引擎；网页对标原生 AAA 仍有长路。
- **结尾引导**：关注账号，下期继续拆解。

## 核实到的开源项目（公开可访问事实）

| 项目 | 信息 |
|---|---|
| 仓库 | https://github.com/ericflo/webgpu-virtual-mesh |
| 仓库自述（GitHub Description） | Zero-server virtualized micro-LOD geometry engine for WebGPU — 100M+ triangles over static HTTP/2 Range requests |
| 在线 Demo | https://webgpu-virtual-mesh.neuralcolumn.com/ |
| 23 分钟讲解影片 | https://webgpu-virtual-mesh-explainer.neuralcolumn.com/ |
| 54 轮迭代研究报告（交互图表） | https://webgpu-virtual-mesh.neuralcolumn.com/report/ |
| 许可证 | Apache License 2.0（仓库根目录 LICENSE 已核实为 Apache-2.0 文本）；第三方摄影测量网格、贴图与博物馆激光扫描模型保留各自 CC0 / Public Domain 条款 |
| 仓库内深度文档 | ARCHITECTURE.md（集群 DAG 证明、VMZ8/VGS1/WMT1/WTX1 二进制格式、硬件可见性缓冲、共享 GPU 页池）、NORTH_STAR.md、EXPERIMENTS.md |
| 开发者身份 | 视频称“开发者 Eric”；GitHub 登录名为 `ericflo`。其完整姓名、所属公司等未在仓库 README 中披露，本笔记不做推断。 |

> 说明：GitHub REST API 在本次运行中触发限流（rate limit exceeded），仓库 star 数、创建时间、首次提交时间等元数据未能取得；上述链接与许可证均通过 raw 文件与页面内容核实。

## Nanite 概念与本项目的对应关系

虚幻引擎 Nanite 是 UE5 的虚拟几何体系统；本项目把同类思路迁移到浏览器 WebGPU 环境。下表对应关系来自仓库 README 的架构描述，不等同于两者实现细节完全一致。

| Nanite 概念 | webgpu-virtual-mesh 对应实现（README 口径） |
|---|---|
| Meshlet（网格簇，小三角分组） | Watertight micro-cluster DAG，每个簇约 128 个三角形（~128 tris/cluster）；离线构建为连贯的微簇层次 DAG |
| 层次 LOD（簇级多级细节） | 微簇 DAG 多级表示；每帧由计算管线按屏幕空间误差阈值（Demo 可调，默认 1.00 px）选择误差低于一像素的最粗版本 |
| 视锥/遮挡/背面剔除 | Demo 诊断面板可见：视锥剔除（Compute）、法向锥背面剔除（Normal-Cone Backface Culling）、两阶段 Hi-Z 遮挡剔除（Two-Phase Hi-Z Occlusion Culling）；着色器 `vis_tri_cull.wgsl` 在光栅化前做实例/簇/逐三角形压缩 |
| 流式加载 / 按需载入几何 | 只把当前相机像素所需簇流入有界 GPU  arena；静态文件经 HTTP/2 Range（206 Partial Content）按需请求，无后端服务 |
| 硬件光栅化之外的补充处理 | 本项目公开管线为 WebGPU 计算 + 硬件可见性缓冲（Visibility Buffer）；未在 README 中描述 Nanite 式软件光栅化兜底 |
| 场景规模口径 | 仓库标题指标：单世界 107.48M 三角；5 个世界合计 253.2M 三角 |

## 技术栈（README 与目录结构核实）

### 运行时（浏览器端）

- **图形 API**：100% WebGPU 1.0 Core；计算管线 + 硬件可见性缓冲管线（`r32uint` VisBuffer + 8×8 tile 延迟材质解析），存储缓冲不超过 8 个。
- **着色语言**：WGSL（可见性缓冲、三角形剔除、LDS Hi-Z、XeGTAO、体积效果、后处理等着色器位于 `src/engine/shaders/`）。
- **引擎语言**：TypeScript；`src/engine/` 为与 Demo / 世界场景解耦的通用库（0 处依赖 `src/world/` 或 `src/demo/`），可被任意 WebGPU 应用引入。
- **并发与解码**：12 个 Web Worker；rANS4 + VMZ8 解码；RTT 间隙桥接与 RAM 间隙页缓存。
- **GPU 内存管理**：4 KB 粒度共享 GPU arena；2-bit Ghost-Bypass DAG；零 GC 的 O(1) LRU 淘汰；Demo 面板可见 “GPU Resident Pool Budget 32 MB” 一类驻留预算设置。

### 离线工具链（不在浏览器内运行）

- `tools/vgm-builder/`：C++20 + OpenMP 集群 DAG 编译器（FEM L² 投影、VMZ8 编码器）。
- `tools/pack-static.mjs` 等 Node 打包脚本：3D-Hilbert 曲线排序，输出 VGS1 几何切片、WMT1 世界元数据、WTX1 AVIF 4:4:4 PBR 贴图。
- Python 贴图压缩（Pillow + pillow-avif-plugin）。
- `tools/static-server.mjs`：本地纯静态 + Range 206 开发/基准服务器；`tools/deploy-static.mjs`：增量 SHA-256 静态部署。

### 本项目未使用的技术（避免望文生义）

- 仓库 README **未出现 Three.js 依赖**；它不是 Three.js 插件或封装。
- 运行时为 **WebGPU**，不依赖 WebGL；README 未提供 WebGL 回退管线。
- 项目自身管线不含路径追踪（path tracing）；网络讨论中提到的“神经 meshlet / 路径追踪”属于其他作者项目，与本仓库无关。

## 三角形数量口径（总容量 ≠ 每帧渲染量）

| 口径 | README 数值 | 说明 |
|---|---|---|
| 单世界总三角（峡谷：Sanctum of the Sun Canyon） | 107.48M（1.0748 亿） | 场景离线打包后的有效三角形总量，属容量口径 |
| 5 世界合计 | 253.2M（约 2.53 亿） | 五个生物群系世界的总容量之和 |
| 其他世界规模 | 峡湾 34.88M；雨林寺院 44.00M；群岛 25.50M；高山教堂 41.37M | 数据来自 README “Five Worlds” 章节 |
| 每帧实际渲染三角（Studio 基准） | 平均活跃三角 15.23%（特写 6.6%、掠射 7.7%） | 即每帧只绘制总容量的一小部分；总三角形数不能当作单帧 GPU 负载 |
| 对照参考 | 截图对照：虚拟化版本以 6.6% 三角达到 0.9921 SSIM、1/6 视角位级一致 | 画质评估对象为完整 LOD-0 参考模型 |

> 视频“单个峡谷场景塞进超过 1 亿三角形、五个世界加起来 2.5 亿”与 README 的 107.48M / 253.2M 基本吻合；但“上亿三角”是场景总容量，不能表述为每帧向 GPU 提交上亿三角形。

## 显存、网络与性能指标（README 基准口径）

### 内存与带宽

- GPU arena 预算区间：**36–56 MB**（对比未压缩约 3.6 GB）；Studio 实测驻留 VRAM 8.31 MB；三世界飞行在线 wire（网络传输量）60.67 MB。
- 注意区分三个概念：**GPU 驻留显存（resident VRAM）**、**网络传输字节（wire bytes）**、**磁盘静态包体积（hosted pack，如峡谷 28.94 MB VGS1+meta）**；视频“显存只用三五十兆”对应的是 arena 预算量级，不代表网络下载量或磁盘包体积同为该数字。

### 帧率与帧时间（基准硬件）

- 稳态 GPU：**787.2 FPS（1.270 ms）**；三世界主动飞行：**609.8 GPU-FPS**。
- 主线程 CPU：p50 0.97 ms / p95 1.70 ms / Max 5.3 ms；rAF 卡顿（>40 ms / >60 ms）0 / 0。
- 各世界单次 GPU 帧时间约 0.92–1.71 ms（按 README 分世界记录）。
- **基准硬件**：AMD Radeon 8060S（RDNA 3.5，Vulkan RADV，Linux）。帧率是该高端硬件 + 基准 harness 下的结果；README 未给出最低可玩 GPU 档位，也未提供移动端/核显实测帧率。

### 画质与可靠性指标（README 基准）

- SSIM 0.9921（对比完整 LOD-0）；有限视角平均 PSNR 39.80 dB；汇总 PSNR 37.65 dB；6 个稳态视角裂纹像素 0。
- 6 套流式场景（S1–S6）：0 次丢帧、1.00× 冗余；贴图采用 AVIF 4:4:4，体积较 JPEG 方案 -51.2%，在线 WAN 加载快约 7.7×（2.75 s）。

## 浏览器与运行条件

- **浏览器**：Demo 横幅标注 Chrome、Edge 或任意支持 WebGPU 的桌面/移动浏览器；前置条件列出“一个启用 WebGPU 的浏览器”。
- **本地构建前置依赖**：Node.js 20+、g++（C++20 + OpenMP）、Python 3（Pillow、pillow-avif-plugin）。
- **部署**：`dist-static/`（约 275 MB，单文件最大 15.54 MB）可直接部署到任意支持 HTTP Range 的静态主机 / CDN（NeuralColumn、Cloudflare Pages/R2、S3 + CloudFront、Netlify、Vercel 等）；不需要后端服务器。
- **Demo 操作**：桌面左键拖拽环绕、右键平移、滚轮缩放；WASD + QE 自由飞行（Shift 三倍速）；`F` 冻结相机并检视视锥/Hi-Z 剔除切面；`1–6` 切换 X-Ray 模式（PBR / 簇马赛克 / 细节距离 / 线框 / 流雷达 / 法线）。

## 视频声称 / 官方事实 / 推测 对照表

| # | 视频表述 | 核实结论 | 分类 |
|---|---|---|---|
| 1 | 开发者 Eric 开源了 webgpu-virtual-mesh | 仓库存在且公开，GitHub 登录名 `ericflo`；完整姓名未公开 | 事实（身份细节未确认） |
| 2 | 类似虚幻 Nanite 的虚拟几何技术搬到浏览器 | 微簇 DAG + 簇级 LOD + GPU 剔除 + 按需流式，思路对应 Nanite；实现为自研 WebGPU 管线 | 事实（思路类比，非代码移植） |
| 3 | 单个峡谷场景 >1 亿三角 | 107.48M 有效三角，吻合 | 事实（场景总容量口径） |
| 4 | 五个世界合计 2.5 亿三角 | 253.2M，吻合 | 事实（场景总容量口径） |
| 5 | 显存只用三五十兆 | README：arena 预算 36–56 MB；Studio 驻留 VRAM 8.31 MB；需与网络 wire、磁盘包体积区分 | 基本属实，口径需澄清 |
| 6 | 稳态帧率七八百 | 787.2 FPS 稳态 GPU（1.27 ms）；主动飞行 609.8 FPS；基准为 AMD Radeon 8060S 高端硬件 | 事实（附硬件前提） |
| 7 | 微集群 DAG + 静态文件流式加载，只下载相机可见几何 | README：watertight micro-cluster DAG；仅流入当前相机像素所需簇；HTTP/2 Range 静态文件 | 事实 |
| 8 | 画质几乎和完整模型没区别 | 量化结果：SSIM 0.9921、0 裂纹；“几乎没区别”是作者口语化转述，基准含指定视角与误差阈值 | 事实 + 口语化表述 |
| 9 | 完全零服务器，纯 CDN 就能跑 | 零后端；静态文件 + HTTP/2 Range；任意静态 CDN 可托管 | 事实 |
| 10 | Apache 开源 | LICENSE 为 Apache-2.0 | 事实 |
| 11 | 跑分是高端硬件结果；总三角 ≠ 每帧渲染量；只是几何流式演示，不是完整游戏引擎 | 与 README 一致：基准硬件明确；活跃三角占比约 15.23%；`src/engine` 为几何渲染库，仓库不含游戏逻辑、角色、物理、编辑器等引擎子系统 | 事实（作者边界提醒成立） |
| 12 | “以后浏览器跑超高细节开放世界可能不是梦” | 属展望性表述；仓库当前为 5 个预打包演示世界，未提供开放世界流式工具链、动态几何或内容生产管线 | 推测 / 展望，非项目承诺 |

## 易混淆的其他项目（检索中出现，勿与本仓库合并）

- **elad12390/three-virtual-geometry**（npm 包 `three-virtual-geometry`）：基于 three.js WebGPU 的虚拟几何方案，场景与帧率指标（如 M4 Pro MacBook、5.7B 三角遗迹场景）属于该项目，与 `ericflo/webgpu-virtual-mesh` 不是同一仓库、同一基准。
- **Scthe/nanite-webgpu**：另一款 WebGPU Nanite 复现，含 meshlet LOD 层次、软件光栅化与广告牌 impostor；与本项目无关。
- 4chan 等讨论帖中“神经 meshlet、路径追踪”等说法指向 Jeffrey Castellano 等其他作者的 demo，不属于本仓库功能。

## 可借鉴点（对技术拆解类短视频）

1. **卖点先给规模数字，再给机制一句话**：三角量级、显存、帧率三个数字构成钩子；机制段用“只下载看得见的几何”解释流式思路。
2. **主动标注口径边界**：作者在同一视频内区分“高端硬件跑分”“总容量 vs 每帧渲染”“演示 vs 成品引擎”，降低观众误读；拆解同类技术内容时应沿用这种指标分层。
3. **开源项目核实路径**：短链 → 视频文案 → 仓库 README / LICENSE / Demo 链接交叉验证；视频口语化数字回到仓库基准表核对硬件、分辨率、场景与口径。
4. **架构表达可复用**：离线编译（簇 DAG、压缩编码）→ 静态 CDN → Worker 解码 → 有界 GPU 池 → WebGPU 计算 + 可见性缓冲渲染，五层结构适合作为同类讲解模板。

## 未确认项与资料边界

- 仓库 star 数、创建/首次提交时间、贡献者列表：GitHub API 限流未取得；以仓库页面实时显示为准。
- 移动端浏览器（iOS Safari / Android Chrome）与入门级核显的实测帧率、显存表现：README 未提供，本笔记不推断。
- 视频画面中具体操作步骤、屏显 FPS 数字、场景切换顺序：本次以口播文案与 README 文档为准，未逐帧截取画面 UI；如需帧级核对，需在可访问 Demo 的浏览器中复查。
- 第三方模型（Poly Haven CC0、ThreeDScans Public Domain）的具体许可条款以各自原始页面为准；本仓库 Apache-2.0 仅覆盖其源码。
- 未公开内容（未打包为 Demo 的自定义模型导入参数、调优脚本内部配置、商业授权例外条款等）不在本笔记中补写。

## Sources

- 仓库：https://github.com/ericflo/webgpu-virtual-mesh
- 在线 Demo：https://webgpu-virtual-mesh.neuralcolumn.com/
- 讲解影片：https://webgpu-virtual-mesh-explainer.neuralcolumn.com/
- 迭代研究报告：https://webgpu-virtual-mesh.neuralcolumn.com/report/
- 仓库许可证：https://github.com/ericflo/webgpu-virtual-mesh/blob/main/LICENSE
- 视频原始分享：https://v.douyin.com/puPP4Bko3Vw/ ｜ 视频 ID 7719085040931573018
