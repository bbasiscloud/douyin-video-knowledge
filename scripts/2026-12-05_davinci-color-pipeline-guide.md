# 达芬奇色彩管线规划：两个教程叠加导致错误画面

- 作者：拆帧（Matt）
- 链接：https://www.iesdouyin.com/share/video/7715411925667941682/
- 原视频：https://www.iesdouyin.com/share/video/7715411925667941682/
- 系列：达芬奇《走出新手村》第二期 · 色彩管线规划
- 分类：视频调色 / DaVinci Resolve / 色彩管理
- 风格标签：教程排错、原理拆解、节点流程、案例对比
- 解析日期：2026-12-05

## 口播文案（整理版）

**问题起因**
看了一个教程，在达芬奇项目里开启色彩管理；又照搬另一份教程，用色彩空间转换（CST）节点把素材的 Log 转成 709。两份教程叠加，大概率得到错误画面。问题：素材调色前应处于什么状态？默认项目设置能不能用？容易崩的 LUT、2383 该怎么用？

**什么是色彩管线规划**
需要清楚素材本身的色彩空间、放进什么空间调色比较合适、中间需要哪些转换、最终输出成什么样子；目的是最大限度保留素材信息，并便于管理和调色。

**教程一：项目色彩管理（以索尼 S-Log3 为例）**
项目设置里 Log 进来，先转成 DWG，在 DWG 空间调色，最后输出 709。检视器里看到的已经是 709，而调色节点收到的是 DWG。

**教程二：CST 节点（Color Space Transform）**
在调色页面使用 Sony S-Gamut3.Cine/S-Log3 的 Resolve FX CST 节点，放在主要调色之后；输入选索尼色域和 S-Log3，输出 709。

**错误根源**
项目色彩管理已经把素材转成 DWG；CST 又把已是 DWG 的素材当成索尼 Log 重新解释、转成 709；项目色彩管理再把这个结果当成 DWG 执行一次输出转换。重复转换导致错误画面——这种情况下 CST 节点不需要。

**两种正确情形**
1. **已设好项目/时间线色彩管理，素材输入也对应得上**：直接起手调色，不需要 CST。
2. **未设色彩管理**：保留默认 DaVinci YRGB 709，时间线同样没问题；此时可把 CST 加回默认项目设置——因为项目没有先做转换，进入节点的才是相机原本的 Log；可先在前面节点调色，最后转成 709。

**DWG（DaVinci Wide Gamut）**
配合 Intermediate 这条 Log 曲线组成调色工作空间；色域比 Rec.2020 更宽，亮度编码留有很大范围。不同相机素材先统一到这里处理，最后再按 709 或 HDR 要求输出。若引入 DWG，需用前面的 CST 把索尼 Log 转成 DWG/Intermediate；后面的 CST 输入改成 DWG/Intermediate，输出保持 709。Log 转 DWG 不会降低素材质量；时间线标 709 时，中间节点依然是 DWG。

**高频问题：为什么 709 节点放在主要调色后面**
带高光和色域压缩的 709 输出，会把素材亮度和颜色收进更小的显示范围；接着 709 往后调，操作余地变小。达芬奇节点顺序从前到后计算：节点后置不是"调完才打开"，可能设置最早但计算最晚；节点一直开着，看着 709 结果在大空间里调色。若是普通非 RAW 的 709 素材，709 直接用默认设置没问题。

**统一宽色域的用途**
不只方便人，也方便工具：不同相机的 Log 素材可转成 DWG 一起调色，也可统一转换到 LUT 需要的空间。

**LUT（以 Kodak 2383 D65 / Rec.709 为例）**
LUT 名字里的 709 指输出；它要接收的输入藏在 LUT 说明文件里，是 Cineon Film Log。喂给它 S-Log3、Intermediate 或普通 709 画面都是错的。改造 CST：将输出改为 709 色域 Cineon Film Log，后面再接 2383；因为 2383 本身就是 709、Gamma 2.4 的结果。

**色轮等工具的空间跟随**
中间节点、HDR 色轮这类工具默认跟随时间线色彩空间；如果本身是 709 时间线、素材已经经 CST 变成 DWG，可在这里指认空间，获得正确、一致的响应手感。

**流程小结**
- Log 素材：可在项目或时间线设色彩管理，也可保留默认设置。
- CST 用于手动转换；普通 709 素材用默认设置直接调；想套 LUT 先看 LUT 的输入要求。
- 必要时用 CST 把当前色彩空间转过去；看清 LUT 输出是什么，跟后续流程对接，避免重复转换。
- 项目设置可以不改，但要清楚每个节点在干什么，以及色彩在管线中发生的转变。

收尾观点：教程是用来抄的，但判断要自己做；可以不按标准来，那是选择，而不是没弄明白。

## 结构骨架

问题：两份教程叠加（项目色管 + CST 转 709）出现错误画面。
原理：色彩管线 = 素材空间 → 调色空间 → 转换 → 输出空间，目标是保留信息、便于管理调色。
错误分析：DWG 被 CST 当 Log 二次解释，项目色管再二次输出转换，重复转换致错。
正确路径：已配色管直接调色；未配则默认 709 + 手动 CST。
DWG 定义与统一调色；709 节点后置原因；LUT 输入要求（Cineon Film Log）与 2383 对接；工具空间跟随。

## 可借鉴点

- 排错按"两套设置各自做了什么 → 在哪一步重复/冲突 → 正确分支"展开，逻辑清晰。
- 区分"项目色彩管理"与"手动 CST"两种转换方式，明确各自适用前提，避免混用。
- LUT 使用先核对输入色彩空间（而非只看输出名），这是常见踩坑点。
- 注意：具体相机 Log、色彩空间名称和节点选项以达芬奇当前版本界面为准；本文件为视频讲解归纳。

## 关键帧（返回的画面链接，对应段落）

1. 项目色彩管理设置界面（开启色彩管理，S-Log3 → DWG → 709）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu0F634079yggBMIJeGjIAAKqmBagCMBAQS7B68SsqiRB3xAb5AAAAAAAAURTQEBVR100NV1kTFp0TJFUUAYBKiVVMK4OG9BAAAAAAAAAAAAAAAAAAAAQQIR6A4fA1kAAgiqZgGoATkBBDYQS8GjIAAKqmBagCMBA8a85c3f84cd268867d4e0359c8b730c4
2. 错误画面结果（色管已开启，S-Log3 → DWG → 709）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu01D8DC45yStGAZCQI2IAIFVzANQBmAAIp9ALtajXxog7Yoe9AAAAAAAAPVkVNVDNFNkUWVDVIVzREJUUAkZi24VMK4OG6BAAAAAAAAAAAAAAAAAAAAgqyfxJQ0svhAAniqZgGoATklaNAyEgQsRAQKqmBagCMBAb54f2b045858acb6bc2438b342513240
3. Log 进来先转 DWG（项目色管设置，Wide Gamut / Intermediate）：
   http://image-dy-lf.byted.org/storage/v1/tos-cn-vfp-0015c002/BGuDB6FD69885tVwnfO37TAAKqmBagCMBAQS7hOWHGziRB3xApoAAAAAAAADhkU0UFRBVUVDp0RHVVUOFUUAgqtwYWMK4OG5BAAAAAAAAAAAAAAAAAAAAQ0ZhIuLGB8RAQPR1MQDUgJ85tVwnfO37TAAKqmBagCMBA3b851810b7f5296bfe3765e32a5104fd
4. CST 节点放在主要调色之后（输入 S-Gamut3.Cine/S-Log3，输出 Rec.709/Gamma2.4）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu0EB94E39d6Up4MJhkZJAAFVzANQBmAAIp9QAealyiRB3xIRoAAAAAAAAUFlVTdURG1kQKNUTIBFSYJUUAMLFrUWMK4OGsBAAAAAAAAAAAAAAAAAAAAQeZyfpMoTLCPAAFVzANQBm0pTlizkESmlAAUUND0AFYCA98c99f8c66b71050ac973a839bcd1fb3
5. 对比：仅项目色管 vs 项目色管 + CST（重复转换）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu033D202Dj59hq4qNaeGA6JqmBagCMBAQS7hJPGdxiRB3xgT2AAAAAAAAPp1R2YkVFBVWDBlTJdUWFJUUAktgoLWMK4OGiAAAAAAAAAAAAAAAAAAAAAQNAAAAAAAAAkTABAQAc3bfHz7DVxVb08GA6JqmBagCMBA142e2b1fd731657820f45db147d638de
6. 未设色管：前面节点调色、最后转 709（DaVinci YRGB，输入 S-Gamut3.Cine/S-Log3）：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu50A1A4EA0gCbJ1NrvDAJBEbzANQBmAAIp9AYaDnaxog7YMuhAAAAAAAA0IzRYlENyQUVzUVTPdlVSFUUAweHhTtYUwdMiDAAAAAAAAAAAAAAAAAAAAgAzWTUyFHPiErAitZgGoAToBF2SqbWfOAkEQsND0AFYCAfe44a4c95169ee057f8201cd80a56eee
7. 多相机 Log 素材统一到 DWG/Intermediate 工作空间：
   http://image-dy-yg.byted.org/storage/v1/tos-cn-vfp-0015c002/BGu80B58948CLG3qe6enxyA0TUND0AFYCAgk2DpUVmvFjCujRO5BAAAAAAARNjMLdjNKFkW2I0NEl1SNJUUA46IZetYUwdMUAAAAAAAAAAAAAAAAAAAAAgbNeBSjci50CAAFVzANQBmIsYcr619nxyA0TUND0AFYCA72ccd992e35ce5ef0b19a287e842c8e1
