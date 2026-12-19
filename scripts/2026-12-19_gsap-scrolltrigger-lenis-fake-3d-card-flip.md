# 不写一行 3D：GSAP ScrollTrigger + Lenis 纯几何复刻卡片立体翻面（TTT ise）

- 作者：TTT ise
- 账号 ID：TTTise21599
- 作者签名：tttise21599(备注) 抖音+公司名；高端网站动效｜滚动叙事与交互细节；定制合作 / 完整源码 → TTTISE PRO；公司：深圳市龙岗区梯泰思科技工作室
- 链接：https://www.iesdouyin.com/share/video/7720172734742859023/?region=CN&mid=7720173076033522473&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=XS87kZtThbOjI.wxfZz9AmQrKwIUmguIRr2iyWxMKr4-&share_version=400000&ts=1797676459&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D
- 视频 ID：7720172734742859023
- 发布时间：2026-12-19 17:35:00 CST
- 分类：网页动效 / GSAP ScrollTrigger / Lenis / 假 3D / 滚动叙事 / 卡片翻面
- 风格标签：纯几何动画、滚动驱动、立体卡片、建筑设计网站、ABOUT 页、复刻案例
- 互动数据：点赞 10，评论 2，收藏 2，分享 1
- 视频标签：#GSAP #ScrollTrigger #Lenis #假3D #滚动 #TTTISESTUDIO
- 解析日期：2026-12-19

## 视频原始描述

不写一行 3D｜也能立体翻面 建筑设计获奖站ABOUT页：大字上方卡片升起后像门一样斜切翻面，里面的图始终平坦，背面撑满全屏。TTTISE STUDIO 用 GSAP ScrollTrigger + Lenis 纯几何复刻。

## 核心结论

这是一个网页滚动动效案例：不使用 3D 建模或 3D 渲染管线，而是通过 GSAP ScrollTrigger 与 Lenis 的滚动配合，用几何位移、旋转和卡片正反面切换做出类似立体翻面的视觉效果。

## 画面动作拆解

### 1. 页面对象

- 页面类型：建筑设计获奖网站的 ABOUT 页。
- 主视觉结构：大字标题上方有一张卡片。
- 卡片正面与内部图片承担初始展示。

### 2. 翻面过程

1. **卡片升起：** 大字上方的卡片沿滚动进度向上抬起。
2. **斜切翻面：** 卡片像门一样斜切、旋转翻面。
3. **内部图片保持平坦：** 翻面过程中，卡片里面的图始终保持平坦，不模拟贴图随立体面弯曲。
4. **背面撑满全屏：** 卡片翻到背面后，背面内容铺满整个屏幕。

### 3. 技术栈与分工（按视频描述）

- **GSAP ScrollTrigger：** 将卡片升起、翻面、背面展开等动作绑定到滚动进度。
- **Lenis：** 提供平滑滚动，作为滚动叙事的滚动基线。
- **纯几何复刻：** 视频标题与描述强调“不写一行 3D”“纯几何”，即视觉立体感来自网页几何变换与正反面卡片切换，而不是 3D 引擎。

## 可复用观察清单

- 先确定卡片与大字标题的初始层级关系。
- 将动效拆成升起、斜切翻面、背面全屏三段滚动进度。
- 正面图片与背面图片分别作为平坦图层处理，避免画面外的曲面贴图。
- 翻面结束后，背面图层需要覆盖初始卡片区域并扩展到全屏。
- 缩放不同视口时，需要检查卡片位置、旋转轴心、正反面层级和全屏衔接。

## 事实边界

- 本次连接器返回的高质量口播 / 画面 OCR 文本为空，本笔记仅依据视频元数据、标题和描述整理；未取得逐帧画面细节。
- 视频未公开原获奖网站名称或 URL、DOM 结构、CSS 变换轴、透视参数、缓动曲线、滚动进度区间、图片素材和完整源码。
- 账号签名显示完整源码走 TTTISE PRO；当前公开视频页面未提供源码仓库或工程文件。
- “纯几何复刻”来自视频描述；具体使用了哪些 CSS / GSAP 变换属性，需要查看源码后才能确认。
