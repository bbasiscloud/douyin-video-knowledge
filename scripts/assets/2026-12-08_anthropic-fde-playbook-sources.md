# 源文件清单与版权边界 — Anthropic 企业 Agent（FDE）实战手册

- 整理日期（访问日期）：2026-12-16（Asia/Shanghai, UTC+8）
- 对应笔记：[`../2026-12-08_anthropic-enterprise-agent-playbook.md`](2026-12-08_anthropic-enterprise-agent-playbook.md)
- 关联抖音视频：`7716873368233921835`（作者：大森如是说）

## 1. 结论：本次未下载可再分发的源文件

视频所说的「Anthropic 企业 Agent / FDE 实战手册」经核实是 Anthropic 官方公开发布的一篇**网页文章（HTML 博客）**，**没有附带可下载的 PDF、Markdown 源码包或配套 GitHub 仓库**。文章页面与各附加资源页均为公开免登录可读，但页面**未附开源许可证（如 MIT / Apache-2.0 / CC BY）**，正文版权归 Anthropic 所有。

依据本仓库来源合规边界（不镜像版权状态不明的全文、不绕过登录/付费/授权），本次：

- **未把官方文章全文或配图复制进仓库**；
- 仅在本清单中保留原始链接、作者/组织、资源类型、访问日期与许可证状态，供回溯核对；
- 视频作者（大森如是说）本人未在公开画面、简介或可取回的评论区中放出任何课程附件、源码压缩包或私有文档链接。

## 2. 官方主资源（手册本体）

| 项目 | 内容 |
| --- | --- |
| 标题 | How Anthropic's engineers turn ideas into AI agents |
| 组织 / 作者 | Anthropic（Claude）；正文作者 Abby Sticha，贡献者 Giorgio Demarchi、Alex Paris、Garvan Doyle、Joe Sweeny、Alena Fedorenko 及 Anthropic FDE 团队 |
| 所属系列 | Notes from the Field（前向部署工程 / FDE 一线部署实践） |
| 发布日期 | 2026-12-07（页面标注 Date: December 7, 2026；阅读时长约 28 分钟） |
| 原始链接 | https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents |
| 资源类型 | 公开网页文章（HTML）；无独立 PDF / Markdown / 代码仓库 |
| 访问状态 | 免登录、HTTP 200 可读；未要求付费或授权 |
| 许可证状态 | **未在页面找到开源或知识共享许可证声明；默认版权归 Anthropic，禁止未经许可的全文再分发。** 本仓库仅链接引用，不镜像正文 |
| 下载动作 | 无（不保存正文快照与原图；流程示意图 Figure 1–6 版权同属 Anthropic） |

## 3. 官方附加资源（文章 Additional resources 列出，均为公开文档/研究页）

| # | 标题 | 链接 | 类型 | 许可证状态 |
| --- | --- | --- | --- | --- |
| 1 | Building effective agents（workflows vs agents 与组合模式） | https://www.anthropic.com/research/building-effective-agents | 研究文章网页 | 公开可读；无开源许可证声明，版权归 Anthropic，仅链接引用 |
| 2 | Scaling Managed Agents: Decoupling the brain from the hands | https://www.anthropic.com/engineering/managed-agents | 工程博客网页 | 同上 |
| 3 | Self-hosted Claude Managed Agents（在自有基础设施运行托管 Agent） | https://platform.claude.com/docs/en/managed-agents/self-hosted | 官方产品文档 | 文档版权归 Anthropic；仅链接引用 |
| 4 | Claude Agent SDK overview | https://docs.claude.com/en/docs/agent-sdk/overview | 官方 API 文档 | 同上 |
| 5 | Securely deploying AI agents（沙箱、凭据、网络访问控制） | https://code.claude.com/docs/en/agent-sdk/secure-deployment | 官方开发文档 | 同上 |
| 6 | Writing effective tools for agents（Agent 工具设计） | https://www.anthropic.com/engineering/writing-tools-for-agents | 工程博客网页 | 同 #1 |
| 7 | Define success criteria and build evaluations（验收标准转评测） | https://docs.anthropic.com/en/docs/test-and-evaluate/define-success | 官方 API 文档 | 同 #3 |
| 8 | Demystifying evals for AI agents（Agent 评测方法参考） | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | 工程博客网页 | 同 #1 |

## 4. 未纳入仓库的内容与原因

| 内容 | 状态 | 处理 |
| --- | --- | --- |
| 官方手册文章全文 / Figure 1–6 示意图 | 公开可读，但无开源许可证、版权归 Anthropic | 不复制进仓库；笔记仅转述要点并标注「官方事实」，链接见第 2 节 |
| 官方附加资源正文 | 同上 | 仅保留链接与一句话定位 |
| 视频作者的课程附件、提示词包、源码、私有文档 | 公开画面、简介与可取回评论区**未出现**下载入口；评论区 MCP 返回 `total=0`（授权身份取不到他人评论） | 不编造文件；笔记中标注「未公开 / 未取得」 |
| 第三方转述（媒体报道、中文编译稿） | 仅作交叉核对，不作为源文件收录 | 链接列在笔记「外部交叉来源」，不下载 |

## 5. 若后续需要正式复用官方内容

1. 以官方页面当前的版权条款 / License 声明为准（页面可能更新）；
2. 引用大段文字或重绘示意图前，先取得 Anthropic 书面许可；
3. 官方 SDK、示例代码如另行标注开源许可证（如 GitHub 仓库内 LICENSE 文件），再按该许可证条款保存与署名；本清单第 3 节未发现随附代码仓库。
