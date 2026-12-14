# 设计师海报 / 视觉素材日更库（design-assets）

一个最小可运行的本地采集框架：把公开可下载的视觉素材（海报、版式、配色、摄影参考等）
按日归档，生成缩略图、主色板、Markdown 笔记与索引，支持幂等重复运行与去重降级。

> 本目录只管理 `design-assets/` 自身的数据与脚本；仓库根目录的 `index.md`、`README.md`、
> `scripts/` 由他人整合，本框架不修改、也不执行任何 git 操作。

## 目录结构

```
design-assets/
├── README.md                  # 本说明
├── config.json                # 配置（无任何密钥）
├── metadata.jsonl            # 运行后生成：每条素材一行 JSON（按 key upsert 去重）
├── index.md                  # 运行后重建：素材库专用索引（表格，日期倒序）
├── scripts/
│   ├── collect_design_assets.py   # 主采集脚本（CLI）
│   └── run_daily.sh               # 日更包装脚本（不配置实际 cron）
├── data/
│   └── seed_manifest.json     # 种子清单（手工维护的初始素材条目）
├── state/
│   └── seen.json              # 运行后生成：已处理唯一键与文件路径（去重状态）
├── notes/
│   └── YYYY-MM-DD_<slug>.md   # 每条素材一篇笔记
└── assets/
    └── <source>/<YYYY-MM-DD>/<id>.jpg   # 压缩缩略图 JPEG
```

## 安装

仅依赖标准库 + `requests` + `Pillow`：

```bash
pip install pillow requests
```

## 运行命令

在 `design-assets/` 目录下（脚本内部按自身位置解析路径，不依赖调用时的 cwd）：

```bash
# 基础采集（使用种子清单 + 配置）
python3 scripts/collect_design_assets.py \
  --manifest data/seed_manifest.json \
  --config config.json

# 从 picsum 公开接口拉取 12 条并合并进清单（自动去重）
python3 scripts/collect_design_assets.py --fetch-picsum 12

# 指定日期 / 限量条数 / 预览不落地
python3 scripts/collect_design_assets.py --date 2026-12-14 --limit 20 --dry-run

# 只保留元数据，不下载图片（全部 metadata_only）
python3 scripts/collect_design_assets.py --no-download

# 日更包装脚本（环境变量 PICSUM_N 控制条数，默认 12）
PICSUM_N=20 bash scripts/run_daily.sh
```

### CLI 参数

| 参数 | 说明 |
| --- | --- |
| `--manifest <path>` | 种子清单 JSON 路径（默认 `data/seed_manifest.json`） |
| `--config <path>` | 配置 JSON 路径（默认 `config.json`） |
| `--date <YYYY-MM-DD>` | 采集日期，默认当天 |
| `--limit <N>` | 最多处理条数 |
| `--dry-run` | 只打印计划，不写文件、不下载 |
| `--no-download` | 跳过图片下载，全部记为 `metadata_only` |
| `--fetch-picsum <N>` | 从 picsum 公开接口拉取 N 条并合并（去重） |
| `--retry-failed` | 重新处理此前 `metadata_only`（如下载超时）的条目；已下载成功的仍跳过。重试沿用首次采集日期，覆盖原笔记，不产生重复文件 |

## 清单字段说明（`data/seed_manifest.json`）

数组，每条素材字段：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string（可选） | 来源内部 ID；缺省时用规范化页面 URL 参与唯一键 |
| `source` | string | `pinterest` / `unsplash` / `picsum` / `generic` |
| `title` | string | 标题；未知可留空，由脚本补「未命名素材」 |
| `author` | string | 作者；无法客观确认时留空，**禁止编造** |
| `page_url` | string | 来源页面 URL |
| `image_url` | string | 图片直链 |
| `tags` | string[] | 风格 / 分类标签 |
| `palette` | string[] | 主色 HEX；留空时由脚本从图片客观计算，已给值不覆盖 |
| `composition` | string | 版式 / 构图关键词；允许空串或「待人工补充」 |
| `poster_scenario` | string | 适用海报场景；同上 |
| `borrowable_points` | string | 可借鉴点；同上 |
| `license` | string | 授权信息；无法确认时写「未知」并提示人工核实 |
| `note` | string | 备注 |

> 定性分析（构图、场景、借鉴点）在人工补充前统一为「待人工补充」；脚本只客观计算
> **图片尺寸**与**主色板**，不臆造作者、标题、授权或设计评价。

## 去重与日期目录规则

- 唯一键 = `source + "|" + 规范化 page_url`（无页面 URL 时退化为 `source + "|" + id`）。
- 规范化：host 小写、去 fragment、query 排序、去末尾斜杠。
- `state/seen.json` 记录已处理键、状态、缩略图、笔记路径与最近错误；重复运行跳过已处理条目，
  不重复下载、不重复追加索引行。
- 下载超时等临时失败会记为 `metadata_only`；默认不自动重试（避免对 404/非图片等永久失败反复请求），
  可加 `--retry-failed` 显式重试，成功后补全缩略图与色板。
- 缩略图归档目录：`assets/<source>/<YYYY-MM-DD>/`，日期来自 `--date`（默认当天）。
- `metadata.jsonl` 整体按 key 重写，保证 upsert 去重；`index.md` 每次由全部元数据重建。

## 图片处理规则

- 仅下载 `http/https` 且 `Content-Type: image/*`、体积不超过 `max_download_bytes`（默认 8 MB）的图片。
- Pillow 等比缩放到 `thumbnail_max_width`（默认 800 px），导出 JPEG（`jpeg_quality` 默认 80）。
- PNG 透明背景按配置统一填白底后导出 JPEG（选择在笔记中注明）。
- 色板：图片未自带 `palette` 时，量化提取前 5 个主色 HEX。
- 下载失败 / 超时 / 超限 / 非图片 / 协议不支持 → `status=metadata_only`，笔记注明
  「未下载图片，仅保留来源链接」与错误原因。

## 图片与版权边界

- 只下载公开可访问的缩略图，不批量抓取高清原图（`allow_original_download` 默认 `false`）。
- 始终保留来源页面、原图链接与授权字段；商用前必须人工核实授权。
- **Pinterest**：本环境 `pinterest.com` / `i.pinimg.com` 不可达。适配器只处理清单里
  **主动提供**的 Pin 页面 / 图片 URL，尝试公开 OG 元数据抓取；失败即降级为链接元数据。
  **不使用账号密码、Cookie、登录态或代理绕过风控。**
- **Unsplash**：官方 API key 只从环境变量 `UNSPLASH_ACCESS_KEY` 读取；未设置时 unsplash
  适配器跳过并提示，脚本内不保存任何密钥。
- 定性设计解读留待人工完成；脚本不产出未经核实的作者归属或许可结论。

## 定时方案（思路，不替用户创建定时任务）

框架不安装、不启用任何 cron。如需日更，可自行在系统 crontab 中调用包装脚本，例如：

```cron
# 每天 09:10 采集 12 条（路径按实际安装位置替换）
10 9 * * * cd /path/to/design-assets && PICSUM_N=12 bash scripts/run_daily.sh >> logs/run_daily.log 2>&1
```

`run_daily.sh` 已封装「进入根目录 → 调用 Python 采集 → 重建索引 / 元数据」流程；
日志目录需自行创建。

## 接入外部来源

### Unsplash API key

```bash
export UNSPLASH_ACCESS_KEY="你的 key"   # 仅会话环境变量，不写入 config.json
```

未设置时 unsplash 条目保留清单元数据并标记跳过，不会报错中断。

### 手动导入 Pinterest / 其他 URL

在 `data/seed_manifest.json` 中追加条目，填写 `page_url`、`image_url`、`tags`、
`license` 等；脚本会尝试公开抓取，不可达时自动降级为 `metadata_only`，后续人工补图。
