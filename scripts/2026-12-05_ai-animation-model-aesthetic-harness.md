# [AI 动画教学 01] 模型 / 审美 / Harness 一次讲透

- 作者：粉猫FAster
- 链接：https://v.douyin.com/y_nVe-bxzwc/
- 原视频：https://www.iesdouyin.com/share/video/7713888387270282550/
- 分类：AI 动画 / 动效设计 / 模型选型 / Harness 与 Skill / 教学系列
- 风格标签：系列教学、概念拆解、模型对比、能力分层、流程复盘、迭代沉淀
- 关联话题：#AI动画 #AI视频 #动效设计 #AI教程 #干货分享
- 解析日期：2026-12-05

## 口播文案（整理版）

**开场：问题引入**
最近 AI 做的动画很火，但需要弄清它怎么做：为什么自己做的动画不流畅、AI 味重，别人的却丝滑。从零开始的 AI 动画教学第一条，先提升整体认知。做出舒服、流畅动画最重要的三点能力：**模型能力、审美、Harness**。

**一、模型能力：实现能力 ≠ 理解能力**
模型能力指模型的审美/理解能力，而不是代码能力。需要区分两种概念：
1. 模型能不能实现你脑子里的动画（按指挥写出想要的动画）；
2. 模型能不能主动理解你脑子里的动画（尽可能少的指挥下写出想要的动画）。

代码能力对应实现能力；常说的模型审美能力对应理解能力。好模型不需要用户写一大段 Markdown 再阅读执行，理想情况是读一句简短提示词就能生成优美动画。

**对比与"省心"标准**
以一比一复刻需求为例：原视频相当于无限详细的 Markdown 文档，记录了想要的效果；模型只需发挥复刻能力，无需发挥审美理解。现实生产中提示词不可能写这么详细；多轮打磨虽总能完成动画，但要耗费大量时间反复沟通。
按"省心能力"（少指挥即可出片）重新排位：
- Claude：作者强烈推荐，理解/审美能力领先。
- Gemini：发散创意能力强，交流舒服；审美略逊于 GPT 一档，差距不大。
- GPT 6.2 Astra：听话老实、代码能力强，但审美较差；套餐额度与重置限制存在不确定。
- 国产模型：与第一梯队有差距；作者使用较少，未展开评价。

**二、你的审美**
目前模型生成的动画普遍 PPT 味重，主要来自训练语料的平均化：模型为达到多数用户接受门槛，输出大众化、偏枯燥的结果。应对方式是对视频做个性化微调，打破大众味。需要学习构图、配色、速度、曲线、镜头元素衔接，并观察大师作品。审美无法只用自然语言描述，需要日常大量积累和感受；随模型能力提升，人与大师的差距在缩小，做出不错的作品问题不大。

**三、Harness**
简单关系：**模型 + Harness = Agent**；模型之外的部分可粗暴理解为 Harness。视频制作中，作者把 Harness 分为**环境**和 **Skill**。

**环境四档（按模型代码自由度从高到低）**
1. 纯代码（传统 HTML / CSS / JS 等）：模型自由度最高，但产出更像网页、不像视频。
2. Hyperframes：自由度稍高，产出更偏向视频。
3. Remotion（口播记为 remote）：动画用 React 代码实现；React 会限制模型自由发挥，但结果复用性更好、产出偏视频。
4. 传统 AE / Blender / PR 等：把更多编辑权力移交给用户。

选型建议：
- 想要一点动画感、又懒得自己上手做动画 → Hyperframes。
- 想让 AI 发挥最大自由度和实力 → 纯 HTML / CSS / JS 路线。
- 动画经常复用同一模板、不频繁多变 → Remotion。
- 审美远超当前 AI、想要更强驾驭感 → 传统 AE / PR / Blender 路线。

**Skill**
可粗暴理解为提示词书架模型：模型可自由读取书架上的书；书中保存动画提示词，支持多轮动画迭代。
迭代循环：AI 生成动画 → 人用审美找出不满意处 → 让 AI 改正 → 把经验沉淀成 Skill → 下一片段更快生成；多轮往复后 AI 越来越理解个人意图，产出符合个人审美风格的动画。

**音频处理**
LLM 无法读取声音，只能用两种方法：
1. 借助合成器、用代码生成音效：对画面节奏把控更好，但音色受限。
2. 使用现成素材包、波形对齐：音效丰富；缺点是模型听不到音效，只能通过音效名称和波形判断，音效选择与节奏把控较差。两者各有优劣，按接受程度和使用习惯选择。

**本片制作流程复盘**
1. 文案：人工先写，AI 实时辅助检查。
2. 配音：人工完成。
3. 配乐：按个人喜好选择。
4. SRT 字幕：人工对口播节奏。AI 听不到声音，靠字幕出现时机把控视频节奏，因此时间轴需要人工对齐。
5. 生成视频动效：先出一版；不满意处逐条告知 AI 纠正；纠正后沉淀为 Skill，供下一片段复用，依次往复。
6. 添加视频音效。
7. 在编辑器中把 AI 生成的视频拼接、微调，合成最终成片。

**后续方向**
作者计划逐帧分析 AI 动画：哪些地方处理得好、哪些不好，以及是什么让动画优秀或显得土；进阶教学持续更新。

## 结构骨架

三点能力：模型能力（实现 vs 理解/审美）、个人审美、Harness。
模型：以"省心"为标准比较；复刻场景依赖详细参考，生产场景依赖简短理解。
审美：语料平均化导致大众味；靠构图/配色/速度/曲线/镜头衔接与日常积累。
Harness = Agent − 模型；分环境 + Skill。
环境四档：纯代码 → Hyperframes → Remotion → 传统 AE/Blender/PR；按自由度、复用性、驾驭权选择。
Skill：提示词书架；生成—挑刺—改正—沉淀 Skill 的迭代闭环。
音频：代码合成（节奏好、音色受限）vs 素材包波形对齐（丰富、判断靠名称波形）。
流程：文案 → 配音 → 配乐 → SRT 对节奏 → 动效迭代沉淀 Skill → 音效 → 剪辑拼接成片。

## 可借鉴点

- 选型前先分清需求是"复刻已有参考"还是"简短提示词自由生成"，二者对模型能力要求不同。
- 环境路线的核心权衡：模型自由度 / 产出视频感 / 模板复用性 / 用户驾驭权，四者不可同时拉满。
- Skill 价值在于把单次修改经验沉淀为可复用提示词资产，提升后续片段生成效率。
- 字幕时间轴由人工对齐，是 AI 控制视频节奏的关键桥梁；音频素材受模型听觉能力限制。
- 审美部分属长期积累，记录时与可操作的工具/流程部分分开。

## 关键帧（抖音临时 CDN 链，会过期）

1. 模型能力对比示意：左侧代码能力=实现能力，右侧审美能力=理解能力：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c005/BGu40D03EF8smJrABtyOkCAAFVzANQBmAAIq9QIiD2utoM7Y4ttAAAAAAAADtkNGtkNINEV30kTEVzQCJUUCBwviC2utoM7YACAAAAAAAAAAAAAAAAAAAAAMVBYjWuN7bGA9EVzANQBmwamsCE0K7QKAAUUND0AFYCA17d78f0528a311016158307ed8672411?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=46&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AgNyXQwOwELfToA8yfKj4TI8b4Z8%3D&vf_create_time=1796032649
2. 三点能力引入（绿色线条三节点）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c005/BGuC7678D0DmceCKADf8J0AgUUND0AFYCAgo2DM6yfeULKzOG3NDAAAAAAAKdzTXhFNXNTT2cFUCtUTBFUUA87e97pWUmdMeEAAAAAAAAAAAAAAAAAAAAAkeSdfDnsXkuA0TUND0AFYiJnXQBY4znQDASR1MQDUgJAAbecdbe2af803066974b6b671c9b47820?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=3061&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AbT6osRPUNC2CL1ll86M%2BSaF5Do0%3D&vf_create_time=1796032649
3. "能不能实现 / 能不能主动理解"对比：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c005/BGu9C15BD94llbjOlifw7fA0TUND0AFYCAgs2DT04nD1iysjxxQCAAAAAAAGJFUPd0UUV1TDtkVQFkQzIUUCBgpH95QtoM7YUAAAAAAAAAAAAAAAAAAAAAAuo0KfnUiuGEAQKqmBagCMpscb0pU8DvfDQPR1MQDUgJAA6e9c31feed9b6f4d0bc30a3ad6fe5693?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=6046&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AmY%2FFlzpODHsRHxyUViajXGe%2B8YQ%3D&vf_create_time=1796032649
4. 原视频 = 无限详细 Markdown vs 一句简短提示词对比：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c005/BGuF417C682TZ3ebWhACYGAAKqmBagCMBAQS7hOeOrfpFlZHjLoEAAAAAAAFVzUEh0QaNkNJRDSNhUWVFUUAMZusenWUmdMaCAAAAAAAAAAAAAAAAAAAAA3q3AGm3rHSFgeEVzANQBmMld73sCBEwMAAUUND0AFYCAf2c51d0358b5595144e4873c32030c12?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=9061&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3Ahi5HulGagB%2BxJ7B2Z1xh2rDq26o%3D&vf_create_time=1796032649
5. 模型 + Harness = Agent 关系示意：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c005/BGu4A943AFE5bexg4A3yceAgUUND0AFYCAgk2DC5yy40iysjR5sBAAAAAAACZjRIRFUHZDTVNERIdUTLFUUAYDeVGnWUmdM2DAAAAAAAAAAAAAAAAAAAAgomR4k4O84PHAgiqZgGoATy38xg4A3yceAgUUND0AFYCA931bf11be046e7540f55b386b0fba12f?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=23987&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AWTazzRPMAJgPdBHbwhFj82zagT0%3D&vf_create_time=1796032649
6. 环境路线选型示意：Remotion / Hyperframes / 控制 AE·PR / 纯代码动画：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c005/BGu554E896EZF9eNEW2v6XAQKqmBagCMBAQQ7hUnYWgbRZ2xAv7AAAAAAAAQJVRNNFVBRDT3gkUPtkVCFFAzIssA3iysjRSAAAAAAAAAAAAAAAAAAAAAAfqh08DUm62BAooaGoBKwksieeNEW2v6XAQKqmBagCMBAe62cedb4d00749c10a57e204dc8f4d00?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=25493&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3A9PqY72oxXnYZwTqxOBc4iLTd3mw%3D&vf_create_time=1796032649
7. 人类审美 × Skill 认知飞轮（找出不满意 → 精准修改 → 沉淀）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c005/BGuAC155B14NoR4UNh5ziCAAFVzANQBmAAIp9gaee6z0iysjhSXCAAAAAAAGZ0SHtUNWR0QWN0NMdjR2EUUAoqrrPTLKzOG2BAAAAAAAAAAAAAAAAAAAAAf17L4BCXkbBAkiqZgGoATaQjwpaCznFFAAKqmBagCMBA78a29c0d250cd0b127c12878d8449b93?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=32972&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AuOCcPMOGlLLqUDoF8ysMCk1brMg%3D&vf_create_time=1796032649
8. 两种音频处理对比：合成器代码生成 vs 素材包波形对齐：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c005/BGu30886DB5Dnifgtmn00CAAKqmBagCMBAQS7BRIXWxaRZ2xIVMBAAAAAAAUtkMPhlV1QERWNjQOt0NDFUUAoowyKWLKzOGnAAAAAAAAAAAAAAAAAAAAAQgg9zaIOhvuAQPR1MQDUgJDnifgtmn00CAAKqmBagCMBA6ece102e71431392dafdfa7d16b72fdd?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=35987&provider=aweme&rc=QGlqaDtrbjlybm1mMzM0aTMzQGEjL2I1MjJkcy4zYS0tZC0vc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827570161%3AtAEfLkpVz4NCquaR5zz1xUNh1ac%3D&vf_create_time=1796032649

## 备注

- 模型名、套餐与额度评价来自作者口播；选型结论以作者流程演示为准，实际以当前模型版本与官方套餐为准。
- 视频中涉及的贬损性口语表达未收录；记录只保留能力分层与流程事实。
