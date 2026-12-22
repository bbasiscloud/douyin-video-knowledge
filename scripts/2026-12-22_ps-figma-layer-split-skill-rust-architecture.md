# PS / Figma 可编辑图层拆分 Skill：公开逻辑拆解与 Rust 重构架构草案

## 一、视频与商品基本信息

| 项目 | 内容 |
|---|---|
| 视频标题 | 我把 Nano Banana 3 接进了图片拆层 Skill |
| 作者 | LSF_Design（UniqueId：yutian2934546967；ShortId：67432933242） |
| 作者简介 | AI 视觉设计师 / 前端设计师，也会写一些设计 Skills；日常分享 AI 经验和设计心得，接一对一咨询 |
| 视频 ID | 7721869409333071138 |
| 原始短链 | https://v.douyin.com/2hISqQM8F_Q/ |
| 完整分享链接 | https://www.iesdouyin.com/share/video/7721869409333071138/?region=CN&mid=7721869526459042614&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=u8mQ9VwQ2hs_rj0nKIXRk4I4LObAe6mGW6y38Ap.FH8-&share_version=400000&ts=1797951975&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D |
| 发布时间 | 2026-12-22 05:17:14（UTC+8；由 CreateTime=1797887834 转换） |
| 互动数据（工具返回时） | 点赞 463、评论 17、收藏 412、分享 62；评论列表接口返回空 |
| 话题标签 | #AI绘画 #Photoshop #AI工具 #平面设计 |
| 高质量文本接口 | 返回空；未取得视频口播、字幕或画面 OCR |
| 截图商品 | SkillPay 货架「LSF 的 Skill 货架」，商品名 **PS / Figma 可编辑图层拆分**；买断制 ¥19.90；在售数量 2；页面显示通过 AI 付安全扫描；用户评价 0 |

> 证据边界：本笔记只依据抖音公开元数据、用户截图中的商品描述和公开检索到的 Rust / Figma 资料。付费 Skill 的原始 Prompt、隐藏脚本、模型路由表、内部目录结构、提示词模板和工程文件未公开；下文不声称逆向出了原 Skill 源码，也不做逐字节等价复刻。Rust 部分是功能等价方向上的架构草案，具体实现留给后续 Agent 按约束选择。

## 二、公开描述还原出的原始 Skill 逻辑

### 2.1 核心目标

把一张设计图或设计文件拆成可重建、可编辑的图层，并尽量保留原生可编辑元素：

- **PS / PSD 路径**：读取或重建 Photoshop 图层、文字、图形、图片与分组。
- **Figma 路径**：通过官方 MCP 或本地桥接插件读取 / 写回 Figma 节点、图层与样式。
- **文字处理**：先核验原图字体和渲染字形；普通文字在字体与字形可匹配时保留原生编辑能力。
- **几何字标**：不满足普通文字保留条件的几何化 Logo / 字标，按统一规则走图形化修复路径。
- **缺失图层生成**：需要透明底、分层素材时，调用图像生成模型补层；单次拆解层级描述为 3–6 层。
- **输出校验**：核对实际像素尺寸与 Alpha 通道；放大输出必须标注哪些细节不是原生像素。

### 2.2 商品描述中的可见规则

| 模块 | 公开规则 |
|---|---|
| 输入文档类型 | PS / PSD 与 Figma；截图未展开纯位图输入的完整边界 |
| 字体与字形核验 | 两类文档都须核验原图字体和渲染字形 |
| 普通文字 | 满足字体、字形匹配条件时保留原生编辑 |
| 几何字标 | 按统一规则修复；具体几何规则未公开 |
| Figma 官方 MCP | 支持正常 Figma 官方 MCP；页面同时提示免费账号存在次数上限 |
| Figma 本地桥接 | 本地桥接插件由 AI Agent 自动下载、导入并注册；商品描述提到 GitHub 仓库 `figma-mcp-bridge` |
| 宿主内置生图工具 | 豆包 Seedream 5.5、Codex GPT Image 2、Antigravity Nano Banana 3 |
| 外部 / 自定义 API | AI Studio 或自定义 API 的 Nano Banana 3、GPT Image 2.6 |
| 默认模型倾向 | 可用时默认推荐 Nano Banana 3；描述称其支持原生透明底、2K / 4K / 8K、单次 3–6 层拆解 |
| 输出尺寸 | 原尺寸、2K、4K 或自定义宽高 |
| 质量检查 | 检查实际像素和 Alpha；放大输出注明非原生细节 |
| 交互兜底 | 未指定交付模式和尺寸时先让用户选择；只维护 Skill 时不处理图片 |

### 2.3 原逻辑流程（公开信息重构）

```text
开始
  │
  ├─ 任务类型判断：仅维护 Skill？──是──► 跳过图片处理，返回维护结果
  │否
  ▼
读取输入文档（PSD / Figma 节点 / 截图或位图）
  │
  ├─ 提取已有图层、分组、文字、图形、图片、位置、样式、蒙版与透明度
  │
  ├─ 字体与字形核验
  │     ├─ 普通文字可匹配 → 标记为原生可编辑文字层
  │     └─ 不匹配 / 几何字标 → 进入图形修复或模型补层候选
  │
  ├─ 图层规划：文字层 / 矢量图形层 / 图片层 / 分组 / 待生成层
  │
  ├─ 检测可用生图通道：宿主内置工具、AI Studio、自定义 API、本地或云端模型
  │
  ├─ 对缺失或需透明底的图层生成素材（默认层级范围 3–6，尺寸按任务配置）
  │
  ├─ 重建目标文档：PSD 图层结构或 Figma 节点树
  │
  ├─ 质量门禁：像素尺寸、Alpha、合成一致性、文字可编辑性、放大来源标注
  │
  └─ 导出图层 / 文档 / 清单与 provenance 记录
```

## 三、Rust 重构目标

### 3.1 建议定位

不要把 Rust 版本写成某个特定模型或某个设计软件的单体脚本，而应拆成：

1. **领域核心库**：图层、证据、任务、质量报告、清单等纯数据模型与规则。
2. **平台适配器**：PSD 读写、Figma MCP / 本地桥接、位图导入导出。
3. **模型适配器**：不同生图模型、本地视觉模型或规则算法可替换。
4. **交付外壳**：CLI、MCP Server、桌面应用、WASM 服务都可以后续挂载。

### 3.2 功能等价而非源码复制

可追求的等价项：

- 相同输入分支与任务判断。
- 相同图层分类、文字保留、几何图形修复、透明底补层、尺寸与 Alpha 校验等流程。
- 相同的扩展位：模型选择、Figma 连接方式、输出格式、质量报告。

不应在公开证据不足时假定：

- 原始 Skill 的完整 Prompt 段落、变量名和脚本目录。
- 某模型在每个宿主中的精确优先级、失败回退顺序和计费逻辑。
- 内部使用的图像分割算法、蒙版生成算法或 Figma 节点写入细节。

## 四、建议领域模型

下列结构是草案，字段可由后续实现增删；重点是把“文档事实”“模型生成结果”“质量判断”分开，避免把推断结果写成原生事实。

```rust
/// 任务输入来源
enum AssetSource {
    PsdFile { path: PathBuf },
    FigmaSelection { bridge_ref: FigmaRef },
    RasterImage { bytes: Vec<u8>, kind: ImageFormat },
}

/// 图层类别
enum LayerKind {
    NativeText,
    VectorShape,
    RasterImage,
    Group,
    GeneratedLayer,
    FallbackMarkup,
}

/// 图层来源与可信度
enum LayerOrigin {
    SourceDocument,   // 来自原始 PSD / Figma
    RuleReconstructed, // 规则重建
    ModelGenerated,    // 模型补层
    Mixed,             // 既有元素 + 模型补充，需记录组成
}

struct LayerSpec {
    id: LayerId,
    name: String,
    kind: LayerKind,
    origin: LayerOrigin,
    bounds: Rect,
    z_order: u32,
    mask: Option<MaskRef>,
    style: LayerStyle,
    text: Option<TextEvidence>,
    source_asset: Option<AssetRef>,
    generated_asset: Option<GeneratedAssetRef>,
    notes: Vec<LayerNote>,
}

struct TextEvidence {
    raw_text: String,
    detected_font: Option<FontRef>,
    glyph_match: MatchStatus,
    editable_after_build: bool,
    fallback_reason: Option<String>,
}

struct GeneratedAssetRef {
    provider: ProviderId,
    model: String,
    prompt_hash: String,
    asset_path: PathBuf,
    transparent: bool,
    non_native_details: bool,
    layer_count: u8,
}

struct JobConfig {
    target: TargetFormat,          // Psd / Figma / LayerPack
    output_size: OutputSize,       // Original / Scale2k / Scale4k / Custom
    delivery_mode: Option<DeliveryMode>,
    max_generated_layers: u8,
    allow_model_generation: bool,
    preserve_native_text: bool,
}

struct QualityReport {
    pixel_size_ok: bool,
    alpha_channel_ok: bool,
    composite_diff: Option<CompositeDiff>,
    editable_text_checks: Vec<TextCheck>,
    warnings: Vec<QualityWarning>,
    non_native_upscale_marks: Vec<LayerId>,
}
```

## 五、Trait 分解与扩展空间

### 5.1 读取层：`AssetReader`

负责把 PSD、Figma 选择集或位图统一转换成内部 `ProjectModel`。不同平台的读取协议隔离在适配器内，核心库不直接依赖 Figma 插件消息格式。

```rust
trait AssetReader {
    type Source;
    type Error: std::error::Error;

    fn read(&self, source: &Self::Source) -> Result<ProjectModel, Self::Error>;
}
```

可替换实现：

- `PsdReader`：读取图层、分组、文本、蒙版、透明度、混合模式。
- `FigmaBridgeReader`：通过本地桥接或 MCP 读取节点、位置、填充、样式、字体和截图。
- `RasterReader`：仅位图输入时，从像素和视觉线索生成候选图层；这类图层默认标记为推断结果。

### 5.2 图层规划：`LayerPlanner`

把读取结果整理成目标图层树，判断哪些层保留、哪些重建、哪些需要模型补层。

```rust
trait LayerPlanner {
    fn plan(&self, project: &ProjectModel, config: &JobConfig) -> Result<PlanResult, PlanError>;
}
```

后续 Agent 可以选择：

- 先保守保留原生图层，模型只补缺失区域。
- 按视觉语义重新分组。
- 输出扁平图层包供设计师二次整理。

### 5.3 文字与字形核验：`TypeInspector`

```rust
trait TypeInspector {
    fn inspect(&self, layer: &LayerSpec, project: &ProjectModel) -> Result<TextEvidence, TypeError>;
}
```

候选职责：

- 检测可用字体、字号、字重、颜色、行距和对齐。
- 对比原始渲染字形与重建字形。
- 区分可编辑文字、描边 / 变形字标、纯图形 Logo。
- 字体缺失时记录回退原因，不静默替换为“看起来接近”的字体。

### 5.4 分割与重建：`SegmentationEngine`

纯位图或复杂图层需要先判断前景主体、背景、装饰、文字、图形边界。算法路线不应对死，可在实现期选择：

```rust
trait SegmentationEngine {
    fn segment(&self, image: &ImageAsset, hint: &SegmentHint) -> Result<SegmentPlan, SegError>;
}
```

开放路线：

- 经典 CV：边缘、阈值、颜色聚类、连通域、形态学、分水岭 / 超像素。
- 本地 ONNX / Burn / 其他视觉模型：mask 分割、主体检测、OCR 辅助。
- 远程多模态模型：返回图层 mask、物体边界和层级建议。
- 混合路线：规则先处理明确色块与文字，模型处理复杂遮挡和透明边缘。

### 5.5 生图通道：`ImageModelProvider`

模型层只暴露最小能力契约，具体 API、鉴权、速率限制和参数格式封装在适配器中。

```rust
trait ImageModelProvider {
    fn id(&self) -> &ProviderId;
    fn capabilities(&self) -> ProviderCapabilities;
    fn generate_layer(&self, request: &LayerGenerateRequest) -> Result<GeneratedAsset, ProviderError>;
}
```

`ProviderCapabilities` 可记录：透明底、最大分辨率、层级数、批量返回、Alpha 输出、本地运行、是否需要网络、版权 / 使用条款来源。

适配方向：

- Seedream 类宿主内置工具。
- GPT Image 类 API。
- Nano Banana 类图像模型。
- OpenAI 兼容 HTTP 端点。
- 本地模型或离线 Demo。

模型选择策略应由配置或显式策略模块决定，而不是硬编码在分割逻辑里；无可用模型时，规则重建与 Dry-run 仍应可运行。

### 5.6 文档写回：`DocumentWriter`

```rust
trait DocumentWriter {
    type Output;
    fn write(&self, plan: &PlanResult, report: &QualityReport) -> Result<Self::Output, WriteError>;
}
```

可替换实现：

- `PsdWriter`：写图层、分组、文字、图片、蒙版、基础样式。
- `FigmaWriter`：通过 MCP 或本地桥接创建节点、分组、文本、填充和蒙版。
- `LayerPackWriter`：导出透明 PNG 序列、图层清单 JSON、字体 / 图形证据和预览合成图。

### 5.7 质量门禁：`QualityGate`

```rust
trait QualityGate {
    fn verify(&self, project: &ProjectModel, plan: &PlanResult, output: &OutputArtifact) -> QualityReport;
}
```

至少覆盖：

- 输出尺寸与请求尺寸一致。
- 透明图层 Alpha 存在且边缘合理。
- 合成图与原图差异可解释。
- 原生文字仍可编辑；不可编辑项已标注原因。
- 放大细节来自模型或插值时，标记为非原生像素。
- 生成图层记录模型、提示词哈希、输入素材和时间戳。

## 六、建议 Rust Crate 地图（实现前需逐项验证）

| 职责 | 候选 crate / 技术 | 注意事项 |
|---|---|---|
| PSD 读写 | `ag-psd`、`tinypsd`、`psd`、`rust-motion-psd`、`apeireth-image-psd` | 读写覆盖范围、文字层保真度、压缩格式、WASM 支持、unsafe 边界需要分别评测；不要假设所有 crate 都能完整写回可编辑文字 |
| 基础图像读写与变换 | `image`、`imageproc`、`rayon` | 适合解码、缩放、裁剪、通道转换和并行像素处理 |
| CV 分割候选 | `purecv`、`scirs2-vision`、`iris-cv`、`kmeans_colors`、`ndarray`、`nalgebra` | 颜色聚类、边缘、超像素、连通域、几何计算可按任务组合；复杂分割可接本地或远程模型 |
| 字体解析 | `ttf-parser`、`ab_glyph`、`fontdb` 等候选 | 字形匹配需要同时考虑字体文件、字号、字重、描边、变形和渲染环境；候选 crate 能力需实测 |
| Figma 通信 | 本地插件 + Rust 侧 HTTP / WebSocket / MCP 客户端；官方 REST 或官方 MCP 作为另一条适配器 | 公开桥接方案通常依赖 Figma Desktop 开发插件；浏览器版 Figma 开发插件支持有限；免费账号 API 次数限制需在运行时处理 |
| 异步与 HTTP | `tokio`、`reqwest`、`serde`、`serde_json` | 模型调用、桥接轮询、文件 IO 可异步化；核心纯规则部分可保持同步便于测试 |
| 错误与配置 | `thiserror`、`anyhow`、`clap`、配置文件反序列化 | 领域错误用 `thiserror`；边界快速原型可局部使用 `anyhow` |
| 本地推理可选 | `ort`、`burn`、`wgpu`、`ndarray` 等 | 仅在需要离线分割 / 识别时引入；初期可先定义 trait，把本地模型作为后置扩展 |
| 外壳形态 | CLI、MCP Server、Tauri 桌面端、WASM 库 | 核心库稳定后再选外壳；不要让 UI 或 MCP 协议污染图层领域模型 |

## 七、建议模块划分（工作区草案）

```text
layer-split/
├── core/                 # 领域模型、任务状态、错误、质量报告、清单
├── io-psd/               # PSD 读取 / 写回适配器
├── io-figma/             # Figma MCP / 本地桥接适配器
├── io-raster/            # 位图导入、截图、蒙版图片读写
├── analyze-type/         # 字体、字形、文字可编辑性判断
├── analyze-shape/        # 几何图形、字标、分组规则
├── segment/              # 分割算法 trait 与规则实现；模型分割适配器
├── provider-image/       # 生图模型 trait、provider 注册表、请求与资产记录
├── build-psd/            # PSD 图层重建
├── build-figma/          # Figma 节点重建
├── export-pack/          # PNG 序列、预览图、manifest、provenance
├── qa/                   # 尺寸、Alpha、合成差异、文字与放大标注检查
├── cli/                  # 命令行入口（可选）
├── mcp/                  # MCP Server 包装（可选）
└── desktop/              # Tauri 或其他桌面壳（可选）
```

## 八、关键开放决策（留给后续 Agent，不提前定死）

1. **PSD 文字层保真度路线**：是优先写回原生文字图层，还是先导出文字图片 + 文字清单，待人工确认？复杂变形字、描边字和缺失字体如何降级？
2. **分割算法优先级**：先用规则 CV 降低成本，还是直接接本地 / 远程视觉模型？不同路线在透明边缘、遮挡物、阴影和半透明混合上的表现需要基准测试。
3. **模型回退策略**：首选模型不可用时，切换到另一图像模型、规则重建，还是暂停等待用户选择？回退是否保留同一图层规划与质量报告？
4. **Figma 写回边界**：只读取图层供导出，还是直接创建 / 更新 Figma 节点？本地桥接、官方 MCP、REST API 三条路线各自的权限、速率限制和稳定性如何隔离？
5. **中间表示格式**：内部图层树是否序列化为 JSON，供 PSD / Figma / PNG 包三种输出复用？是否需要缓存图层资产和模型结果？
6. **运行形态**：先做 Rust 核心库 + CLI，还是直接包成 MCP Server 供现有设计 Agent 调用？桌面 GUI 是否等到核心规则稳定后再做？
7. **合成一致性标准**：原图与重建合成图允许多大差异？阴影、混合模式、渐变、噪点和压缩痕迹是否纳入误差指标？
8. **隐私与版权**：上传到远程模型的屏幕图、设计稿和字体信息如何告知用户；字体授权、素材版权和生成图层署名如何记录？

## 九、质量、法律与安全注意事项

- **字体版权**：检测到字体不等于有权嵌入或分发；写回 PSD 时应记录字体名称、来源和授权状态，缺失字体不能自动冒充已嵌入。
- **生成素材标注**：模型补层、重绘边缘、超分辨率细节应与原生像素分开记录；输出清单可追溯到 provider、模型、提示词哈希和输入素材。
- **不可信文件解析**：PSD / PSB 文件结构复杂，解析器需限制尺寸、分配内存和嵌套深度，避免畸形文件触发 panic 或超大内存占用。
- **Figma 权限边界**：本地桥接只访问当前打开且授权的文件；写操作应区分只读规划、Dry-run 和正式写回。
- **免费额度处理**：Figma 免费账号和图像模型都可能存在速率或额度限制；适配器要能把限流、鉴权缺失和网络失败转成明确任务状态，而不是静默降级。
- **不要复刻付费 Skill 的私有内容**：公开资料只足够支撑流程与架构分析；Prompt 模板、内部脚本和商业规则若未授权，不应直接复制。

## 十、未公开 / 待实测项

1. 原始 Skill 的完整目录、脚本、配置文件和提示词模板。
2. 各宿主内置生图工具的实际可用参数、透明底支持程度和返回格式。
3. 3–6 层拆解在不同图像类型上的默认分层策略与失败重试逻辑。
4. Figma 本地桥接 `figma-mcp-bridge` 的当前仓库地址、协议版本、写工具范围和免费额度处理方式。
5. PSD 写回对文字、蒙版、渐变、混合模式、智能对象和图层样式的完整支持边界。
6. 视频演示中的具体样例图片、操作步骤、模型选择和最终导出文件。

## 参考来源

- 抖音视频：https://www.iesdouyin.com/share/video/7721869409333071138/
- Freefall 仓库与设计类 Agent 笔记上下文：https://github.com/bbasiscloud/douyin-video-knowledge
- Rust PSD crate：https://crates.io/crates/ag-psd/0.2.0
- Rust PSD 解析候选：https://crates.io/crates/tinypsd
- Rust PSD 解析候选：https://crates.io/crates/psd/0.3.5
- PSD 读写候选：https://docs.rs/rust-motion-psd/1.2.1/rust_motion_psd/
- Figma 本地桥接示例（npm）：https://www.npmjs.com/package/@maxsbond/figma-bridge
- Figma MCP Bridge 示例（npm）：https://www.npmjs.com/package/@gethopp/figma-mcp-bridge
- CV 候选：https://crates.io/crates/purecv/0.1.3
- CV 候选：https://crates.io/crates/scirs2-vision/0.4.2
- 颜色聚类候选：https://crates.io/keywords/kmeans
