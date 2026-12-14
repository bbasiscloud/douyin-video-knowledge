# 「审美日更」自动搜集汇报工作流拆解：一个适合任何 dot 和 bot 的自进化审美素材库

- 作者：月的第三色（抖音 ShortId 29189461537；页面显示粉丝 2207、获赞 5.7 万；签名含合作联系方式，本笔记不转述）
- 视频 ID：7718232145958337408
- 页面链接：https://www.douyin.com/video/7718232145958337408
- 分享链接（MCP `ShareInfo.Url` 原样）：https://www.iesdouyin.com/share/video/7718232145958337408/?region=CN&mid=7718232097558727462&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=YWN9T9e4urKZR7ANEO_nOq.vPcKbg5yJOk.kINVsavA-&share_version=400000&ts=1797234275&from_aid=1128&from_ssr=1&share_track_info=%7B%22link_description_type%22%3A%22%22%7D
- 发布时间：**2026-12-12 10:02:39（UTC+8）**，由 MCP `CreateTime=1797040959` 转换；网页显示「发布时间：2026-12-12 10:02」。
  - 注：用户转发口令中的「10/25 :0pm」与接口/页面时间不一致，疑似客户端复制时间或口令模板残留；本笔记以接口时间戳与页面可见发布时间为准。
- 视频时长：26.43 秒（竖屏，无口播字幕，画面为工作流 UI 演示）
- 页面文案：「审美日更 一个适合任何dot和bot能够自动搜集汇报的自进化的工作流，视频由哈吉米生成\n#Gemini #gpt #工作流 #审美积累」
- 平台标注：播放器左下角显示「作者声明：内容由 AI 生成」。
- 互动数据（2026-12-14 15:44 抓取，实时变化）：点赞 56、评论 14、收藏 16、转发 8。
- 评论区：抖音 MCP `list_comments` 返回 `total=0`（授权范围限制）；网页端未登录仅加载出 5 条一级评论，其余需登录。可见评论全部是求资源：
  - 烤肉拌饭小子：「拿来吧你」（3 小时前·辽宁）
  - 佐左：「求求」（12 小时前·河北）
  - ：-CodeL-：「求」（1 天前·湖南）
  - 白嫖怪：「求」（22 小时前·江苏）
  - 月詠：「已点赞关注，求skill」（20 小时前·浙江）
  - **未见作者回复、公开模板、源码仓库或提示词链接。**

## 资料边界

- 本笔记基于：浏览器逐时间点截图（约 2/5/8/11/14/17/20/23/25 秒共 9 帧）、页面文案与评论、抖音 MCP 视频详情，以及 OpenAI 官方帮助/发布页、Eagle 官方 API 文档、ArtStation/Pixiv 条款检索结果。
- **重要前提**：文案明确写「视频由哈吉米生成」，画面中的「审美日更 Skills」「多平台检索」「六个维度自动打分」「Eagle 自动归档」等界面很可能是 AI 生成的**概念演示/效果动画**，不能证明作者真的按此跑通过自动化。下文把信息分成三层：① 视频画面明确展示的文案；② 作者说法（未独立验证）；③ 基于公开能力与工程常识的可复刻方案。
- 视频没有展示具体数据源平台、API、Prompt、评分阈值、定时配置、输出载体或源码；这些均属**未确认项**，本笔记不编造。
- 「dot」经核实为 OpenAI 的常驻智能体 **dot**（ChatGPT 内的 always-on agent，2026-09-29 DevDay 发布，支持定时/周期任务与主动推送）；「bot」是泛称（任意对话机器人/智能体平台）。视频未点名具体 bot 平台，推荐流中出现的 WorkBuddy Skill 教程只能说明同类「Agent Skill」形态，**不能证明本视频基于 WorkBuddy**。

## 核心结论（先回答「我也想弄这个」）

1. 这条视频表达的是一个**「定时采集 → AI 评分筛选 → 自动分类归档 → 生成日报网格墙」的审美素材流水线**，本质是「素材库 + 视觉模型打分 + 本地资产管理软件 + 定时任务 + 日报推送」的组合，不依赖某个特定 bot。
2. 画面里可确认的环节与参数：
   - 每天 09:00 定时唤醒，目标 50 张参考图；
   - 多平台检索、自动汇入收集流水线，按画师归集（画面出现 WayneChan、Eddie Mendoza、Justin Gerard、清卉fen、fjsmu 等名字）；
   - 六个维度自动打分：**主体、环境、光影、氛围、构图、风格**；合格保留、低分淘汰，并生成「低分对照卡/未达标样本」；
   - 归档到 **Eagle** 素材库「画师日更」，8 个文件夹：`00 待分类`、`01 场景环境`、`02 角色与二次元`、`03 道具与载具`、`04 光影与色彩`、`05 3D 材质与模型`、`06 动效与分镜`、`07 平面与运营`；
   - 输出「当日图片网格墙」（50 格）与收录画师名单，用于一眼看完当日新增。
3. 「自进化」在视频中**没有被演示或定义**。可落地的合理解释是：把人工的「合格/淘汰」修正、画师增减、分类调整沉淀为反馈数据，周期性更新评分权重、画师关注列表与分类映射（见第六节）。这是推测，不是作者已公开的实现。
4. 最小可执行版本不需要 Eagle、不需要复杂 bot：先用「1 个合规数据源 + 本地文件夹 + 视觉模型打分 + Pillow 网格墙 + 定时脚本」跑通，再逐步加 Eagle 归档、多平台源和推送。

## 一、视频画面事实（按时间轴）

| 时间 | 画面文案/元素（据截图） |
|---:|---|
| 0–3s | 卡片标题「审美日更 Skills」；「自动定时唤醒」「每日准点」；大号时间 **09:00**；「每天 9 点 50 张参考图，自动到位」；底部字幕「每天九点，五十张参考图自动到位」。背景为图片网格。 |
| 4–9s | 「多平台检索」「自动汇入收集流水线」；「50 张参考图已汇入」；底部 toast 依次出现「已汇入画师 陈卡 WayneChan · Eddie Mendoza」「多平台自动检索最新作品」「已汇入画师 Justin Gerard · 清卉fen · fjsmu」。 |
| 10–13s | 「六个维度 自动打分」「多维筛选，留下高审美作品」；六条进度条对应 **主体、环境、光影、氛围、构图、风格**；样图角标「合格」，署名 fjsmu（ふじしむ）；底部「按主体、环境、光影、氛围、构图和风格」。 |
| 14–16s | 左右两张卡：「合格」（fjsmu）与「淘汰」（低分对照卡 / 未达标样本）；底部「六个维度自动打分，合格保留、低分淘汰」。 |
| 17–20s | 「Eagle 自动归档」「归入『画师日更』对应目录」；Eagle 库名「Eagle · 画师日更」，共 **8 个文件夹**：00 待分类、01 场景环境、02 角色与二次元、03 道具与载具、04 光影与色彩、05 3D 材质与模型、06 动效与分镜、07 平面与运营；20s 显示「全部 8 个分类归档完毕」。 |
| 21–24s | 「当日图片网格墙」角标 50 张；底部「收录画师 Justin Gerard · 清卉fen · fjsmu」「生成当日五十格网格墙，一眼看完」。 |
| 25–26s | 结尾卡：「审美日更 Skills，摄影的 AI 工作流」@月的第三色。 |

- 全片无真实软件录屏的地址栏/代码/终端；所有界面为统一风格的概念卡片，与「视频由哈吉米生成」的声明一致。
- 画面中出现的画师名是演示数据还是真实抓取结果，**无法确认**。

## 二、「dot 和 bot」分别指什么（已核实）

### dot（OpenAI dot）

- OpenAI 官方帮助中心《dot 入门指南》：dot 是 ChatGPT 中始终在线的智能体，可在对话间隙继续推进工作；支持**设置提醒或定期执行检查**，定时任务的执行情况和主动推送显示在对话中，可在「定时任务」里查看进行中/已暂停/已完成的任务、修改重复计划与通知。
- OpenAI 发布页（2026-09-29 DevDay）：dot 是全天候运行的智能体，有专属云电脑与浏览器，可连接工具；2026-11-03 更新称 dot 可在任务不同环节调用不同模型（GPT-6 Astra、GPT-6.1 Terra）。
- 来源：
  - https://help.openai.com/zh-hans-cn/articles/20001530-getting-started-with-your-dot
  - https://openai.com/zh-Hans-CN/index/introducing-dots/
  - 媒体报道（36 氪）：https://36kr.com/p/4053977290118024
- 注意：官方帮助页提到管理员预览期至 2026-11-18；当前（2026-12-14）具体可用范围、套餐与区域政策以 OpenAI 实时页面为准。

### bot（泛称）

- 视频没有点名具体平台。任何支持「定时触发 + 联网/浏览器工具 + 视觉模型 + 文件写入 + 消息推送」的智能体平台都可承载，例如通用 Agent 客户端、Coze/扣子、Dify、n8n、GitHub Actions + Python 等；「Skill」是把流程封装成可复用技能包的通用说法（不同平台命名不同）。
- 若要在 dot 里复刻：把下面的流程写成一段固定指令（含数据源、字段、评分 rubric、归档规则、日报格式），让 dot 建立每日 09:00 的定时任务；但**本地 Eagle 归档需要 dot 能访问你的电脑/本地 API**，否则用云端文件夹或 Notion/飞书多维表格替代。

## 三、Eagle 归档能力（已核实，可直接对接）

Eagle 是本地素材管理软件，提供 HTTP Web API（需 Eagle 保持运行，默认地址 `http://localhost:41595`；旧版/部分文档写作 4159），并提供 MCP server。

- 创建文件夹：`POST /api/v2/folder/create`，请求体 `{ "name": "...", "description": "...", "parent": "<父文件夹ID，可选>" }`，返回文件夹 `id`。
  - 文档：https://developer.eagle.cool/web-api/zh-cn/api/folder
- 添加条目：`POST /api/v2/item/add`，支持 `url` / `base64` / `path`（本地文件）/ `bookmarkURL` 四选一；可带 `name`、`tags`、`folders`（文件夹 ID 数组）、`annotation`（备注）、`website`（来源页）；批量模式传 `items` 数组，单次最多 1000 条。
  - 文档：https://developer.eagle.cool/web-api/zh-cn/api/item
- 条目字段包含 `id`、`ext`、`width`、`height`、`url`（来源 URL）、`annotation`、`tags`、`folders`、`palettes`、`star`、`modificationTime` 等；可用 `POST /api/v2/item/get` 按标签/文件夹/来源 URL 去重查询。
- 工程建议：
  1. 先在 Eagle 里手动建好「画师日更」及 8 个子文件夹（或用 API 幂等创建，按名称查 ID 后复用）；
  2. 入库时把画师、作品名、来源页、六维评分、分类理由写进 `tags`/`annotation`，`website` 填原始作品页；
  3. 去重优先用来源 URL（`/api/v2/item/get?url=...`）+ 本地内容哈希双保险；
  4. 若 Eagle 未运行或在云端跑定时任务，降级为「本地目录 + manifest.json」，事后再同步。

## 四、数据源与合规边界（重要）

视频只说「多平台检索」，未公布平台。可按合规程度分层选择：

| 层级 | 来源类型 | 说明与注意 |
|---|---|---|
| 最稳妥（可自动化） | 明确授权的图库 API：Unsplash、Pexels、Wikimedia Commons 等 | 遵守各自许可（多数允许免费使用但仍需标注来源/作者）；有官方 API 与速率限制；适合做「场景/光影/材质」类参考。 |
| 稳妥（订阅式） | 画师个人站点、博客、Newsletter、RSS | 只抓取作者主动公开的订阅源；保留来源链接与作者署名；不要绕过登录或付费墙。 |
| 需谨慎（按平台条款） | ArtStation、Behance、Lofter、站酷、Pinterest 等 | ArtStation 服务条款明确禁止未经许可的 scrape/collect/aggregate（作者可在设置中选择是否允许 AI 抓取）；作品版权归画师所有。**仅建议人工浏览或使用官方允许的接口**，不要做高频批量抓取、不要二次发布。 |
| 高风险（不建议自动化） | Pixiv 等 | 第三方整理的条款与历史公告显示其禁止自动化聚合/批量下载，存在账号封禁风险；pixiv 帮助中心也确认未经许可的转载、加工会被处理。个人学习参考与公开链接分享可以，但不要把批量下载脚本当作默认方案。 |

通用合规原则：

- 只做**个人审美参考库**，不转载、不商用、不对外分发原图；日报网格墙若公开分享，优先使用授权图库或获得画师许可。
- 遵守 `robots.txt`、平台 ToS 与速率限制（建议单源请求间隔数秒、并发 ≤2–3、带明确 User-Agent 与联系方式）；不绕过登录、验证码、付费墙。
- 每条记录保留：来源页 URL、作者、许可信息、抓取时间；删除/下架请求应能按来源 URL 定位并移除。
- 若用于商业项目，素材授权与 AI 训练数据合规需单独评估，本流程不构成法律意见。

## 五、最小可执行方案（MVP，一天可跑通）

### 5.1 数据结构（manifest.json / SQLite 表）

每条素材一个对象，字段建议：

```json
{
  "id": "sha256 of image bytes or canonical url",
  "source": "unsplash|artist_rss|manual|...",
  "artist": "画师/作者名",
  "title": "作品标题",
  "image_url": "原图地址",
  "source_page": "作品页 URL",
  "license": "许可类型/链接",
  "fetched_at": "2026-12-12T09:00:00+08:00",
  "content_hash": "sha256",
  "phash": "感知哈希（用于近似去重）",
  "category": "01 场景环境",
  "scores": {"subject": 0, "environment": 0, "light": 0, "mood": 0, "composition": 0, "style": 0},
  "status": "pending|pass|reject",
  "reject_reason": "低分维度与原因",
  "folder_id": "Eagle 文件夹 ID（可选）",
  "local_path": "downloads/2026-12-12/xxx.jpg"
}
```

### 5.2 流水线（6 步）

1. **定时触发**：cron（`0 9 * * *`）、GitHub Actions schedule、n8n 或 dot 定时任务均可；先固定每天 09:00，失败时重试 2 次并告警。
2. **采集**：每个数据源一个 adapter，输出统一字段；下载到 `downloads/YYYY-MM-DD/`；请求限速、超时、重试与断点续跑。
3. **去重**：先按规范化 URL（去追踪参数、统一 http/https、去末尾斜杠）判重，再用内容 SHA-256 判完全重复，最后用感知哈希（如 `imagehash`）判近似重复；已存在则跳过并记录。
4. **评分与分类**：把图片 + 六维 rubric 发给视觉模型（Gemini/GPT 等），要求**只返回 JSON**：六维 1–10 分、总分、是否合格、分类（8 选 1）、一句话理由。阈值先保守（如总分 ≥ 7.5 且无单项 < 5 为 pass），阈值写进配置并允许人工调整；淘汰样本单独存 `rejects/` 作为对照卡。
5. **归档**：
   - 有 Eagle：确保 8 个文件夹存在（按名称查 ID），对 pass 项调用 `/api/v2/item/add`，`folders=[对应ID]`，`tags=[画师, 分类, 日期]`，`annotation` 写评分理由，`website` 写来源页；
   - 无 Eagle：按 `分类/日期` 建本地目录，写 `manifest.json`，并生成一张 `index.html` 画廊。
6. **日报**：用 Pillow 把当日 pass 图拼成 5×10 网格墙（标注画师与来源），生成 Markdown 摘要（新增数、各分类数量、画师列表、淘汰数），推送到飞书/Notion/企业微信/钉钉/GitHub Issue 或邮件；失败时推送错误摘要而不是静默。

### 5.3 评分 Prompt 骨架（可直接改）

```text
你是审美筛选员。请按六个维度对这张参考图打分（每项 1-10 整数）：
主体（主体清晰度与表现力）、环境（场景与空间完成度）、光影（光线质量与层次）、
氛围（情绪与叙事感）、构图（视觉引导与平衡）、风格（风格统一度与辨识度）。
同时从以下分类中选一个最匹配的：
00 待分类 / 01 场景环境 / 02 角色与二次元 / 03 道具与载具 /
04 光影与色彩 / 05 3D 材质与模型 / 06 动效与分镜 / 07 平面与运营。
只输出 JSON：{"scores":{...},"total":数字,"pass":布尔,"category":"...","reason":"..."}。
评分要严格，避免给普通截图高分；pass 阈值由系统配置决定，你只负责如实打分。
```

### 5.4 定时脚本骨架（Python 伪代码，非完整工程）

```python
# daily_aesthetic.py
import hashlib, json, pathlib, requests, imagehash
from PIL import Image

ROOT = pathlib.Path("aesthetic-library")
MANIFEST = ROOT / "manifest.json"
EAGLE = "http://localhost:41595"
FOLDERS = {
    "00 待分类": None, "01 场景环境": None, "02 角色与二次元": None,
    "03 道具与载具": None, "04 光影与色彩": None, "05 3D 材质与模型": None,
    "06 动效与分镜": None, "07 平面与运营": None,
}

def load_manifest():
    return json.loads(MANIFEST.read_text()) if MANIFEST.exists() else []

def canonical_url(u):
    # 去掉 utm_* 等追踪参数、统一末尾斜杠与协议
    ...

def already_seen(records, url, sha, phash):
    return any(r["source_page"] == canonical_url(url) or r["content_hash"] == sha
               or (r.get("phash") and imagehash.hex_to_hash(r["phash"]) - phash <= 5)
               for r in records)

def eagle_ensure_folder(name):
    # GET /api/v2/folder/list 按 name 查；没有则 POST /api/v2/folder/create
    ...

def eagle_add(item, folder_id):
    requests.post(f"{EAGLE}/api/v2/item/add", json={
        "url": item["image_url"], "name": item["title"],
        "tags": [item["artist"], item["category"], item["fetched_at"][:10]],
        "folders": [folder_id], "annotation": json.dumps(item["scores"], ensure_ascii=False),
        "website": item["source_page"],
    }, timeout=30).raise_for_status()

def main():
    records = load_manifest()
    for source in SOURCE_ADAPTERS:          # 每个 adapter 产出候选列表
        for cand in source.fetch():
            img = requests.get(cand["image_url"], timeout=20).content
            sha = hashlib.sha256(img).hexdigest()
            ph = imagehash.phash(Image.open(__import__("io").BytesIO(img)))
            if already_seen(records, cand["source_page"], sha, ph):
                continue
            scores = score_with_vlm(img, SCORE_PROMPT)   # 视觉模型调用
            if not scores["pass"]:
                save_reject(cand, scores)
                continue
            cat = scores["category"]
            folder_id = eagle_ensure_folder(cat) if EAGLE_UP else None
            eagle_add({**cand, "scores": scores}, folder_id) if EAGLE_UP else None
            records.append({**cand, "content_hash": sha, "phash": str(ph),
                            "category": cat, "scores": scores, "status": "pass"})
    MANIFEST.write_text(json.dumps(records, ensure_ascii=False, indent=2))
    build_contact_sheet(records)           # Pillow 5x10 网格墙
    push_daily_report(records)             # 飞书/Notion/群机器人

if __name__ == "__main__":
    main()
```

- 定时：`0 9 * * * cd /path && python3 daily_aesthetic.py >> logs/daily.log 2>&1`；或 GitHub Actions `schedule: cron: "0 1 * * *"`（UTC 01:00 = 北京 09:00）。
- 成本控制：先只对候选图（如每源每日 10–20 张）调用 VLM；用小尺寸缩略图评分；设置每日 token/费用上限与超时；评分失败的图进入待人工队列，不阻塞整批。

### 5.5 失败处理与幂等

- 网络/下载失败：指数退避重试 3 次，仍失败写入 `errors.jsonl` 并在日报中列出；
- 模型返回非法 JSON：重试一次并要求纯 JSON，仍失败则标记 `needs_review`，不自动归档；
- 重复运行：以来源 URL + 内容哈希 + 感知哈希三重判重，Eagle 侧也先查 `url`，避免重复入库；
- 空结果：区分「源无更新」与「采集失败」，后者要告警；
- 归档失败：图片先落本地 `inbox/`，下次运行补偿上传，不丢图。

## 六、「自进化」怎么做（推测性实现，非作者公开方案）

视频只说「自进化的工作流」，未展示机制。可落地的闭环是：

1. **人工反馈沉淀**：每天日报里的图可标记「保留/淘汰/分类错误」；淘汰样本与低分对照卡保留原因。
2. **规则周期性更新**：每周用反馈数据调整六维权重（例如构图长期被人工否决则提高其权重）、分类映射（如「05 3D 材质与模型」误判多则补充关键词/示例）、画师关注列表（新增/移除）。
3. **配置版本化**：`rubric.yaml`、`sources.yaml`、`folders.yaml` 进 Git，每次修改有 commit 与变更说明；模型 Prompt 与阈值变更可回溯。
4. **效果度量**：记录「自动通过率、人工推翻率、分类纠错率、重复率、日报打开率」，用数据决定是否调整，而不是凭感觉改 Prompt。
5. 若用 dot：把上述规则写成 dot 的长期指令/记忆，并让它在每周定时任务里汇总反馈、提出配置修改建议；**最终改权重与源列表建议人工确认后生效**，避免自动漂移。

## 七、未确认项与后续核实清单

- [ ] 作者实际使用的 bot/Agent 平台与 Skill 形态（视频未点名；「Skills」可能是通用叫法，也可能是特定平台）。
- [ ] 「多平台检索」具体是哪些数据源、是否使用官方 API、是否涉及登录态或爬虫；画面画师名是否为真实抓取。
- [ ] 六维评分的具体阈值、权重、模型（文案只带 `#Gemini #gpt` 话题，未说明实际调用）。
- [ ] 「自进化」的真实机制：是反馈调权、Prompt 自优化，还是仅营销措辞。
- [ ] Eagle 库的实际目录结构、是否有 MCP/插件、归档字段映射。
- [ ] 日报推送渠道（飞书/Notion/微信群/邮件等）与网格墙生成方式。
- [ ] 是否公开 Skill 源码/模板：截至 2026-12-14 未在视频文案、可见评论与公开搜索中找到；评论区 14 条中仅 5 条免登录可见，其余需登录，作者是否在隐藏评论或私信中发过链接无法确认。
- [ ] 视频由「哈吉米」生成，界面为概念演示的可能性高；若要验证真实流程，建议直接私信作者或等待其发布教程/源码。

## 八、参考来源

1. OpenAI 帮助中心《dot 入门指南》：https://help.openai.com/zh-hans-cn/articles/20001530-getting-started-with-your-dot
2. OpenAI《dot 正式登场》：https://openai.com/zh-Hans-CN/index/introducing-dots/
3. 36 氪《OpenAI 个人智能体要添新搭档……》（dots 模型路由报道）：https://36kr.com/p/4053977290118024
4. Eagle Web API - Item：https://developer.eagle.cool/web-api/zh-cn/api/item
5. Eagle Web API - Folder：https://developer.eagle.cool/web-api/zh-cn/api/folder
6. ArtStation Terms of Service（检索快照，含禁止 scrape/collect 条款与 AI 抓取设置说明）：http://www.shturl.cc/c6d184be85ad28a79fbe3d9443f8f262
7. pixiv 帮助中心《我投稿的插画被其他用户用在个人头像或封面图上》：https://www.pixiv.help/hc/zh-cn/articles/231498968-%E6%88%91%E6%8A%95%E7%A8%BF%E7%9A%84%E6%8F%92%E7%94%BB%E8%A2%AB%E5%85%B6%E4%BB%96%E7%94%A8%E6%88%B7%E7%94%A8%E5%9C%A8%E4%B8%AA%E4%BA%BA%E5%A4%B4%E5%83%8F%E6%88%96%E5%B0%81%E9%9D%A2%E5%9B%BE%E4%B8%8A
8. 第三方对 Pixiv 自动化聚合限制的整理（Scraperly）：https://scraperly.com/scrape/pixiv

> 本笔记仅用于个人学习与工作流复刻；视频画面事实来自公开页面截图，方案部分为基于公开文档的工程建议，不代表原作者实现，也不构成法律意见。
