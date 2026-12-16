# Anthropic 企业 Agent（FDE）实战手册拆解：五阶段十三步流程 + 视频作者的三点解读

- 抖音作者：**大森如是说**（UniqueId / ShortId `62309918400`；签名「头部大厂 Agent 研发，中国青年报专栏主讲人；企业 AI 落地全链路：Agent 开发 / FDE / RSI / 具身智能 / 培训；商务：zysen1」）。
- 视频 ID：`7716873368233921835`
- 短链：https://v.douyin.com/f_jMQ_gBPe8/
- 页面链接：https://www.douyin.com/video/7716873368233921835
- 分享链接（抖音 MCP `ShareInfo.Url` 原样）：
  https://www.iesdouyin.com/share/video/7716873368233921835/?region=CN&mid=7716873490539744043&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=AalIQzRx.iQ3PsORymYiZNc0zC0XKmB3GMwbYupy0Tk-&share_version=400000&ts=1797398534&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D
- 发布时间：**2026-12-08 18:10:00（UTC+8）**，由 MCP `CreateTime=1796724600` 经程序转换。
  - 注：用户转发口令里的「01/26 :5pm」是分享文本残留，**不是发布日期**；本笔记以接口时间戳为准。
- 页面文案（原样）：「最新Anthropic企业Agent实战手册超详细解析 结合我专业FDE 项目经验，带你拆解 Anthropic 最新企业 Agent 实战手册 不管是使用Agent还是对FDE感兴趣都值得一读#Anthropic #claude #openai #FDE #抖音精选App征稿中」；话题 `#Anthropic #claude #openai #FDE`。
- 互动数据（MCP 抓取，实时变化）：点赞 1729、评论 22、收藏 1674、转发 280。
- 评论区：MCP `list_comments` 返回 `total=0`（当前授权身份取不到他人评论）；本笔记未取得置顶评论或作者主页简介之外的补充链接。

## 资料边界（先读）

- 本笔记区分两类内容：**【官方事实】**来自 Anthropic 官方文章原文（已联网读取核对）；**【视频作者解读】**来自抖音视频的高质量文本提取与画面标题卡，是作者结合自身 FDE 项目经验的归纳，不等同于官方原文；**【画面可见、未在官方文章逐一核实】**的企业案例单独标注。
- 视频所说的「手册」经核实为 Anthropic 官方公开网页文章《How Anthropic's engineers turn ideas into AI agents》（2026-12-07，作者 Abby Sticha 及 FDE 团队，Notes from the Field 系列）。**该手册没有附带可下载的 PDF、Markdown 源码包或 GitHub 仓库**；官方页面未附开源许可证，正文版权归 Anthropic。源文件清单、链接与版权边界见 [`assets/2026-12-08_anthropic-fde-playbook-sources.md`](assets/2026-12-08_anthropic-fde-playbook-sources.md)。
- 视频中的模型名称、案例公司名与评测数字来自画面字幕/标题卡；其中部分是作者用于说明观点的举例，官方文章正文并未逐一展开，引用时需注意口径。
- 官方文章链接：https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents

## 核心结论

1. **官方手册本体**：Anthropic FDE（Forward Deployed Engineering，前向部署工程）团队把「一个 Agent 从想法到生产上线」的内部交付方法公开为 **5 个阶段、13 个步骤**，目标是让企业自己的技术与业务团队照着跑通流程；文章强调：原型几天就能搭出来，真正耗时的是 Agent 之外的系统接入、专家评审与风险合规签批。
2. **流程主线**：优先排序（Prioritize）→ 调研与设计（Discover and design）→ 构建、评测并在生产中验证（Build, evaluate, prove in production）→ 上线（Go live）→ 持续运营（Sustain）；每个新用例都在同一平台上从第 1 步重新进入构建循环。
3. **视频作者提炼的三件最值钱、也最容易被带偏的事**（作者解读，非官方章节标题）：
   - **始终盯住事情本身**：先排除常规代码/规则就能解决的问题，开工前书面定好验收标准，上线前用真实生产数据并行验证；
   - **设计阶段与运行阶段是两本账**：调研原型阶段可用高智能云端模型快速验证；运行阶段要按数据安全与单笔成本重估，常见混合部署；
   - **不要迷信一个万能通用大模型打天下**：边界清晰、规则密集、术语集中的专业环节，后训练的领域小模型在准确率、稳定性、响应速度与单次成本上可能更优，通用大模型负责复杂调度与异常判断。
4. **可复用的交付资产**（官方原文）：用例优先排序检查点、MCP 服务器、Agent 运行时、评测集、验收标准框架、运行手册（runbook），以及已经跑过一遍循环的团队——文章明确「一套可复用的流程本身就是与 Agent 同等重要的产出」。
5. **立场提醒**（作者观点 + 官方事实交叉）：官方流程克制平实，但平台与评测环节自然嵌入 Claude 自家工具链；照搬时应把方法论与厂商选型分开，评测方法、验收标准框架可以单独取用，不必全盘采购 Claude。

## 一、官方手册定位与背景【官方事实】

### 1.1 文章解决的问题

- 企业团队几天就能做出可运行的 Agent 原型，但把原型推进到生产环境（尤其受监管行业）要长得多；时间主要花在 Agent 本身之外：Agent 读写系统的接入权限、领域专家（SME）评审输出对错的时间、风险与合规干系人的签批。
- 缺乏统一方法时，各干系人对「Agent 要做什么、需要什么证据才能上线」预期不一致，问题往往在后期才暴露：数据接入缺口、验收标准不断变动、上线前一周才第一次做安全评审。可复用的流程手册让团队提前预判这些步骤、保持推进节奏。

### 1.2 五阶段总览【官方事实】

| 阶段 | 官方名称 | 目标 |
| --- | --- | --- |
| Phase 1 | Prioritize the use case（优先排序用例） | 判断这件事是否「Agent 形态」、是否值得做、组织是否准备好做 |
| Phase 2 | Discover and design（调研与设计） | 调研当前工作如何完成；设计 Agent 架构、Agent 平台与验收标准 |
| Phase 3 | Build, evaluate, and prove it in production（构建、评测并在生产中验证） | 做原型、建评测集、对照评测迭代（hillclimb），搭生产环境并以影子模式并行运行 |
| Phase 4 | Go live（上线） | 基于证据做出 go/no-go 决定并完成上线签批 |
| Phase 5 | Sustain（持续运营） | 推广上线、随信任积累逐步减少人工审核，并指定负责人持续度量 |

### 1.3 十三步清单【官方事实】

| 步骤 | 官方名称 | 要点（据官方文章整理） |
| --- | --- | --- |
| 01 | Prioritize the use case（优先排序用例） | 两个检查点：①是否 Agent 形态（技术 + 商业双视角）；②是否准备好开工。结果分入 Build / Delay / Redirect / Backlog 四个桶 |
| 02 | Discover the use case（调研用例） | 与 SME、工程师开深度访谈，端到端观察现状流程、所用系统与工具；记录基线指标（量、周期、错误率、质量指标）；产出 Agent 需求文档（ARD） |
| 03 | Design the agent architecture（设计 Agent 架构） | 先重构目标流程：哪些步骤取消、新增、流程如何变化；再设计触发、工具、决策点、升级路径，以及子 Agent 与工具的拆分 |
| 04 | Design the agent platform（设计 Agent 平台） | MCP 服务器（连接企业系统）、Agent 运行时（隔离、凭据处理、网络访问）与配套基础设施（容器生命周期、会话状态存储、可观测性）；平台可托管在 Anthropic、第三方或自有基础设施 |
| 05 | Design the acceptance criteria（设计验收标准） | 准确率目标、致命错误清单、人工介入检查点、权限边界、交互方式、业务指标；开工前与签批团队书面达成一致，生产测试前锁定目标 |
| 06 | Build the agent prototype（构建 Agent 原型） | 以 SOP 与 ARD 为第一版规格，组合系统提示词、技能（skills）、工具与知识库；先出原型让 SME 反馈，再在选定运行时上做第一版可用 Agent |
| 07 | Create the evals（创建评测集） | 用 golden dataset（真实案例 + 应有输出）；优先用生产系统快照经 mock MCP 服务器喂给 Agent；冻结输入、匹配生产比例、保留推理依据、版本锁定、留出 held-out 集、约定敏感数据处理方式；把验收标准转成评分器（代码校验或按 SME 评分表的模型打分） |
| 08 | Hillclimb on the evals（对照评测迭代爬坡） | 循环：跑全量集 → 读 trace（工具调用、推理、中间结果）→ 聚类失败模式（先修最常见模式而非最近个案）→ 修改系统提示词/工具/技能并重跑确认无回归；版本化发布；可预设预算与停止规则 |
| 09 | Set up the prod environment（搭建生产环境） | 把 MCP 服务器、容器、运行时从测试环境部署到生产；工具指向生产系统与生产凭据；接入周边系统（工单、案例库、文档库）；实现触发流程、Agent UI、Agent 身份与权限；做生产冒烟测试 |
| 10 | Run in production shadow mode（生产影子模式运行） | 在真实案例上与现有流程并行运行，Agent 输出不生效；SME 用同一评分表给 Agent 与现状流程打分；发现的错误补入评测集并继续迭代；同时度量成本、延迟，暴露测试环境看不到的集成问题 |
| 11 | Finalize go-live sign-off（完成上线签批） | 依据 Phase 2 已约定标准与 Phase 3 已收集证据，记录 go/no-go 决定，取得业务发起人及必要治理干系人签批；常见失败模式：没有单一决策负责人、运营侧未就绪（无负责人、回滚触发条件、受训团队） |
| 12 | Plan the rollout（规划推广） | 决定一次性上线、先上某类案例，还是限时试点；分阶段推广时先上影子模式表现最好的案例类型；人工审核按同样节奏逐步收窄；提前规划在途案例切换与无需开会即可执行的回滚触发条件；培训一线人员并配套变革管理 |
| 13 | Maintain the agent（维护 Agent） | 上线前指定负责人（通常是用例技术负责人 + SME 负责人）；维护运行手册、评测集、提示词与回滚流程；纳入企业既有发布流程；持续抽样 QA、每次变更（含模型升级）跑回归评测、对漂移与单案例成本设告警；流程变更时同步更新 Agent 指令，Agent 决策反哺 SOP |

### 1.4 优先排序的两个检查点【官方事实】

**检查点 1：是否 Agent 形态（先排除更简单的方案）**

- 先问现有 Claude 产品、非 AI 工具是否更合适：预测类任务用 ML 模型，优化类用 OR 求解器，完全确定性流程用普通代码，一次性分类/摘要用单次 API 调用；真实流程通常是多种方案混合，需逐步判断。
- 技术形态清单：编排（跨多步骤、多系统且步骤间需要推理）、判断（需要结合上下文/歧义/政策解读还是固定规则）、可引导性（有无书面 SOP、政策或模板，或几天内能否写出）、输出可验证性（结构化、可检查的报告/申报/抽取/决策备忘）、可定义性（一句话说清触发、输入与完成标准）。
- 商业形态清单：业务价值（成本、周期、产能、收入、风险降低等可度量结果）、量级与频率（计入单案例成本后能否越过 ROI 门槛）、错误容忍度、补偿性控制（人工复核、对账、留痕等分层控制）、持久性（一年后仍有价值，还是短期内会被新模型能力替代）。

**检查点 2：是否准备好开工**

- 系统与环境：源系统与 API 已点名、凭据与网络路径确认、有镜像生产的测试环境；
- 流程知识：现行 SOP、成文决策逻辑、老手凭直觉处理的边缘案例；
- 数据接入：对生产数据的只读访问，最好可快照；
- 人员：有拍板争议案例的业务 DRI、有固定评审时间的 SME、能构建部署连接器的工程师、能扫清障碍的高管发起人，以及准备好改变工作方式的团队；
- 安全与合规：评审路径提前识别并与构建并行启动，而不是拖到上线前。

## 二、视频作者的三点解读【视频作者解读，与官方章节区分】

> 以下三节来自视频口播与画面标题卡，是作者结合一年多 FDE、三十多个企业 Agent 项目经验的归纳；官方文章并未按这三点组织章节，引用时应视为作者视角。

### 2.1 第一件：始终盯住事情本身，按做事工程师的视角直面最容易延期的阻力

- **先排除常规代码就能解决的问题**：能写成规则、确定性足够的流程优先用代码；不要为「写下规则后其实完全确定」的工作硬造 Agent（对应官方 Figure 3：Deterministic vs High judgment 路径对比）。
- **开工前书面定验收标准**：先与相关人员达成一致、明确验收标准、确保标准可执行；避免结果出来后再抬高门槛或临时引入没讨论过的边缘案例（对应官方 Step 05 与 Figure 5）。
- **上线前用真实生产数据并行验证**：影子模式下跟真实业务并行跑，用真实生产数据检验，而不是空口号（对应官方 Step 10）。
- **作者提醒的厂商立场**：官方流程克制平实、一线交付经验真实，但平台与评测环节自然嵌入 Claude 自家工具链；评测方法可以单独拿来用，不加区分地全盘照搬，容易走向「全量采购 Claude」。

### 2.2 第二件：混合模型——设计阶段与运行阶段是两道题

- **背景判断**：客户不会全量购买 Claude API，真实部署多为混合；复杂、高智能环节可用 Claude、Gemini、OpenAI 等云端模型，部分环节配本地模型（视频画面举例 DeepSeek、Kimi K3 等）。
- **设计阶段（调研、原型、建评测）**：调用量有限，目标是尽快验证可行性，用高智能云端模型没问题；这一阶段理清边界、立好评测尺子，成本敏感的企业也愿意为这阶段付费。评测迭代流程对应官方 Step 08：跑全量集 → 读 trace 标记出错步骤 → 聚类失败模式 → 修改提示词/工具/技能等原语。
- **运行阶段**：系统接上后每天成千上万笔业务，是否还要全量打云端需要重估预算；预算厚的企业每个环节都用最好模型也可行，但绝大部分企业绕不过两道坎：
  - **数据安全**：金融、医疗、法律的核心业务数据出不了内网，运行阶段往往只能本地部署；云端模型可参与脱敏后的设计与辅助，难以接触全部生产核心数据；
  - **成本与 ROI**：业务放量或单笔成本过高、投入产出比跌破 1 时通常会重新评估；本地方案性价比往往更高、效率损耗可接受时，企业自然偏向本地（画面举例：本地模型给工单分流——重复扣款→费用核查、忘记密码→账号支持、包裹未到→物流查询）。
- **作者结论**：别把设计阶段好用，直接当成运行阶段全上云。

### 2.3 第三件：专业领域小模型不应被忽略

- **作者观察**：通读官方手册，默认路线几乎是一条很高的通用大模型路线；靠改提示词、接工具、写技能或评测一点点学会专业业务，从厂商利益看合理，但与「靠提示词临时学规则」相比，经过后训练的专业小模型本身就是该领域专家。
- **适用场景与优势**：边界清晰、规则密集、术语集中的任务里，专业小模型准确率与稳定性可能更稳；参数更小、响应更快，可放在企业自己的服务器上，单次成本远低于云端通用模型。
- **分工建议**：在金融核查、医疗文书、法律条款这类场景，核心专业环节上小模型，通用大模型负责复杂调度与异常判断；在数据安全、准确率、长期成本三方面都会更好（画面给出「通用大模型（云端）做调度与异常判断 + 后训练领域小模型（内网部署）做专业环节」的分工示意）。
- **边界提示**：视频画面中出现的具体评测准确率数字（如训练后小模型与 Opus、Gemini 等对照分数）来自标题卡举例，官方文章正文未展开该对比；引用具体数值前应回到原始评测来源核对口径。

## 三、视频画面出现的企业案例【画面可见，未在官方文章逐一核实】

> 以下公司名与成效来自视频字幕/标题卡，用于作者说明观点；官方文章正文未逐一展开这些案例细节，不作为已核实的成效承诺。

| 案例（画面标题） | 画面所示主题 |
| --- | --- |
| Jamf：How Jamf reached 89% active usage in eight weeks with Claude Enterprise in AWS Marketplace | 员工采用率（8 周内活跃使用率） |
| PayPal：Scaling AI for over 12K employees | 企业内推广（超 1.2 万名员工） |
| Smartsheet（工作管理）、幂数宝（零售运维） | 行业落地举例 |
| Salesforce（企业工作流）、GitLab（研发协作） | 企业工作流 / 研发协作举例 |
| Agentforce、ServiceNow AI Agents | 平台选型环节举例 |
| Cyera、NBIM（财富管理）、BMS（药物研发） | 全员推广、金融与医药数据安全场景举例 |

## 四、可复用清单（据官方手册整理，可直接对照检查）

### 4.1 开工前（Phase 1–2）

- [ ] 这件事是否已被现有产品 / ML 模型 / OR 求解器 / 普通代码 / 单次 API 更好地解决？
- [ ] 技术形态五问：编排、判断、可引导性、输出可验证性、可定义性，是否都成立？
- [ ] 商业形态五问：业务价值、量级与频率、错误容忍度、补偿性控制、持久性，是否成立？
- [ ] 准备度五项：系统与环境、流程知识、数据接入、人员（DRI / SME / 工程师 / 发起人 / 采用团队）、安全合规路径，是否就位或有明确日期？
- [ ] ARD 是否覆盖：业务问题与影响、现状流程、Agent 范围、护栏与人工评审、评测与成功标准、安全与治理、角色风险与时间线？
- [ ] 验收标准是否书面约定：准确率目标、致命错误清单、人工介入检查点、权限边界、交互方式、业务指标基线？

### 4.2 构建与验证（Phase 3）

- [ ] 评测集是否贴近生产：生产系统快照、mock MCP、冻结输入、匹配生产比例、保留推理依据、版本锁定、留出 held-out 集、敏感数据处理约定？
- [ ] 爬坡迭代是否按「跑全量 → 读 trace → 聚类失败模式 → 修改原语 → 重跑确认无回归」进行，并版本化发布？
- [ ] 生产环境是否完成：MCP 服务器 / 容器 / 运行时部署、生产凭据与系统对接、触发流程、Agent UI、身份与权限、冒烟测试？
- [ ] 影子模式是否并行运行：同一评分表对比 Agent 与现状流程，错误案例补入评测集，度量成本与延迟？

### 4.3 上线与运营（Phase 4–5）

- [ ] go/no-go 是否有单一决策负责人，运营侧是否有负责人、回滚触发条件与受训团队？
- [ ] 推广方式（一次性 / 分案例类型 / 限时试点）、人工审核收窄节奏、在途案例切换与回滚条件是否明确？
- [ ] 是否指定 Agent 负责人，维护运行手册、评测集、提示词与回滚流程，并纳入既有发布流程？
- [ ] 上线后是否持续抽样 QA、每次变更（含模型升级）跑回归评测、对漂移与单案例成本设告警，并保持 Agent 指令与 SOP 同步？

## 五、官方附加资源【官方链接，仅引用不镜像】

1. Building effective agents（workflows 与 Agent、组合模式）：https://www.anthropic.com/research/building-effective-agents
2. Scaling Managed Agents: Decoupling the brain from the hands：https://www.anthropic.com/engineering/managed-agents
3. Self-hosted Claude Managed Agents：https://platform.claude.com/docs/en/managed-agents/self-hosted
4. Claude Agent SDK overview：https://docs.claude.com/en/docs/agent-sdk/overview
5. Securely deploying AI agents：https://code.claude.com/docs/en/agent-sdk/secure-deployment
6. Writing effective tools for agents：https://www.anthropic.com/engineering/writing-tools-for-agents
7. Define success criteria and build evaluations：https://docs.anthropic.com/en/docs/test-and-evaluate/define-success
8. Demystifying evals for AI agents：https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

## 六、源文件与受限说明

- **手册本体**：官方公开网页文章，无 PDF / Markdown / 代码仓库下载入口；页面未附开源许可证，版权归 Anthropic。本仓库未镜像正文与示意图，仅保留链接与要点转述。
- **视频作者侧附件**：公开画面、简介与可取回评论区未出现课程附件、提示词包、源码或私有文档链接；评论区 MCP 返回 `total=0`，未取得置顶评论。相关文件视为**未公开 / 无法下载**，本笔记不编造其内容。
- **第三方转述**：媒体报道与中文编译稿仅用于交叉核对流程名称与阶段划分，未作为源文件收录。
- 完整清单与版权边界：[`assets/2026-12-08_anthropic-fde-playbook-sources.md`](assets/2026-12-08_anthropic-fde-playbook-sources.md)

## 七、外部交叉来源（访问日期 2026-12-16，非官方，仅核对用）

- TechPlugged — Anthropic shares 13-step playbook for taking AI agents to production：https://techplugged.com/anthropic-playbook-ai-agents-production/
- Banyan Outcomes — Anthropic's Forward Deployed Engineers Publish Their Agent Playbook: Five Phases, 13 Steps：https://www.banyanoutcomes.com/attention/anthropic-fde-agent-playbook-13-steps/
- Tech Bytes — How Anthropic's engineers turn ideas into AI agents：https://techbytes.app/posts/how-anthropics-engineers-turn-ideas-into-ai-agents/
- 搜狐编译稿 — Anthropic 长文揭秘 FDE 企业 Agent 落地 13 步：https://www.sohu.com/a/1111605405_122189055
