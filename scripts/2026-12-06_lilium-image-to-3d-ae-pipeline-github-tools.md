# Lilium 概念图 → 图生 3D → AE 动效流程拆解（含 GitHub 可复刻 / 辅助工具）

- 作者：Strezia
- 链接：https://v.douyin.com/_gIvnThZaXY/
- 原视频：https://www.iesdouyin.com/share/video/7705412533318706033/
- 分类：MG 动画 / AI 图生 3D / 工作流拆解 / 开源工具调研
- 风格标签：概念图生成、单图重建三维模型、After Effects 动效、图生 3D 开源替代、Lottie 交付
- 关联话题：#MG #AE #动效 #动画
- 解析日期：2026-12-06

## 原视频标注的工具链

| 环节 | 视频标注工具 | 输入 → 输出 |
|---|---|---|
| 图片生成 | ChatGPT（GPT Image） | 文字提示 → Lilium 主题概念图 / 主体造型 |
| 建模 | Tripo | 概念图 → 三维模型（网格 + 贴图） |
| 动效 | After Effects | 模型 / 分层素材 → MG 动效成片 |

## 原理拆解

### 1. 概念图阶段：先定二维造型

- 用文生图模型生成主体概念图，确定外形、配色、姿态、构图和氛围。
- 这一步是后续三维重建的条件图：模型轮廓清晰、主体居中、背景干净，重建出的 3D 资产更完整。
- 视频标题 Lilium（拉丁语「百合」）指向植物 / 花卉主题；具体画面细节接口未抓取，不做额外推测。

### 2. 图生 3D：把单张概念图重建为三维资产

- 商业流程（Tripo）：输入单张图片，模型补全被遮挡视角，输出带贴图的三维网格；后续可做绑骨、网格编辑。
- 通用原理：单图重建通常先估计几何形状（深度 / 法线 / 稀疏视图），再生成网格；纹理来自条件图或视图渲染。开源方案多为前馈大重建模型（LRM）或「多视图扩散 + 前馈重建」两段式。
- 关键取舍：开源模型在细节、贴图质感、边角完整度上通常弱于商业 Tripo；本地运行需要 GPU 显存；输出网格常需在 Blender 等工具里手动修整。

### 3. AE 动效阶段：三维素材转成 MG 镜头语言

- 把 3D 模型或拆分后的图层导入 AE，做旋转、生长、形变、位移、镜头推拉、节奏卡点等 MG 动效。
- AE 负责时间轴、关键帧、图层关系和成片渲染；三维模型本身只提供造型与空间参考。
- 若动画需要上 Web / App，可通过 Bodymovin / Lottie 导出 JSON，由播放器在前端渲染。

## GitHub 可复刻 / 辅助仓库（已验证链接可访问）

| 仓库 | 类型 / 许可 | 对应环节 | 用途与在本流程中的位置 | 链接 |
|---|---|---|---|---|
| VAST-AI-Research/TripoSR | 开源模型 / MIT | 图生 3D（Tripo 开源替代） | 单张图片前馈快速重建 3D 网格；基于 transformer 的轻量重建管线，适合本地跑通图生 3D 原型 | https://github.com/VAST-AI-Research/TripoSR |
| TencentARC/InstantMesh | 开源模型 / Apache-2.0 | 图生 3D（Tripo 开源替代） | 稀疏视图大重建模型，从单图生成带顶点色或纹理贴图的三维网格，可导出到外部渲染软件 | https://github.com/TencentARC/InstantMesh |
| Tencent/Hunyuan3D-2 | 开源系统 / 腾讯社区许可 | 图生 3D（高质量替代） | 形状扩散 DiT（Hunyuan3D-DiT）+ 纹理合成（Hunyuan3D-Paint）两段式，生成高分辨率带贴图 3D 资产；配套 Studio 与 Blender 相关工作流 | https://github.com/Tencent/Hunyuan3D-2 |
| airbnb/lottie-web | 开源库 / MIT | AE 动效交付 | 含 Bodymovin 导出扩展；把 AE 动画导出为 JSON，在 Web、移动端由播放器原生渲染；对应成片的跨端交付环节 | https://github.com/airbnb/lottie-web |
| Tripo-Developer/tripo-js-sdk | 官方 SDK（商业 API 接入辅助） | 保留 Tripo 服务时的程序化调用 | JavaScript SDK，用于调用 Tripo 图生 3D、绑骨等 API；不提供本地模型权重 | https://github.com/Tripo-Developer/tripo-js-sdk |
| Tripo-Developer/tripo-python-sdk | 官方 SDK（商业 API 接入辅助） | 保留 Tripo 服务时的程序化调用 | Python SDK，功能同上；适合脚本化批量生成三维资产 | https://github.com/Tripo-Developer/tripo-python-sdk |

## 复刻路线建议

1. **完全本地开源路线**：GPT Image / 其他文生图出概念图 → TripoSR 或 InstantMesh 或 Hunyuan3D-2 重建模型 → Blender 修整网格与贴图 → AE（或开源替代）做动效 → 成片；Web 交付可导出 Lottie JSON。
2. **保留商业 Tripo 的路线**：概念图照常生成 → 用 Tripo JS / Python SDK 调用图生 3D 与绑骨接口 → 导出模型进 AE 做动效。SDK 只负责接口调用，模型推理仍在 Tripo 云端。
3. **AE 环节不可被上述开源仓库替代**：AE 是 Adobe 商业软件；开源侧能协助的是动画导出（Lottie）、程序化动效参考，而不是替代 AE 本身。

## 备注

- 视频文本接口返回为空，未抓取到口播字幕、步骤画面帧图；流程与工具名来自简介标签，原理部分为通用管线拆解，未补写视频内未出现的具体操作细节。
- 互动数据：点赞 16015、收藏 5237、评论 94、转发 1607。
