# video-scripts

抖音视频解析文案仓库。手机端发送链接 → 解析整理为 Markdown → 提交到本仓库 → 电脑端 agent 定时拉取后读取学习。

## 目录说明

- `scripts/`：每条视频一个 Markdown 文件，命名格式 `YYYY-MM-DD_主题关键词.md`
- `index.md`：全部视频索引（标题、作者、链接、标签、文件路径）
- `pull_and_learn.sh`：电脑端定时拉取脚本

## 单条文件字段

```
# 标题
- 作者：
- 链接：
- 时长：
- 分类：
- 风格标签：
- 解析日期：

## 口播文案
（原始完整文案，不删减、不用省略号）

## 结构骨架
开场钩子：
分点：
结尾引导：

## 可借鉴点
（批注：选题、钩子、结构、话术等可复用之处）
```

## 电脑端使用

1. 克隆仓库到本地：`git clone <仓库地址>`
2. 定期拉取（示例每 30 分钟）：把 `pull_and_learn.sh` 加入 cron
3. 让 Codex / 反重力读取 `scripts/` 目录，提炼模板或仿写脚本

## 设计素材库（海报 / 视觉日更）

[`design-assets/`](design-assets/) 是独立的设计师灵感素材库：按日保存压缩缩略图、主色板、Markdown 笔记与 JSON 元数据，支持去重、幂等重跑和下载失败降级。

```bash
cd design-assets
pip install pillow requests
python3 scripts/collect_design_assets.py --fetch-picsum 12   # 采集并重建索引
```

- 素材索引：[`design-assets/index.md`](design-assets/index.md)
- 来源与版权边界：[`design-assets/docs/source-policy.md`](design-assets/docs/source-policy.md)
- 合规原则：不登录、不绕风控、不批量抓取高清原图；Pinterest 仅支持手动提交 URL 的元数据导入，Unsplash 检索需 `UNSPLASH_ACCESS_KEY`。
- 定时日更：参考 `design-assets/README.md` 中的 crontab 示例与 `scripts/run_daily.sh`，需自行配置。
