# 设计师海报 / 视觉素材日更库 —— 来源可行性与版权边界调研

> 调研对象：面向「设计师海报 / 视觉素材日更库」的图片来源选型、授权边界、抓取合规性。
> 本文件为合规与授权调研记录，**不包含任何采集代码、不涉及 git 操作、不修改仓库其他文件**。

## 1. 调研日期与环境说明

- **调研日期（访问日期）**：2026-12-14（Asia/Shanghai, UTC+8）。下文所有引用 URL 的访问日期均为该日期。
- **目标仓库**：`/tmp/dvk_pinterest_design_assets`（GitHub: `bbasiscloud/douyin-video-knowledge`）。
- **运行环境（已实测，按背景结论直接采信，本次不重复做网络连通性验证）**：
  - Python 3.12.11；Pillow 10.4.0；requests 2.34.2。
  - `www.pinterest.com`、`api.pinterest.com`、`i.pinimg.com`、`www.pinterest.com/robots.txt`：TCP 超时（HTTP 000），本环境无法访问 Pinterest。
  - `unsplash.com` 普通页面与 `napi` 搜索接口：返回 401 / 307（反爬 / 需授权）；图片 CDN `images.unsplash.com` 可正常下载（HTTP 200，`image/jpeg`）。
  - `api.openverse.org`、`commons.wikimedia.org`、`www.behance.net`：超时不可达；`dribbble.com`：返回 202（反爬挑战）；`www.pexels.com`：返回 403。
  - `picsum.photos`：免密钥可用，`/v2/list?page=1&limit=2` 返回 `id / author / width / height / url(Unsplash 照片页) / download_url`。
- **证据分级约定（全文统一）**：
  - **【官方可证实】**：条款来自平台官方 ToS / License / API 文档 / 官方政策页面，本次通过检索或抓取读到原文。
  - **【官方页面未能读取】**：官方页面存在但本次为 JS 渲染或不可达，具体细节由第三方集成资料旁证，已在正文标注；不作为确定条款引用。
  - **【本环境无法实测】**：连通性、反爬行为、robots 实际指令等，本次环境无法直接验证；不得据技术可达性反推法律许可。
  - **【未能从官方来源核实】**：在官方公开条款中未检索到明确表述，正文中如实标注，不做推定。

## 2. 结论摘要（先给结论）

1. **Pinterest 不允许未经许可的自动化抓取或批量下载。** 官方 ToS 明确禁止以自动化手段抓取、收集、复制或访问 Pinterest 数据 / 内容（未经其明示事先许可）；Pin 图片版权属于原作者（上传者保留全部权利），Pinterest 不拥有 User Content。本环境同时网络不可达，因此 Pinterest 只能走「用户主动提供 Pin URL → 仅导入公开元数据」的窄路径，不登录、不绕风控、不批量爬。[1][3]
2. **Unsplash 照片在 Unsplash License 下可免费商用、无需署名**，但**不得原样转售、不得汇编成同类竞争图库**；API 需注册 Access Key，Demo 档 50 次/小时；官方要求直接 hotlink API 返回的 CDN 图片 URL，图片文件请求不计入 API 速率限制。[4][5][6][7][8]
3. **Lorem Picsum 图片源自 Unsplash**（列表项 `url` 指向 unsplash.com），免密钥、适合做管线占位与联调；但 Picsum 官方页面**未发布独立授权条款文本**，最终商用授权应回溯适用 Unsplash License，不得把 Picsum 图片当作独立公有领域素材批量再分发。[9][4]
4. **Dribbble / Behance 作品版权归设计师本人，平台 ToS 禁止抓取与二次存储**；Dribbble API 条款明确「仅可使用 API 暴露的数据，严禁 scraping / 复制 / 保存 / 存储数据」；Behance API 默认仅限非商业用途，缓存 / 存储内容不得超过运行所需且不超过 30 天。[10][11][12][13][14]
5. **Pexels 图片免费、无需署名、可修改**，但禁止原样转售、禁止搬运到其他图库 / 壁纸平台；API 必须使用密钥；ToS 禁止大规模 / 系统性复制、禁止为训练 ML/AI 模型而抓取数据。[15][16][17]
6. **合规优先级：平台 ToS 与 robots 指令 > 技术可达性。** 本地保存压缩缩略图用于个人灵感参考 / 评论分析，在合理使用（fair use）判例下相对稳妥；但商用再分发、未授权高清原图落库、批量抓取会显著削弱合理使用抗辩。所有条目必须保留原图 URL、作者、来源平台与署名元数据。[18][19][20]
7. **推荐最小合规策略**：默认「人工 / 清单导入 + 公开 CDN 缩略图 + 元数据留痕」；需要检索能力时使用官方 API Key（经环境变量注入，不硬编码）；无 Key 阶段用 Picsum 等可验证来源做管线验证；不把灵感参考库建成可二次分发的素材仓库。

## 3. 分来源详述

### 3.1 Pinterest

#### 3.1.1 ToS 对自动化访问 / 抓取 / 批量下载的规定【官方可证实】

Pinterest 官方服务条款第 2(a) 节（Who can use Pinterest）原文要点：

> "In using Pinterest, you agree not to scrape, collect, search, copy or otherwise access data or content from Pinterest in unauthorized ways, such as by using automated means (without our express prior permission), or access or attempt to access data you do not have permission to access."

即：未经 Pinterest **明示事先许可**，不得以自动化手段 scrape / collect / search / copy 或以其他方式访问其数据或内容；也不得访问无权访问的数据。ToS 同时声明：任何未被条款明确许可的使用即构成违约，并可能侵犯版权、商标及其他法律权利。[1]

补充要点（同一份官方 ToS）：
- **商业使用**须创建企业账户并遵守 Business Terms of Service（第 2(c) 节）。[1]
- 授予用户的访问许可为「有限、非独占、不可转让、不可再许可、可撤销」（第 2(b) 节）。[1]

#### 3.1.2 版权归属：Pin 图片版权属于原作者【官方可证实】

- ToS 第 3(a) 节："You retain all rights in, and are solely responsible for, the User Content you post to Pinterest."——上传者保留其 User Content 的全部权利并自行负责。[1]
- ToS 第 4(b) 节：Pinterest IP **不包含 User Content**；Pinterest 不主张对用户图片的所有权。[1]
- 平台依据 DMCA 运行版权投诉与下架机制，设有指定版权代理人，并对重复侵权者执行账户限制政策。[3]

**结论**：一张 Pin 图片的版权人是原始创作者 / 上传者（若为二次转 Pin，权利可能追溯到更上游）；Pinterest 页面上可看到图片，不等于获得了下载、复用或商用授权。

#### 3.1.3 Developer API 的使用与授权要求

- **官方开发者门户**：`developers.pinterest.com`；API 当前为 v5，官方 OpenAPI 描述文件托管于 GitHub `pinterest/api-description`，其中安全方案为 `pinterest_oauth2`，端点按 scope（如 `ads:read`）与速率限制类别（`x-ratelimit-category`）标注。[21]
- **认证方式**：第三方集成资料一致描述为 OAuth 2.0（App ID / Client ID + App Secret / Client Secret，换取 access token，请求携带 Bearer token；scope 示例：`pins:read`、`boards:read`、`pins:write` 等）。[22][23][24]
  - **【官方页面未能读取】**：本次 `developers.pinterest.com` 文档页为前端渲染，抓取仅得到导航骨架，未能直接读到认证流程原文；上述 OAuth 细节来自官方 OpenAPI 安全方案字段与第三方集成文档旁证。接入前应以官方开发者门户当前文档为准。
  - **【未能从官方来源核实】**：本次会话未从官方文档核实到面向普通 Pin / Board 读取的具体请求次数上限数值；第三方资料提到 Trial / Standard 档位与每小时 / 每日限额，未经官方原文确认，本文件不引用具体数字。
- **【本环境无法实测】**：`api.pinterest.com` 在本环境 TCP 超时；API 申请流程、沙箱（Trial）与正式（Standard）审核状态无法在本地验证。

#### 3.1.4 robots.txt 与爬虫规定

- **【本环境无法实测】**：`www.pinterest.com/robots.txt` 在本环境 TCP 超时（HTTP 000），本次未能读取 robots 原文，不能直接引用其 `User-agent` / `Disallow` 指令。
- 第三方爬虫分析资料描述：Pinterest robots.txt 为**白名单模型**——逐一声明允许的搜索引擎 / 预览爬虫，末尾对未命名的通用 UA 给出 `User-agent: *` + `Disallow: /`；未被点名的客户端不在允许之列。[25][26]
  - **注意**：上述 robots 行为描述**未经官方 robots 原文本次核实**，仅作为背景参考；合规判断应以 ToS 禁令（3.1.1，官方可证实）为首要依据。
- **robots.txt 在法律性质上是站点的访问意愿声明**；即使 robots 允许，ToS 条款与版权法仍然独立适用。

#### 3.1.5 可用与不可用边界（Pinterest）

| 动作 | 结论 | 依据 |
| --- | --- | --- |
| 用户在浏览器正常浏览、人工收藏 | 平台正常用途 | [1] |
| 用户粘贴 Pin URL，系统仅记录公开元数据（链接、标题、作者账号），不下载高清原图 | 风险相对可控；仍需以官方 ToS 与隐私合规为前提 | [1] |
| 无 Key 情况下脚本批量遍历 / 搜索 / 下载 Pin 图片 | **禁止**（违反 ToS 自动化访问禁令） | [1] |
| 登录个人 / 企业账户后自动化操作、绕过风控或反爬挑战 | **禁止**；不得规避 ToS 与技术限制 | [1] |
| 把未授权 Pin 原图存入日更库并对外展示 / 分发 | **禁止**；版权归原作者，平台未授予复用许可 | [1][3] |
| 通过官方 API（OAuth 授权、所需 scope、遵守限额）读取授权范围内数据 | 官方支持的自动化路径 | [21][22] |

### 3.2 Unsplash

#### 3.2.1 Unsplash License 要点【官方可证实】

- 所有发布于 Unsplash 的照片可免费用于**商业与非商业目的**；无需向摄影师或 Unsplash 申请许可，也**不强制署名**（但官方鼓励署名）。[4][5][6]
- 许可性质：不可撤销、非独占、全球性版权许可，允许下载、复制、修改、分发、表演与使用照片（含商业用途），无需许可或署名。[4]
- **明确限制**：
  - 许可**不包含**把 Unsplash 照片汇编起来复刻同类或竞争服务的权利。[4]
  - **不得销售未做实质修改的原图副本**（例如直接把照片作为海报印刷品或实物商品转售）；需要先更新、修改或加入新的创作元素。[4][5]
- 署名虽非 License 强制要求，但 **API 接入场景下官方指南要求**在展示照片时署名 Unsplash、摄影师本人并链接回其 Unsplash 主页（链接建议带 `utm_source` / `utm_medium` 参数）。[7][8]

#### 3.2.2 官方 API 申请方式与速率限制【官方可证实】

- 接入流程：注册开发者账户 → 在应用面板 New Application → 获取 **Access Key**；初始为 **Demo 模式**，限额 **50 次请求 / 小时**；申请 Production 并通过审核后限额提升（官方文档页记载为 1000 次/小时；帮助中心文章记载为 5000 次/小时，两来源口径存在差异，接入时以应用面板与当前官方文档为准）。[7][27]
- 认证：公开接口通过 `Authorization: Client-ID YOUR_ACCESS_KEY` 或 `client_id` 查询参数；涉及用户私有数据时走用户授权（OAuth token）。Secret Key 必须保密，客户端直连场景应使用代理签名。[7][8]
- 官方要求 **hotlink**：直接使用 API 返回的 `photo.urls` CDN 图片 URL 嵌入应用；图片文件请求（`images.unsplash.com`）**不计入 API 请求速率限制**；图片 URL 上的 `ixid` 参数必须保留，以支持视图统计与合规。[7]
- API 用途须为「非自动化滥用、高质量、真实体验」；不得过快高频请求，滥用会被停用访问。[8]

#### 3.2.3 图片 CDN 直链使用条款【官方可证实】+【本环境实测】

- 动态图片 URL 支持 `w / h / crop / fm / q / fit / dpr / auto` 等参数做缩放、裁剪、格式与压缩；官方支持的参数见文档，其余 Imgix 参数不保证长期可用。[7]
- **本环境实测（背景采信）**：`images.unsplash.com` 返回 HTTP 200、`image/jpeg`，可下载；`unsplash.com` 页面与 `api.unsplash.com` 搜索受 401 / 307 限制。CDN 直链本身的使用仍受 Unsplash License 与 API Guidelines 约束，免登录可下载图片 ≠ 获得不受限再分发权。[4][7]

### 3.3 Lorem Picsum

#### 3.3.1 服务与图片来源【官方可证实（页面接口）】

- 官方站点 `picsum.photos` 提供占位图 URL：随机图、指定 `/id/{image}`、`/seed/{seed}`、灰度、模糊等；`/v2/list` 分页返回 `id / author / width / height / url / download_url`，官方页面未要求 API Key。[9]
- 列表项 `url` 字段为 Unsplash 照片页链接（如 `https://unsplash.com/...`），即 **Picsum 图片来源于 Unsplash**；官方源码仓库：`github.com/DMarby/picsum-photos`。[9]

#### 3.3.2 授权与批量下载 / 再分发【部分未能从官方来源核实】

- **【未能从官方来源核实】**：Picsum 官方主页与接口文档**未发布独立的 License / Terms 文本**，也未在页面上明确说明批量下载、再分发的许可边界。
- 按图片来源回溯：单张照片的授权应适用 **Unsplash License**（可免费商用、无需署名；不得原样转售；不得汇编成竞争图库）。第三方说明同样指出 Picsum 定位是开发占位 / 原型 mockup，生产环境最终图片应替换为自有或已核实授权素材。[4][28]
- **建议**：Picsum 仅用于管线联调、布局占位、缩略图样例；不要把 Picsum 全量图片批量落库后作为可分发素材集；若某张图进入正式设计稿，应回到其 Unsplash 页面核对作者与许可信息并保留元数据。

### 3.4 Dribbble

#### 3.4.1 作品版权与图片再利用【官方可证实】

- ToS：除用户自有内容与最终交付物外，Dribbble Content（含图片、照片、图形、标识等）的知识产权归 Dribbble 及其许可方（包括发布内容的其他用户）所有；条款**不视为授予任何知识产权许可**；禁止销售、许可、出租、反编译、反向工程、修改、分发、复制、复制、传输、公开展示、表演、出版、改编、编辑或创作衍生作品。[10]
- 帮助中心明确：**设计师保留其作品全部权利**；未经该设计师直接许可，不得使用其作品，**即使是个人用途**；擅自使用可能引发法律行动。[11]

#### 3.4.2 Scraping 与 API 条款【官方可证实】

- Dribbble API Terms：产品 / 应用中**只可使用 API 暴露的数据**；"Scraping, copying, saving, or storing our data is strictly prohibited and against our Terms of Service."（严禁抓取、复制、保存或存储平台数据。）[12]
- 会员对其内容保留全部权利；接入方须自行确保使用符合会员要求 / 限制；应权利方或 Dribbble 要求，须在 24 小时内移除相关 Shot 或个人信息；不得搭建损害、竞争或替代 Dribbble 的应用。[12]
- **【本环境无法实测】**：`dribbble.com` 返回 202 反爬挑战；API 开放范围与现行申请条件本次未在官方站点实测。

### 3.5 Behance (Adobe)

#### 3.5.1 API 与内容使用条款【官方可证实（Adobe 官方附加条款 PDF）】

- Behance 附加条款第 7 节（英文版编号；中文版对应第 6 节）：Behance API 授予个人、非独占、不可转让、不可再许可的许可，**默认仅限非商业用途**，除非 Adobe 另行书面许可。[13][14]
- 主要限制：
  - 须遵守内容所有者对其内容 / 项目提出的任何要求或限制；权利方提出请求后 **24 小时内**从应用中移除相关内容。[13][14]
  - 应用须具备自身隐私政策并说明数据隐私与收集规范。[13][14]
  - 不得用 API 复制或试图替代服务的核心用户体验；不得隐藏身份；不得复制 / 修改 / 分发 / 出售 / 出租 API 任何部分，不得反向工程或反编译（法律禁止该限制且事先书面申请的除外）。[13][14]
  - **不得缓存或存储 Behance 内容 / 资料**，运行服务所必需者除外，且存储不得超过 **30 天**。[13][14]
- **【本环境无法实测】**：`www.behance.net` 超时不可达；现行 API 申请入口与可用性本次未验证。

### 3.6 Pexels

#### 3.6.1 图片 License【官方可证实】

- 所有 Pexels 照片与视频可免费下载使用；**无需署名**（官方鼓励但不强制）；允许修改。[15]
- 禁止事项：
  - 不得销售未修改的原图副本（如未经改动直接作为海报、印刷品或实物商品出售）。[15]
  - 不得在其他图库或壁纸平台上再分发 / 出售这些照片 / 视频。[15]
  - 不得将照片 / 视频用作商标、标识、商号、企业名称或服务标志。[15]
  - 画面中可识别的人物不得以贬损、冒犯方式呈现；不得暗示画面人物或品牌为产品背书。[15]

#### 3.6.2 API 与 Scraping 条款【官方可证实】

- **API 必须使用密钥**：持有 Pexels 账户即可申请 API Key，即时下发；所有请求须在 `Authorization` 头携带密钥。[16]
- ToS 关键限制（官方帮助中心条款摘要）：
  - 不得「Standalone」出售或分发内容（未投入实质创作、内容基本未变，例如仅加滤镜、改尺寸或裁剪）。[17]
  - 不得汇编 Pexels 内容复刻同类或竞争服务；**未经明确许可，禁止批量、大规模或系统性复制**。[17]
  - 禁止数据挖掘、抽取、抓取以及为未授权目的（**明确包括机器学习训练**）进行自动化数据收集 / 抽取；不得用 API 大规模收集照片 / 视频或元数据去训练、微调、评估或开发 ML/AI 模型或数据集，除非获得 Pexels 明确许可。[17]
- **速率限制**：官方文档本地化版本记载默认 200 次请求 / 小时、20,000 次 / 月；提升限额需附展示署名的使用示例联系官方。[16]
- **【本环境无法实测】**：`www.pexels.com` 返回 403；API 连通性与 Key 申请流程本次未在本地验证。

### 3.7 其他背景来源（本次环境不可达，仅记录边界）

#### 3.7.1 Openverse

- Openverse 聚合 CC 授权（CC0 / CC BY / CC BY-SA 等）内容；每条结果返回许可证代码、版本、链接、作者、作者主页、署名文本与使用条件；**无元数据的结果不得默认假定为 CC 授权**。[29]
- Openverse API Terms 要点：须遵守速率限制与注册要求；**不得抓取 CC Catalog 内容**；不得使用多台机器规避限额或绕过技术 / 安全措施；不得不利影响其他 API 用户。[30]
  - **【未能从官方来源核实】**：`api.openverse.org` 本次超时；上述条款来自 API Terms 的可检索镜像文本，接入前应以 Openverse 官方文档当前版本为准。

#### 3.7.2 Wikimedia Commons

- Commons 图片许可证混合（CC0、CC BY-SA 4.0 等），许可信息由条目元数据驱动；不同许可证署名方式、相同方式共享（SA）条件不同，必须逐条读取条目许可证，不能按站点整体假设为公有领域。[31]
- **【本环境无法实测】**：`commons.wikimedia.org` 本次超时；API（含 UA 标识要求）与限额未在本地验证。

## 4. 来源选型对比表

> 可达性列依据 2026-12-14 本环境实测背景；「授权 / 可否下载缩略图」列以官方条款为准；「批量 / 再分发」列指未经额外许可的情形。

| 来源 | 本环境可达性 | 是否需密钥 | 授权 / 可否下载缩略图 | 可否批量 / 再分发 | 适合用途 |
| --- | --- | --- | --- | --- | --- |
| Pinterest（网页 / i.pinimg） | **不可达**（TCP 超时，HTTP 000） | 网页浏览不需要；官方 API 需 OAuth 授权 | 版权归原作者；ToS 未授予图片复用权；仅可记录公开元数据 | **禁止**无许可自动化批量抓取 / 下载；禁止原图再分发 | 仅限用户主动提交 Pin URL 的灵感索引；不作为可商用素材源 |
| Pinterest 官方 API v5 | **不可达**（`api.pinterest.com` 超时） | 是（OAuth 2.0，App ID + Secret，scope + Bearer token） | 仅限授权范围内可读数据；遵守限额与 scope | 仅限 API 允许范围与限额内；不得超范围复制 / 存储 | 未来合规接入时读取授权 Pin / Board 元数据 |
| Unsplash 网页 / napi | 受限（401 / 307，反爬 / 需授权） | 检索 API 需 Access Key | License 可免费商用、免署名；缩略图可按 CDN 参数生成 | 不得汇编成竞争图库；不得原样转售；正式复用保留作者 / 链接元数据 | 可商用摄影素材；灵感参考；带署名的设计配图 |
| Unsplash CDN（`images.unsplash.com`） | **可达**（HTTP 200，image/jpeg） | 图片直链不需要；若来自 API 仍须遵守 API Guidelines | 受 Unsplash License 约束；可 hotlink；`ixid` 参数保留 | CDN 直链可在页面嵌入；不得脱离 License 批量转售 / 竞争汇编 | 前端缩略图 / 配图占位、设计稿素材 |
| Lorem Picsum（`picsum.photos`） | **可达**（免密钥，`/v2/list` 可用） | 否 | 图片源自 Unsplash；独立 License **未能从官方页面核实**；回溯适用 Unsplash License | 定位开发占位；不建议批量落库作可分发素材集 | 管线联调、mockup、布局占位、缩略图样例 |
| Dribbble | **受限**（202，反爬挑战） | API 另有开发者条款；网页浏览不需 Key | 版权归设计师本人；无直接许可不得使用（含个人用途） | **严禁** scraping / 复制 / 保存 / 存储平台数据；不得搭建竞争应用 | 仅人工浏览的设计灵感参考；不入库图片、不抓取元数据 |
| Behance (Adobe) | **不可达**（超时） | API 按 Adobe 附加条款提供；默认非商业许可 | 内容受权利方限制；API 数据缓存 ≤ 30 天；24 小时内应要求下架 | 禁止复制 / 分发 API 内容；非商业限定；不得替代核心体验 | 人工浏览灵感参考；不做自动化采集 |
| Pexels 网页 | **受限**（403） | 网页浏览不需；**API 必须 Key** | License 免费、免署名、可修改；缩略图可生成 | 禁止原样转售、禁止搬运到其他图库；禁止批量 / 系统性复制；禁止为 AI 训练抓取 | 可商用摄影 / 视频素材；合规 API 检索 |
| Openverse API | **不可达**（超时） | 按 API Terms 可能需注册；以官方文档为准 | 逐条目 CC 授权（CC0 / CC BY / SA 等）；署名条件随许可证不同 | 不得抓取 Catalog；遵守限额；SA 类衍生作品须同许可证共享 | 检索开放授权素材；须逐条核对许可证与署名 |
| Wikimedia Commons | **不可达**（超时） | 通常无需密钥，API 需合规 UA | 混合 CC 许可证；须逐条读取条目许可与署名要求 | 受各许可证条款约束；SA 条目衍生作品须同条款共享 | 公有领域 / CC 素材；历史与文化类配图 |

## 5. 推荐的最小合规策略

### 5.1 默认工作流（无 API Key 阶段）

1. **人工 / 清单导入**：素材条目由人工挑选或以 URL 清单形式导入；系统不做关键词自动遍历、不做站点抓取、不运行无头浏览器批量翻页。
2. **公开 CDN 缩略图 + 元数据留痕**：
   - 缩略图优先使用来源官方 CDN 的小尺寸参数（如 Unsplash CDN 的 `w=` / `q=`），本地仅保存压缩预览图用于参考；
   - 每条记录必须保留：来源平台、原始页面 URL、图片直链（如有）、作者 / 上传者、许可证类型、导入日期；署名信息不得在后续加工中丢失。
3. **灵感参考与可商用素材分库存放**：
   - 「灵感参考」库：收录 Dribbble / Behance / Pinterest 等受版权保护作品的链接与笔记，不保存原图、不对外再分发；
   - 「可商用素材」库：仅收录 Unsplash / Pexels / CC 等条款明确允许复用的图片，并记录许可与署名。
4. **不硬编码凭证**：任何 API Key / Secret 只通过环境变量或本地私有配置注入；不提交进仓库、不写入脚本或 Markdown。

### 5.2 Pinterest 专项边界

- 仅支持**用户主动提供 Pin URL** 的元数据导入；不登录、不维护会话、不破解或绕过风控 / 挑战页面、不批量爬取 Board / 搜索结果。
- 不下载、不缓存 Pin 高清原图；参考展示通过外链跳转回原页面实现。
- 若未来确需结构化检索，走官方开发者门户：注册应用 → OAuth 授权 → 最小必要 scope → 遵守限额；接入前复核官方当前文档与 Business ToS。

### 5.3 需要检索能力时（有 Key 阶段）

1. 选择官方 API（Unsplash / Pexels / 未来的 Pinterest API），在应用面板申请 Key，密钥走环境变量。
2. 遵守各 API 速率限制、分页规则与署名 / hotlink 要求；不做多账号、多机器并发绕限额。
3. 只读取产品功能所需字段；不把 API 返回的原图批量转存为独立素材集；不将素材用于 ML/AI 模型训练（Pexels 等平台条款明确限制；其他来源亦须逐条确认）。
4. 无 Key 验证管线时，使用 Picsum 占位图跑通数据流与界面，正式素材在取得授权与元数据后替换。

### 5.4 本地缩略图与合理使用边界（通用原则）

- **相对稳妥的情形**：压缩、低分辨率缩略图；用途为个人参考、研究、评论、评论性分析；不替代原图的市场价值；保留来源链接与作者署名；不对外大规模分发。[18][19][20]
- **风险升高的情形**：商用展示、高清原图落库、整页 / 整幅复制、批量归集、对外再分发、去除作者 / 来源信息、用于训练数据集。
- **地域与法域提示**：合理使用（fair use）是美国版权法第 107 节框架下的判例规则；其他法域对应合理使用 / 公平交易（fair dealing）规则不同，且判断为四要素综合权衡，不存在非黑即白的安全清单；跨地域或商业用途应咨询专业法律意见。[18][20]

## 6. 风险与免责声明

1. **本文件为合规调研笔记，不构成法律意见。** 各平台条款、License、API 限额与授权策略可能随时更新；正式对外提供服务、商用素材分发或涉及人物肖像 / 商标的使用前，应复核官方最新条款并咨询知识产权律师。
2. **技术可达性不等于法律许可。** 某域名可连接、某图片可下载，不代表获得复制、复用、再分发或商用授权；ToS、robots 指令与版权法独立于网络连通性判断。
3. **版权状态需逐条核实。** 本文件对平台整体 License 的描述不能替代对单张图片、单个 Shot / Pin 的权利核查；人物肖像权、商标权、作品衍生关系（转 Pin、二次创作）可能叠加于版权之上。
4. **环境实测有时效性。** 本文件中的可达性结论基于 2026-12-14 本环境网络状态；反爬策略、HTTP 状态码与 API 限额可能变化，后续使用前应重新验证。
5. **未核实事项已显式标注。** 标注「未能从官方来源核实」「官方页面未能读取」「本环境无法实测」的内容，不得在工程决策中当作已确认条款引用。
6. 本仓库日更库应定位为**个人 / 团队设计参考工具**；若转为公开素材分发、图库产品或 AI 训练数据管道，需重新进行版权与许可审查。

## 7. 引用来源列表（访问日期：2026-12-14）

**Pinterest**

1. Pinterest Terms of Service（官方政策页，全文本次抓取）：https://policy.pinterest.com/en/terms-of-service
3. Pinterest Copyright Policy（官方政策页，DMCA 与重复侵权政策）：https://policy.pinterest.com/en/copyright
21. Pinterest API v5 官方 OpenAPI 描述（GitHub: `pinterest/api-description`，安全方案 `pinterest_oauth2`、scope、rate-limit 类别）：http://raw.githubusercontent.com/pinterest/api-description/v5.12.0/v5/openapi.yaml
22. Pinterest OAuth 接入旁证（App ID / Secret、scope、token；第三方集成文档）：https://dlthub.com/context/source/pinterest
23. Pinterest OAuth 2.0 authorization-code 流程旁证（client_id、redirect_uri、scope、state）：https://unified.to/blog/how_to_get_your_pinterest_ads_api_key
24. Pinterest scope 与环境变量命名旁证（`PINTEREST_APP_ID` / `PINTEREST_APP_SECRET`）：https://docs.markifact.com/core-concepts/custom-pinterest-app
25. Pinterest robots.txt 白名单模型第三方分析（**未经官方 robots 原文本次核实**）：https://brightdata.com/blog/web-data/how-to-scrape-pinterest
26. Pinterest robots 通用 UA `Disallow: /` 第三方分析（**未经官方 robots 原文本次核实**）：https://apify.com/scrapersdelight/pinterest-search-scraper

**Unsplash**

4. Unsplash Content Partner FAQ（License 要点、限制、竞争服务与原样转售禁令）：https://help.unsplash.com/en/articles/5536150-content-partner-faq
5. Can I use Unsplash images for personal or commercial projects?（官方帮助中心）：https://help.unsplash.com/en/articles/2612315-can-i-use-unsplash-photos-for-personal-or-commercial-projects
6. Do I have to give credit to a contributor when I use their photo?（署名非强制说明）：https://help.unsplash.com/en/articles/2612337-do-i-have-to-give-credit-to-a-photographer-when-i-use-their-photo
7. Unsplash API Documentation（官方文档：认证、Demo 50/h、hotlink、CDN 参数、`ixid`、图片请求不计限额）：https://unsplash.com/documentation
8. Unsplash API Guidelines（官方指南：署名、链接 utm 参数、密钥保密、非滥用使用）：https://help.unsplash.com/en/articles/2511245-unsplash-api-guidelines
27. When should I apply for a higher rate limit?（Demo / Production 限额与申请条件）：https://help.unsplash.com/en/articles/3887917-when-should-i-apply-for-a-higher-rate-limit
- Attribution Guideline（署名格式示例）：https://help.unsplash.com/en/articles/2511315-guideline-attribution

**Lorem Picsum**

9. Lorem Picsum 官方站点（`/v2/list` 字段、来源指向 Unsplash、源码仓库链接）：https://picsum.photos/
28. Picsum 定位为占位 / mockup、生产环境应替换素材的第三方说明（旁证，非官方条款）：https://calcbin.com/tools/random-image-generator

**Dribbble**

10. Dribbble Terms of Service（内容 IP 归属、禁止复制 / 分发 / 衍生）：https://dribbble.com/terms
11. Can I use work that I find on Dribbble?（设计师保留全部权利；未经许可不得使用）：https://help.dribbble.com/en/articles/11066011-can-i-use-work-that-i-find-on-dribbble
12. Dribbble API Terms（仅限 API 数据；严禁 scraping / copying / saving / storing；24 小时移除；禁止竞争应用）：https://developer.dribbble.com/terms/

**Behance / Adobe**

13. Behance Additional Terms（English PDF；API 非商业许可、24 小时下架、隐私政策、缓存 ≤ 30 天、禁止反向工程）：https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Behance-Additional-Terms-en_US-20210727.pdf
14. Behance 附加条款（中文 PDF，2024-01-16 版，对应中文版第 6 节）：https://wwwimages2.adobe.com/content/dam/cc/cn/legal/servicetou/Behance-Additional-Terms_zh_CN_20240116.pdf

**Pexels**

15. Pexels License（免费、免署名、可修改；禁止原样转售、搬运其他图库、用作商标、肖像贬损与背书暗示）：https://www.pexels.com/license/
16. Pexels API Documentation（Key 必需、Authorization 头、限额说明）：https://www.pexels.com/api/documentation
17. Pexels Terms and Conditions 官方帮助摘要（禁止 Standalone 分发、竞争汇编、批量 / 系统性复制、ML/AI 训练抓取限制）：https://help.pexels.com/hc/en-us/articles/900005880463-What-are-the-Terms-and-Conditions/

**Openverse / Wikimedia**

29. Openverse 结果许可证字段与「无元数据不得默认 CC」旁证：https://lobehub.com/mcp/dreaming144-open-art-mcp
30. Openverse API Terms 可检索镜像（遵守限额、禁止抓取 Catalog、禁止多机绕限）：https://www.diffchecker.com/gc9T5FrF/
31. Wikimedia Commons 许可证混合（CC0 / CC BY-SA 等）元数据来源说明（Openverse 提供方文档）：https://make.wordpress.org/openverse/handbook/openverse-catalog/provider-api-wikimedia-commons/

**通用版权与合理使用**

18. U.S. Copyright Office — Fair Use Index（第 107 节四要素；批评、评论、教学、研究等情形）：http://www.copyright.gov/fair-use/index.html
19. Stanford Copyright and Fair Use Center — Fair Use Cases（Kelly v. Arriba-Soft；Perfect 10 v. Amazon；Bill Graham Archives v. DK 等缩略图判例摘要）：https://fairuse.stanford.edu/overview/fair-use/cases/
20. MIT Libraries — Using copyrighted content（合理使用四要素权衡；不存在绝对安全规则）：https://libraries.mit.edu/scholarly/copyright/using-copyrighted-content/
