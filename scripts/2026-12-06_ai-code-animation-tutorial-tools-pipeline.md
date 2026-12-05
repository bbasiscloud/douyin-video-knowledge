# AI 代码动画保姆级教程：原理、工具选型、提示词模板与出片流程

- 作者：迟迟
- 链接：https://v.douyin.com/q7KHgE3_1ro/
- 原视频：https://www.iesdouyin.com/share/video/7714211995867680019/
- 分类：AI 动画 / 代码动画 / 动效工具链 / 教程拆解
- 风格标签：网页动效、Canvas 粒子、p5.js 手绘、WebGL 着色器、Three.js 3D、Manim 数学动画、Blender+Python、Remotion / HyperFrames、FFmpeg、提示词模板
- 关联话题：#AI #代码动画 #AI动画 #AI教程 #Remotion
- 解析日期：2026-12-06

## 一、底层原理：代码动画怎么生成视频

视频本质是每秒快速闪过几十张静态图片。AI 代码动画分三步：

1. **写网页**：AI 像写网站页面一样，先写出一个会动的网页。
2. **后台连拍**：在电脑后台运行网页；按 30 帧 / 秒计算，每秒截 30 张图；一分钟视频约需 1800 张图。
3. **打包出片**：打包工具把图片按顺序串成视频，再配人声和背景音乐，完成成片。

## 二、成片质感的两个核心

### 1. 画风与形象

- 整套视频的配色、排版、光影质感、角色形象直接决定质感。
- 让 AI 从零设计画风和角色对小白困难，容易反复返工、消耗时间和 token。
- 新手建议直接使用现成风格组件或角色模板做二次加工。

### 2. 动作与节奏

- 代码动画的动作底层是数学函数和物理规律：小球沿心形轨迹运动、带弹性跳起等，都可由公式和函数曲线算出；使用者不必自己懂数学，把动作描写得越具体，细节越完整。
- 高级感不只看单个元素：元素出场顺序、停顿、呼吸感、镜头切换都会影响成片观感。

### 音频对齐（新手坑）

- AI 听不到声音，无法直接对着音频精准剪辑。
- 口播解说：先把音频转成带时间轴的字幕，让 AI 按文字和时间点对齐动画。
- 卡点视频：先用代码提取音频音量起伏和节拍点数据，再按数据决定切画面节点。

## 三、模型选择

- 画风、动作、节奏能否稳定结合，取决于模型本身的审美与代码能力。
- 视频提到 Artificial Analysis 的 Code2Video-AA 榜单，专门评估大模型用代码直接生成动画视频的能力；榜单更新可能不及时，部分新模型尚未上榜。
- 口播转写中模型名称以原视频画面榜单为准。

## 四、工具清单与适用画面

使用时把工具名称交给 AI，由 AI 写对应代码；不必先掌握每个工具内部实现。

### 1. HTML + CSS + SVG + GSAP（网页元素）

- HTML 搭骨架；CSS 管颜色、圆角、阴影；SVG 画图标和线条。
- GSAP 动画库控制元素进场、弹跳次数、停留时长；没有 GSAP 画面只能静止。
- 适合：文字动画、数据卡片、软件宣传片等干净利落的画面；也是 AI 最拿手、新手练手起点。

### 2. Canvas 2D（画布逐帧绘制）

- 网页元素数量过多会卡顿；Canvas 换思路，直接在画布上一帧一帧绘制。
- 适合：满屏粒子、下雨下雪、像素风、小球乱撞等元素数量很多的画面。

### 3. p5.js

- 搭建在画布上的代码绘画工具；水彩、蜡笔、墨水等手绘质感可用代码实现。
- 适合：手绘感、抽象几何、生成艺术类视频。

### 4. WebGL 着色器（Shader）

- 与逐笔绘制不同：着色器让显卡同时计算每个像素的颜色，可生成复杂光影。
- 适合：流体背景、霓虹发光、胶片颗粒、故障闪烁；不负责画主体，常叠加在 Canvas 画面上使用。

### 5. Three.js（3D 空间）

- 前几种工具产出平面画面；Three.js 把画面带入 3D，元素有前后层次，镜头可推进、拉远、环绕。
- 底层靠显卡计算，光影可直接叠加；适合立体文字、Logo、产品 360° 展示、数万光点组成的粒子云。
- 注意：纯代码只能画出方块、球、圆柱等基础形状；要还原实物产品，需把产品 3D 模型文件一并交给 AI。

### 6. Manim（Python 数学动画）

- 不走网页，用 Python 直接输出；最早为作者自己的讲解视频编写。
- 只需说明画面中的圆、坐标轴等元素最终变成什么、中间如何过渡，工具自行计算。
- 适合：公式推导、几何变形、算法演示，线条精准；缺点是风格偏素，设计感需回到前面几种工具补足。

### 7. Blender + Python（电影级工艺）

- 用代码指挥 Blender 建模、打光、运镜、渲染；可做出复杂造型和电影级光影。
- 适合：3D 卡通动画、电影感镜头；门槛最高、渲染最慢，适合高清高要求项目。

### 8. 视频框架：Remotion 与 HyperFrames

- 二者是现成视频框架：AI 只写画面，写完用命令一键导出。
- **Remotion**：按帧控制；第 30 帧的画面被精确定义在第 30 帧；对口播、字幕最稳，适合系统化长视频、多场景拼接、批量套用模板。
- **HyperFrames**：按时间线计算；已有可动网页动效几乎不用改即可丢入出片，便捷轻便。

### 9. FFmpeg（音频 / 打包 / 后处理工具）

- Remotion、HyperFrames 后台出片时底层也会用到 FFmpeg；单独使用可处理配音、背景音乐、压字幕、按节拍剪辑、转格式、压缩体积。
- 自建工作流、不使用视频框架时通常会用到。

## 五、提示词模板（视频简介原文整理）

> 请你担任动画导演兼程序员，使用代码为我制作一段动画。

### 一、需求确认（信息缺失先询问，不要自行假设）

- 用途与主题：产品宣传 / 知识讲解 / 音乐卡点 / 片头 / 表情包等。
- 核心信息：希望观众记住的一个画面或一句话。
- 规格：时长（秒）；画幅（横屏 1920×1080 / 竖屏 1080×1920 / 方形 1080×1080）；帧率（30 / 60）。
- 画风：像素 / 扁平插画 / 界面动效 / 手绘 / 复古胶片 / 3D 等；参考资料：链接、截图、现有风格模板或角色。
- 配色与字体：未指定时请提供建议方案。
- 声音：提供音乐 / 代码生成配乐 / 配音 / 无声音。

### 二、制作方案（确认后再开始）

- 画风定义：一两句话概括画风，并提供一张样图。
- 图层与技术选型：把画面拆为背景、主体、文字、特效等图层，说明每层采用的技术及选择理由；可选 HTML+CSS+SVG、GSAP、Canvas 2D、p5.js、WebGL 着色器、Three.js、Manim、Blender+Python，也可选其他技术；视频渲染用 Remotion 或 HyperFrames，音频处理与导出用 FFmpeg。
- 分段节奏表：按时间顺序列出每段画面内容、主体动作、停留时长、镜头运动、声音设计，以及与下一段的衔接方式。

### 三、视觉原则

- 全片保持统一画风与配色；同一角色或元素在各段形象一致。
- 每段只传达一个信息；文字精简、字号醒目，保证足够阅读时间。
- 动作区分主次：同一时刻仅保留一个主体动作，动作结束后适当停顿；运动采用缓动或弹性曲线，避免匀速。
- 镜头随内容运动，通过推近、拉远、跟随突出主体，确保主体在画面中占足够比例。
- 段落间借助画面元素自然过渡，例如由某元素放大形成下一段背景；避免依赖淡入淡出。
- 避免模板化效果：居中大字搭配渐变背景、全部元素同时出现、大面积小字等。

### 四、技术要求

- 音频处理：模型无法直接感知声音；有音乐先提取节拍与响度数据；有配音先生成带时间轴字幕；画面依据时间点制作。
- 确定性渲染：每一帧画面仅由当前时间决定；随机效果使用固定种子，确保任意时刻渲染结果一致。
- 渲染前检查：确认字体与着色器均已正确加载并生效。
- 分段自检：每完成一段，截取若干关键帧检查元素溢出、相互遮挡、画面空洞；音频生成波形图，确认无削波失真。

### 五、交付流程

需求确认 → 制作方案 → 3 张关键帧确认风格 → 分段制作并逐段确认 → 输出完整视频。

## 六、工具协作示例

- 示例一：底部卡片和文字用 HTML + CSS；图标 / 线条由 SVG 逐笔描出；进场顺序、弹跳次数、停留时长由 GSAP 安排；Remotion 把每个动作固定在口播时间点；FFmpeg 合入配音。口播需先转成带时间轴字幕，动画才能跟上。
- 示例二：底部流动背景为着色器；中间旋转的 3D 标题为 Three.js；节拍炸开的粒子来自 Canvas；外圈手绘涂鸦为 p5.js；四个图层叠在同一网页后交给 HyperFrames 出片。卡点需先从音乐提取鼓点数字，再交给 HyperFrames 在正确节点启动。

## 关键帧（临时 CDN 链，会过期）

1. 教程封面：代码动画标题 + 时间戳图表与烟花示例：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu6652FFFAU1LWyjzyWwBAAFVzANQBmAAIp9w8x0CyssQ7YoyfAAAAAAAACZDWyIzQJZFV2cFVIRjNVFUUA8g7sgMLL0OGdAAAAAAAAAAAAAAAAAAAAAgrpSRTk94xGDwRR1MQDUgJU1LWyjzyWwBAAFVzANQBmAAa767bcfac8d627e25623e1ae23a3c551?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=22&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AJ8uK6veXf9QSTAU29FUtIL6XiWw%3D&vf_create_time=1796104113
2. 教程框架图：底层原理 / 核心心法 / 模型选择：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuB345A31CJLoP8BcA9mCAAFVzANQBmAAIq9gCSbRussQ7Yk6ZAAAAAAAA1MkVzwkUHlFSLJkTPtEVFJUUAs7lWkLLL0OGeAAAAAAAAAAAAAAAAAAAAAg9DHHwQiHLfCA9EVzANQBmksgehPgDo3UAAooaGoBKwEAA09fea46cf85ac9bc367b11ceb6c13c9d?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=568&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AmBZHTD33rl7IrTVF8v2nafS6gUU%3D&vf_create_time=1796104113
3. 原理帧：每秒几十张静态图片：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu7EA962E30yFxprGwzvGAAFVzANQBmAAIp9AOSI3sssQ7YYJWAAAAAAAAz0EW0UFNZZVQYpVWQNUVyEUUAEwwxNLLL0OG6AAAAAAAAAAAAAAAAAAAAAAgCy7ommbLNDAQR1MQDUgJ0yFxprGwzvGAAFVzANQBmAA14626c4c76957e8eb029475e896ca50e?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=1072&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3Acm62QxyeZXuqC6LMgEKlSimmAwY%3D&vf_create_time=1796104113
4. 后台连拍：按 30 帧 / 秒截图的图片序列：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu06422866fcX6ZdcMgFCA6JqmBagCMBAQS7BqYqexyyCtjB39BAAAAAAATFFV0k1N1g0MBZkUF5kNVJUUAUDH1HLLL0OGqBAAAAAAAAAAAAAAAAAAAAQABAAAAAAAAgzAgAQAc3bff5u0z64YALEA0TUND0AFYCAd9c6b9da5d8ba7cf44f4281f001c9f65?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=1588&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AbveZfPKxIGgQ8PbYTteWMp2JQJM%3D&vf_create_time=1796104113
5. 画风与形象：现成风格组件 / 角色模板：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuC2076227ClOor6nSS1GhBEbzANQBmAAIp9AdrWpqssQ7YY7UAAAAAAAATBFNSh1QLNTSNVEVJdUUFJUUA8oaVqKLL0OG4AAAAAAAAAAAAAAAAAAAAAAbNPGkdbHW6CWAx2MQDUgJClOor6nSS1GhBEbzANQBmAA97fadefe3618119cf8899cb94f53c9fe?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=2608&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AuL%2FM9pmMBAljq3c%2FGZSGUaHnuvg%3D&vf_create_time=1796104113
6. 角色模板示例：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu1CC36F0FHdJIPvgZHMLAAFVzANQBmAAIo9AhbfPSZZh2xI3xAAAAAAAADl0QRp1VCBVU1cETIFlQCFFA6r2fIllFaHjkAAAAAAAAAAAAAAAAAAAAAAfKL6OahUoyBwSR1MQDUgJHdJIPvgZHMLAAFVzANQBmAA8332a4cba5a9ae065005cbfbd561c13e?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=3111&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AdOaHz%2BkUBvqg8fd9Pu7MiWaVO2w%3D&vf_create_time=1796104113
7. 动作与节奏：心形轨迹示例：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuB2B96BC0Mci3OeYrfW2AgUUND0AFYCAgk2DGFNdjyyCtjBdrBAAAAAAA2cTRPZFRFJ1TLdTTMVkRKFUUAIcG0NKLL0OGrBAAAAAAAAAAAAAAAAAAAAgKbAKdZIKa5CAQR1MQDUgJMci3OeYrfW2AgUUND0AFYCA15e6b1b397c15a6850b383a28dcd655c?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=3628&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AMUauAtlQ0JavGaRpz%2BYPyGfC2dY%3D&vf_create_time=1796104113
8. 音频对齐：口播字幕 / 音乐节拍提取：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu60F58E33XE25aouVqLHAAFVzANQBmAAIp9gAygOvssQ7YAXgAAAAAAAAUdTSNdVTM1EWVRzMDJESyEUUAUS6nzLLL0OGcBAAAAAAAAAAAAAAAAAAAAwFP8pWKKztQCQPR1MQDUgJXE25aouVqLHAAFVzANQBmAA2372c81e038eeed448afb4a2241d2af4?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=4678&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AzHxFFTR%2BGu6PaExb2q8X5JmPdXU%3D&vf_create_time=1796104113
9. Code2Video-AA 榜单界面：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuAD6E8F3Dtt7cyRYmG1BAIFVzANQBmAAIq9gsx7zzssQ7YUHcAAAAAAAAE9ETJVkTWdUVDx0RLt0SEJUUCBQn26zzssQ7Y8BAAAAAAAAAAAAAAAAAAAAA0go3LC7zLtEA9EVzANQBm02uzJHhZaUHAgUUND0AFYCAee4b3d8bcab0511a18dcdb70190ebc28?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=5179&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AszdhkJ%2FHbJczDQCgT5ZeQzwwpAc%3D&vf_create_time=1796104113
10. 工具分类总览：网页元素 / Canvas / Python：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuBE3E24B7wEGD5xbqGANAIFVzANQBmAAIq9gDxeAbZZh2xQeuBAAAAAAAE9kRKVjTyMzNDVjRJ1kUUJUUCBgPudgtssQ7YgHAAAAAAAAAAAAAAAAAAAAAiIAAAAAAAAAEBEAABwdv9DTYMkHvpaA0AgUUND0AFYCAe64eaa4bbcf7e02958baa9526f95ddf9?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=5698&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AmEJ%2BZARk6DrMOj9xZh33kfOHQmA%3D&vf_create_time=1796104113
11. HTML/CSS/SVG + GSAP 代码与界面：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuCB158F10mqu4xuBAJtFAAFVzANQBmAAIp9wRF31xssQ7YwbUAAAAAAAAMB1SLlVULNUWEFUREJET0IUUAQsjddMLL0OGiBAAAAAAAAAAAAAAAAAAAAwo20z6UhvqTDAQR1MQDUgJmqu4xuBAJtFAAFVzANQBmAAcb971c78a9e6ec69eca5edaa8d2f1b02?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=6199&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3ASX6oemECaypGrT1eVu%2FpZuTyeNI%3D&vf_create_time=1796104113
12. Canvas 粒子效果画面：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu4894644ACvtaFJAjgDKALFVzANQBmAAIp9g2uaJwssQ7Yg25AAAAAAAAYRkUDJEVUtUTRNjUGJjRKFUUAshkWCMLL0OGYBAAAAAAAAAAAAAAAAAAAAQLjOxtBg5GUBAQR1MQDUgJCvtaFJAjgDKALFVzANQBmAA587ff9a083417af28214c2936141a55d?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=7219&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3A2Iy0pDsJX1wlVHBnSGQpnmScPXg%3D&vf_create_time=1796104113
13. p5.js 手绘 / 几何 / 生成艺术画面：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu63DF8554HNZm0Qdz4PHA9EVzANQBmAAIp9QhqhhsssQ7YMJmAAAAAAAALF0SCRlMalFVW10UK5kUzIUUAM22XILLL0OGGBAAAAAAAAAAAAAAAAAAAAAgrLLpSLCRmBASR1MQDUgJHNZm0Qdz4PHA9EVzANQBmAA4ee13b0f8747a2ae8f0dc9c10a98ea28?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=7767&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AttABul8iZZSnTruFkmmor2CzopY%3D&vf_create_time=1796104113
14. Shader 着色器质感画面：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuE07D91F9DJOpSytJx5LAOFVzANQBmAAIp9wbWKL3ssQ7YUbVAAAAAAAAHZlNEJ0N0kFNW1kNGxkN1EUUAkGYyyNLL0OGfDAAAAAAAAAAAAAAAAAAAAgQ4JVoL6wnCDgeEVzANQBmMk4kKJ3mEnvA4UUND0AFYCAe5745ef52dc5b8f678fd2e844fa08465?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=8269&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AI5t7Q22RCfhvnlEJGDo%2BehdGEPM%3D&vf_create_time=1796104113
15. Three.js 3D 空间画面：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu33602C33BFAAAAAAAAwhBMCABwdv9DAIp9wJ4ePtZZh2xIq1AAAAAAAA1k1NXtkRBxEWPd1SNRjROFUUA4cafTbWWodMEAAAAAAAAAAAAAAAAAAAAAgaAAAAAAAAAQBDaAgA4u3eHUAAAAAAAAAHGwIAEA392PA978f0a6292f31870e7fce322ceb2f7c4?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=8785&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3A7YuGxAwWbPpnE5%2ByAtHGiO8HKdo%3D&vf_create_time=1796104113
16. 3D 模型文件导入示例（基础形状 + .glb 模型）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu97B73539B0HRSumF3TEA9EVzANQBmAAIq9QdQQ20ssQ7YM4YAAAAAAAAYZzRP1UWBN0U2MDVI1kTEJUUA0e6HbaWWodMoAAAAAAAAAAAAAAAAAAAAAgBqvde4rmm7CAIFVzANQBmEQfISy1s4eEBQPR1MQDUgJAAbef3cb1bbd6ee66dd1b550a9682639a0?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=9289&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3Am88E3PJIuc19QpXrFQLzOOmeBdA%3D&vf_create_time=1796104113
17. Manim 数学动画界面（坐标轴 + 几何图形）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuC0325618BFAAAAAAAAwhBMCABwdv9DAIp9gIRTfoZZh2xIpmAAAAAAAA1k1NXtkRBxEWPd1SNRjROFUUAg8g0HNLL0OGvAAAAAAAAAAAAAAAAAAAAAQNAAAAAAAAAogBNAQAc3bfDKAAAAAAAAgDDYEACg7e2PA866e2d63950b40dfac6f1ae6648c9bcb?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=9805&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3ArOlLBphZY0DaimK%2FRkjGJBGLRMY%3D&vf_create_time=1796104113
18. Blender + Python 建模 / 光影效果：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuFFC5C26BWX0XQcXc5QNA9EVzANQBmAAIq9AHSYtyssQ7YomZAAAAAAAAFZVSVlEN28UNHlVTDhkSzIUUA8ExVrMLL0OGDBAAAAAAAAAAAAAAAAAAAAQmeTVMkcMbuGgeEVzANQBmYdRfCi7iLHqBonoaGoBKwEAAe805f796d24aa448a63bffc66992bc54?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=10308&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AvefnJNSmKGAgqmncdZXT7D39NQY%3D&vf_create_time=1796104113
19. Remotion / HyperFrames 视频框架：
   http://image-dy-hl.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu5997A00ENhBT2sweQiPAQKqmBagCMBAQW7Bh6USlZZh2xQI0AAAAAAAASNETNJjQTJjTy4ENLdFUEJUQEBwTrJpyssQ7YAAAAAAAAAAAAAAAAAAAAAAAWc5yi5zFEtGAOFVzANQBm0EGMZzC7hEfAApoaGoBKwEAAc1c047ca5e15b379a9b2c20d1c3cca27?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=10825&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AmYsKIx%2BH5Ur%2BVgJEu5NvuiTNFrk%3D&vf_create_time=1796104113
20. Remotion 按帧 / HyperFrames 按时间线区别：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuD38F3AFFvN9pHl4DcVCA9EVzANQBmAAIq9w4mAE0ssQ7YAGiAAAAAAAAOt0VGVkQXJjNUB1TNtURPFUUAkzffD0ssQ7Y4FAAAAAAAAAAAAAAAAAAAAA523qHQdFQwBAIFVzANQBm820neoEfAXlAQPR1MQDUgJAA9947f3b366a23cf6eab46a06973223a8?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=11358&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AOVQqsrUzaGTiIf0tbaNYDQWqwBM%3D&vf_create_time=1796104113
21. FFmpeg 打包 / 后处理工具：
   http://image-dy-lq.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu6CF4CB09hIUxpXV5a7KAIFVzANQBmAAIp9QTIyeaZZh2xwbiAAAAAAAAKZ1NUZkTCBlSMh1RFpUNRFUUA8DNsXLLL0OGvBAAAAAAAAAAAAAAAAAAAAApfYyxt2BBIBAgiqZgGoATCRoiTvqy12VAQKqmBagCMBAa42d0dfdf23398dbf55c2755acd4e9a4?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=11875&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AG75Cy4ZM0FplIUX9o1y5%2BYIvC3Q%3D&vf_create_time=1796104113
22. 多工具协作示例（HTML/CSS/SVG/GSAP/Remotion/FFmpeg）：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu9CBBA88ApRpvKnQQzLIA9EVzANQBmAAIq9AMErVjssQ7YgHbAAAAAAAADx0TPhlWItESEVkSJNUTVJUUAs2Za1ILL0OGXBAAAAAAAAAAAAAAAAAAAAwevx2iMgWe8GAAFVzANQBmkGleV5ECaeCCQPR1MQDUgJAA22f7f16204abab2d167f05a3d5429cbc?caller=search.nlp.mms_vlm_base&category=0000_0&frame_no=12895&provider=aweme&rc=QGlqdnY0djlyZDhmMzM0aTMzQGEjLmRuYTJkY240YS0tZC1hc3M%3D&session=frame_cut&sgw_caller=search.nlp.mms_vlm_base&signature=VARCH1-HMAC-SHA1%3Afcfc52beaf8e39b8880ca8a84b38b74a%3A1827649411%3AqcXMY%2Bm0G2WZdt2HC313EPOkMdU%3D&vf_create_time=1796104113

## 备注

- 口播转写中 "Covers" 对应 Canvas 2D；"C4D" 对应 Three.js；"Remaster" 对应 Remotion；个别拼写以原视频界面为准。
- 互动数据：点赞 470、收藏 588、评论 18、转发 159。
