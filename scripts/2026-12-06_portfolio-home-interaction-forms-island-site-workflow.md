# 个人主页作品集：5 种记忆点交互形式 + 「小岛主页」从构想到落地工作流

- 作者：黄大飘v2.0
- 链接：https://v.douyin.com/lwqC7Qhvcm4/
- 原视频：https://www.iesdouyin.com/share/video/7713456919440381425/
- 分类：个人网站 / 交互设计 / 作品集主页 / AI 辅助建站 / Vibe Coding
- 风格标签：交互形式盘点、原型先行、3D 场景网站、动效参考、Codex CLI + 工具链
- 关联话题：#OJO #ojodesign #个人网站 #交互设计 #vibecoding
- 解析日期：2026-12-06

## 口播文案（整理版）

做个人主页作品集时，只要有初步构思就可以慢慢落实。视频分享 5 种比较有记忆点的作品集交互形式，并拆解作者本人的「小岛个人主页」制作流程：参考怎么找、动效怎么做、工具怎么调用。

### 5 种有记忆点的交互形式

1. 文件夹交互：以文件夹 / 分类标签组织内容，点击展开不同分类（例：建筑师分类标签式界面 AMERICAN MODERNISM）。
2. 钥匙扣交互：作品或技能像挂在钥匙扣上，可逐个拨动、悬挂展示（例：印尼设计师 WILDY RIFTAN 个人网站）。
3. 翻页交互：页面 / 卡片按书本翻页方式切换内容。
4. 抽屉式交互：内容从侧边抽屉拉出、收起，层级收纳清晰。
5. 场景交互：把主页放进一个完整场景（书架、书桌、电脑、岛屿小屋等），在场景内漫游探索。

### 小岛个人主页落地流程

1. 原型先行：先让 agent 根据初步构思画出原型图，提前判断网站的功能、交互和 UI 是否符合设想；作者在 OJO 平台制作整站原型图，把岛屿布局、页面内容和交互路线梳理清楚。
2. 先做原型的好处：方向更明确，能提前发现不顺畅的地方，减少后期反复修改。
3. 素材生产：先让 AI 生成岛屿参考图；再用 Hyper3D MCP 根据参考图生成 3D 素材（人物划船、岛屿、木屋等）。
4. 模型组装：用 Blender 组装群岛、修整木屋和人物模型。
5. 场景交互与 UI：导入 Godot，实现航行、进屋等沉浸式交互和页面 UI。
6. 工具调度：上述步骤全程由 Codex 调用；视频展示了 Hyper3D MCP、Blender Python API、Godot 三步调用指令，可截图保存。
7. 动效收集：动效是网站的点睛之笔；作者常在 BRIX 和 Minimal Gallery 收集喜欢的动效网站。
8. 技能调用：在 Codex 安装 CLI 后可直接调用相关技能，例如调用动效技能分析并复刻参考网站动效；另有前端开发、视觉与交互调整等技能，帮助项目从构思到实现逐步完善。

## 结构骨架

- 开篇：5 种交互形式案例展示（文件夹、钥匙扣、翻页、抽屉式、场景交互）。
- 方法论：初步构思 → agent 原型图 → 核对功能 / 交互 / UI。
- 案例拆解：小岛主页参考图 → Hyper3D MCP 3D 素材 → Blender 组装修整 → Godot 交互与 UI；Codex 串联调用。
- 加分项：动效参考来源（BRIX、Minimal Gallery）；Codex CLI 技能（动效分析复刻、前端开发、视觉交互调整）。

## 可借鉴点

- 作品集主页先定交互概念（文件夹 / 钥匙扣 / 翻页 / 抽屉 / 场景），再进原型，避免一上来写代码反复返工。
- 3D 场景网站可复用这条链路：AI 参考图 → 3D 生成工具出素材 → Blender 修整组装 → 引擎做交互与 UI。
- 原型阶段就要走通交互路线；动效作为后期点睛，可从优秀作品集中收集、拆解再复刻。
- Codex 承担工具调度角色：素材生成、模型脚本、引擎交互分别对应不同工具调用指令。

## 关键帧 / 配图（临时外链，可能过期）

1. 文件夹交互界面（AMERICAN MODERNISM 建筑师分类标签）：http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c004/77a3c7e8bb2cf3b03a767b800b4c7279?caller=data.search.rank_mm_data&category=0000_0&frame_no=22&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AZ33gTfDbEzZr%2FI%2BOOAgysr49vrc%3D&vf_create_time=1795929148
2. 钥匙扣交互网站（WILDY RIFTAN 个人网站）：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/e2bb4804cbf09831acd60000eb3bf330?caller=data.search.rank_mm_data&category=0000_0&frame_no=141&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AdV%2BE%2F2GKA0Gf2%2B9k3COfU9RxmTY%3D&vf_create_time=1795929148
3. 场景交互主页（书架、书桌、电脑）：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/12086d63e7f8c8ac71a9f848ac73ecb5?caller=data.search.rank_mm_data&category=0000_0&frame_no=318&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3ABSds%2BsmE4PCvZoYIo3xtB9tduqc%3D&vf_create_time=1795929148
4. 多种交互形式缩略图合集：http://image-dy-lq.byted.org/storage/v1/tos-cn-vfp-0015c004/b3b75aef16348457f3f5af72805ff68b?caller=data.search.rank_mm_data&category=0000_0&frame_no=436&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AcguZMEJoEuN1bDeyFrXVW5iilmE%3D&vf_create_time=1795929148
5. 场景交互主页（agent 生成原型图阶段）：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/897bd61c7e43a201a3e0c6310d7f74c2?caller=data.search.rank_mm_data&category=0000_0&frame_no=628&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AOO%2BHXT7uzT342QzktNDXJFDimh8%3D&vf_create_time=1795929148
6. 小岛主页原型图（岛屿布局与交互路线）：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/2220d4cc47e4d5345afa2feff673f09d?caller=data.search.rank_mm_data&category=0000_0&frame_no=747&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AoylG3YFbNi8HOcQGUmVAT7mGH3A%3D&vf_create_time=1795929148
7. OJO 平台生成原型图（岛屿布局 / 页面内容 / 交互路线）：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/b920ed17b3a735ff483f351ea896d9f4?caller=data.search.rank_mm_data&category=0000_0&frame_no=924&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3A2QnFQwVUZyAx1RzFdTBEoT6tpNE%3D&vf_create_time=1795929148
8. 原型图：梳理岛屿布局与交互路线：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/ac28a6e1a1c1f1f4cf61e961007fdbb7?caller=data.search.rank_mm_data&category=0000_0&frame_no=1042&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AzkvwinwHQMQ3YFk7Bbcd4vfMg8o%3D&vf_create_time=1795929148
9. AI 生成岛屿参考图（多岛屿与木屋）：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/4520ac470b30816f16393f1d909b6ace?caller=data.search.rank_mm_data&category=0000_0&frame_no=1338&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AG02Q4qknFdp6vqiJ%2FM4B44CM%2FNc%3D&vf_create_time=1795929148
10. Hyper3D MCP 生成的 3D 素材：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/444dd185ecae47f0b7d8dd73fabf4c2d?caller=data.search.rank_mm_data&category=0000_0&frame_no=1530&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AyTctRNhyKtsXM0dwAyN8CgtZ9Rg%3D&vf_create_time=1795929148
11. Blender 中组装修整的 3D 模型：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/61d3ea822ba3a049ca29590abca5a2c1?caller=data.search.rank_mm_data&category=0000_0&frame_no=1618&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AleYuBGrio1CUH9j4ehNBIYx3I2w%3D&vf_create_time=1795929148
12. Godot 沉浸式交互场景：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/0a2d6a31dee30a9e386597b7fc7e1424?caller=data.search.rank_mm_data&category=0000_0&frame_no=1737&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AEWh8QZGbHRgPH7G19HSEzGpmkGI%3D&vf_create_time=1795929148
13. Godot 交互场景（航行 / 进屋）：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/dcbb9db641f11a91af7f27a76d6cce0a?caller=data.search.rank_mm_data&category=0000_0&frame_no=1825&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AaGoeAwlpkoTbDTwOK755%2F2D3vME%3D&vf_create_time=1795929148
14. Codex 三步调用指令（Hyper3D MCP / Blender Python API / Godot）：http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c004/88a26dc78f0d8ec91c2341125ad64481?caller=data.search.rank_mm_data&category=0000_0&frame_no=1914&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3ACXp%2B%2FH7X%2Fmqm39rOP7mVZWZwEb4%3D&vf_create_time=1795929148
15. 动效网站合集：http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c004/8f53cfae745be5191124511666c83cae?caller=data.search.rank_mm_data&category=0000_0&frame_no=2032&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3Aa9raUuT4FcIgYkSpewBzmtTFuDw%3D&vf_create_time=1795929148
16. BRIX / Minimal Gallery 动效参考：http://image-dy-lq.byted.org/storage/v1/tos-cn-vfp-0015c004/3ec1468072a5f523ab6ed2b3d4bd7e07?caller=data.search.rank_mm_data&category=0000_0&frame_no=2121&provider=aweme&rc=QGkzPG5zczlycHVmMzNsaTM1QGEjMnJnYTJkNDMyYS0tZC01c3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827465236%3AR6DK497BMHLPdHPxmk1gDad4YiI%3D&vf_create_time=1795929148

## 备注

- 口播模糊词对应：hyper三dmcp = Hyper3D MCP；goldot = Godot；brick = BRIX；minimalgallery = Minimal Gallery；欧洲平台 = OJO。
- 调用指令原文以视频画面截图为准，文本接口未抓取到指令正文。
- 互动数据：点赞 1861、收藏 731、评论 15、转发 98。
