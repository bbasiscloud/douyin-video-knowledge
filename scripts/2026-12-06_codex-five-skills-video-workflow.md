# 5 个 Skill 实现 Codex 视频全流程：AI 剪辑工作流拆解

- 作者：bobo玩AI
- 链接：https://v.douyin.com/eVgF7eUDGUI/
- 原视频：https://www.iesdouyin.com/share/video/7690181737237761315/
- 分类：AI 剪辑 / Codex 工作流 / Skill 编排 / 视频自动化生产
- 风格标签：分镜规划、语音转写时间对齐、口播粗剪、调色、字幕生成、动效增强、素材包装、成片渲染
- 关联话题：#vibecoding大赏 #ai新星计划 #AI剪辑 #干货分享 #AI教程
- 解析日期：2026-12-06

## 工作流总览

把素材（口播稿、A-roll、B-roll 等）导入后，由 5 个 Skill 分工完成粗剪、口播处理、画面、调色、配音、动效、字幕、音效等环节；Skill 与配套提示词共同构成完整 AI 剪辑工作流。

流程对应动作：**想（分镜）→ 听（转写对齐）→ 剪（粗剪调色）→ 动（合成渲染与动效增强）**。

## 五个 Skill 分工

### 1. HyperFrames —— 分镜规划（想）

- 输入：口播稿、A-roll、B-roll 等素材。
- 职责：根据脚本和素材，整理整条视频的分镜方案；包含分析脚本与匹配素材两个环节。

### 2. Whisper —— 语音转写与时间对齐（听）

- 把 A-roll 中的口播识别成文字；
- 将每一句话准确对应到时间轴；
- 生成带时间戳的逐字稿，供下一步对齐 B-roll 素材。

### 3. video-use —— 口播粗剪与画面处理（剪）

- 根据逐字稿对照原版脚本；
- 自动定位并剪掉停顿、口头禅、说错、重复的内容；
- 对 A-roll 进行画面调色；
- 输出一版粗剪视频。

### 4. Remotion Agent Skills —— 动画合成与视频渲染（动）

- 承接粗剪后的视频生成字幕；
- 按前面整理好的分镜，把文字、图片及必要素材加到对应时间点；
- 完成基础动画与最终视频渲染。

### 5. video-shotcraft —— 镜头与动效增强（动）

- 进一步优化动效，根据不同脚本内容生成更合适的动画效果；
- 可把原本普通的动态截图、网页或录屏，包装成更有层次、更有节奏的动态画面，提升视觉吸引力。

## 可借鉴点

- 按剪辑动作拆分 Skill：规划、转写、粗剪、合成、增强，职责边界清晰，便于在 Codex / agent 工作流中串联。
- 转写逐字稿带时间戳，是后续 B-roll 对齐、字幕生成和粗剪定位的基础数据。
- 粗剪阶段先处理口播冗余（停顿、口头禅、错误、重复）并调色，再进入动效与合成。
- 动效 Skill 不只做运动，还承担普通截图 / 网页 / 录屏素材的层次化包装。

## 关键帧（临时 CDN 链，会过期）

1. 5 个 Skill 围绕 Codex 的架构图：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu8CBBD666ZNE3GYFSrBHAAFVzANQBmAAIp9gr1oPRboS2YkQdAAAAAAAAyIVQzQDU0QVREhUNP10NHJUUAsaD6T0GqkNG5BAAAAAAAAAAAAAAAAAAAAA4cjeHnyYAyAgeEVzANQBmk1QcbgVItGcAAUUND0AFYCAec881256a413630cdaa522a1a7cc903b?caller=data.search.rank_mm_data&category=0000_0&frame_no=22&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3A1IN0W4MoC6B3X4ebultcDjk6%2BkA%3D&vf_create_time=1790508623
2. AI 剪辑工作台：素材导入界面（口播稿.docx、A-roll、B-roll）：
   http://image-dy-lq.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuEA841908s4wQs9fzQOCAQKqmBagCMBAQS7BFh6uo2QlsxojeBAAAAAAAGJUSGJ0V0cFSZNERGVTSQJUUAkMG3F1GqkNGTAAAAAAAAAAAAAAAAAAAAAA1HcGZnaUzCAAQR1MQDUgJs4wQs9fzQOCAQKqmBagCMBAf88172ab1dda6c3d7d7099e4b78fe774?caller=data.search.rank_mm_data&category=0000_0&frame_no=141&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AxFlwi90NVRdHGOdPrn8G437EINI%3D&vf_create_time=1790508623
3. 工作台素材与配音 / 字幕 / 音效选项：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuDF1FD060Hn76jUUMepQAQKqmBagCMBAQS7hFZcoo2Qlsx4MOBAAAAAAA3UTT14ETTNDVRRDNNdENWFUUAAWPDF1GqkNGNAAAAAAAAAAAAAAAAAAAAAAmpInmjaJRdCAHR1MQDUgJHn76jUUMepQAQKqmBagCMBAd0b54eeba943fc4d0527d399063ae053?caller=data.search.rank_mm_data&category=0000_0&frame_no=259&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AOukQiXk8vdEvvR7QBfxugkDOALQ%3D&vf_create_time=1790508623
4. 自动处理完成，成片.mp4（1920×1080）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu0CCB4654creYP4thLsFAAKqmBagCMBAQU7hbWv9k2QlsxA1hBAAAAAAAaVlRORlWOJ1SDRVUGRzNOFUUAUdwtn0GqkNGfAAAAAAAAAAAAAAAAAAAAAAgCAAAAAAAAoCBGBgA4u3ezt6xeg3GuwWAAooaGoBKwEAA421206adb4c583f9effac5e23a3e7657?caller=data.search.rank_mm_data&category=0000_0&frame_no=348&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3A6Qkn5rCtmturEqCIS56dwSr5Ek4%3D&vf_create_time=1790508623
5. 评论区求教程留言界面：
   http://image-dy-lq.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuCE8CA547Xyl7FZqF5eEAAKqmBagCMBAQS7B0bz9k2QlsxYG8AAAAAAAAy00MysUNIt0VTdjQLlkSSFUUAw9Qun0GqkNGOAAAAAAAAAAAAAAAAAAAAAQKw59QtD5NNAASR1MQDUgJXyl7FZqF5eEAAKqmBagCMBAfa7e1217a03aeb74e409c173996913c9?caller=data.search.rank_mm_data&category=0000_0&frame_no=466&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3A1QHlkQndgQwnCHrizEeC27fGDTg%3D&vf_create_time=1790508623
6. 5 个 Skill + 提示词架构图：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu00B6C53EZNE3GYFSrBHAAFVzANQBmAAIp9wogIeh2Qlsx4SFBAAAAAAAyIVQzQDU0QVREhUNP10NHJUUAYkDiP0GqkNGPAAAAAAAAAAAAAAAAAAAAAA4cjeHnyYAyAgeEVzANQBmk1QcbgVItGcAAUUND0AFYCAf28a336ccc480e20ab488dfa1c1625d5?caller=data.search.rank_mm_data&category=0000_0&frame_no=688&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3A8xbSCBZtZgBarJa52i%2FALJo%2FoY8%3D&vf_create_time=1790508623
7. 5 个 Skill 功能总览介绍：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu17D3D422mmIsHgYhWLGAAFVzANQBmAAIp9AFptjRboS2YYdkAAAAAAAAFdEWLl1RRlUNCZjWQh1SKJUUAkxO7Y0GqkNGnAAAAAAAAAAAAAAAAAAAAAwfcddDPvyzuCAkiqZgGoATMNRYPAxCtWMAAKqmBagCMBA2a432c200659f46cf758ec505198d389?caller=data.search.rank_mm_data&category=0000_0&frame_no=895&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3Ar%2FVpbEcaSfjy04CbeLSjir4dOKI%3D&vf_create_time=1790508623
8. HyperFrames 分镜规划界面（分析脚本 / 匹配素材）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu159D42296r447Gwv7sPAAFVzANQBmAAIq9QGxdxSboS2Y09cAAAAAAAAIVkNzUjWVt0SBRFRIZlMPFUUAsBOXs0GqkNGGBAAAAAAAAAAAAAAAAAAAAwgAKCen1bNCCmAitZgGoAT0Xxx3NgfuzeBAooaGoBKwEAA64c8b1c027def1a87f25b55194bb8bab?caller=data.search.rank_mm_data&category=0000_0&frame_no=1131&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AMjAcDjYno7wvtS%2FboaHCsqAnvDM%3D&vf_create_time=1790508623
9. HyperFrames 分镜规划第二帧：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu0CD84F86vpDtF8aR07OA7FVzANQBmAAIp9wvs1fj2QlsxI1ABAAAAAAANNTUWt0MYFlTZpFWLJEUHFUUA0cG9foNUJbMKCAAAAAAAAAAAAAAAAAAAAg60BP5RGJayDAgiqZgGoATemO0WwrFRv7AsXUND0AFYCA66496473e3fd364b04d8f1464633cccc?caller=data.search.rank_mm_data&category=0000_0&frame_no=1219&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AGI2HylAzzbdodatyq%2F2eDvLvs6I%3D&vf_create_time=1790508623
10. Whisper 语音转写与时间对齐（逐字稿 + 波形图）：
    http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuAF7D9E68t0TTbYDHDfCAQKqmBagCMBAQS7hz4wGp2Qlsx4QIBAAAAAAAIZ1VyoUULNVNOVjMMFlR3EUUAg641I1GqkNGUAAAAAAAAAAAAAAAAAAAAAgsFfGhkTkilGgeEVzANQBm0SPNthNcM8FAgUUND0AFYCA2ea1022db626797b69ae95332d47d905?caller=data.search.rank_mm_data&category=0000_0&frame_no=1456&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AvUW8x4ru%2BnhbJrWNn%2BEd%2BbyaT08%3D&vf_create_time=1790508623
11. Whisper 转写第二帧：
    http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuEDAAD81EIaCjXgkBa3LAOFVzANQBmAAIp9Q7KrBUboS2YIVlAAAAAAAAXdlUTR0MPRUNJZDWJNkSPJUUAEfJ1AqNUJbMODAAAAAAAAAAAAAAAAAAAAA5udrZUGXxRHAkiqZgGoATQ0EGvAJD0uXAcKqmBagCMBA6edac4b93d82cfaae942bb1bc5822b7c?caller=data.search.rank_mm_data&category=0000_0&frame_no=1560&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AEnmt47Z10zuRqfgZh88Q3DfUcwA%3D&vf_create_time=1790508623
12. video-use 口播粗剪界面（逐字稿对齐 A-roll，定位多余口播）：
    http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGu1F0398F4VAAAAAAAAAwNCMCABwdv9DAIp9wDfxSp2QlsxYiQBAAAAAAAHxkQFRjTSRENYJjNNJkMOJUUAMXGWK1GqkNGeCAAAAAAAAAAAAAAAAAAAAgjCocWTwPS1EAgiqZgGoATqAAAAAAAAAgbEYEACg7e2PAd919885834d49e9bbe4295156f7018a3?caller=data.search.rank_mm_data&category=0000_0&frame_no=1767&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3AoLdHIh9SH%2F72tpMkzB%2FZbU58Luc%3D&vf_create_time=1790508623
13. video-use 粗剪第二帧（保留内容拼接）：
    http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c003/BGuEC45804DfhpsQofbbSrAAUUND0AFYCAgo2D0iQUPthKZjR0ZCAAAAAAAOZ0VzYFNIhVQL9EVNdUWLJUUAIEHP90GqkNGcAAAAAAAAAAAAAAAAAAAAAQPD0CNRbQfWHAkiqZgGoATeDTZhQf32kWBAooaGoBKwEAA3d3ec5174e85ed1e20d7596ae4b82f25?caller=data.search.rank_mm_data&category=0000_0&frame_no=2002&provider=aweme&rc=QGkzdmg2bjlyaWlkMzM0aTMzQGEjMmZsZDJka29wYS0tZC1hc3M%3D&session=frame_cut&sgw_caller=data.search.rank_mm_data&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1822046268%3A55iNnX8H0BXvK7shG%2FVpE%2FogT%2BM%3D&vf_create_time=1790508623

## 备注

- 口播转写中 "video-use / videouse" 为同一 Skill；"video short craft" 对应 video-shotcraft；"必要" 结合上下文应为"素材"，具体以原视频界面为准。
- 配套提示词模板在视频评论区 / 简介位置，本 md 未单独复制模板全文。
- 互动数据：点赞 14031、收藏 14697、评论 133、转发 3038。
