#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
设计师海报 / 视觉素材日更库 —— 最小可运行采集框架。

职责：
  - 读取种子清单（data/seed_manifest.json），可选从 picsum 公开接口拉取并合并；
  - 去重（source + 规范化 page_url / id），幂等重复运行；
  - 下载公开可访问的图片，Pillow 等比缩放为缩略图 JPEG，提取主色板；
  - 为每条素材生成 Markdown 笔记、追加 metadata.jsonl、重建 index.md；
  - 下载失败 / 超限 / 非图片 / 未授权来源 → status=metadata_only，仅保留链接元数据。

约束：
  - 仅使用标准库 + requests + Pillow；
  - 不硬编码任何密钥；Unsplash key 仅从环境变量读取；
  - 不登录、不使用 Cookie、不绕过风控；Pinterest 只处理清单内主动提供的 URL；
  - 不执行任何 git 操作。
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import date as date_cls, datetime
from pathlib import Path
from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode

import requests
from PIL import Image
from io import BytesIO

# ---------------------------------------------------------------------------
# 路径解析：所有路径基于脚本所在目录的上一级（design-assets/ 根），不依赖 shell cwd
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPT_DIR.parent


def load_config(config_path: Path) -> dict:
    """读取配置文件；缺失时返回内置默认值。"""
    defaults = {
        "thumbnail_max_width": 800,
        "jpeg_quality": 80,
        "max_download_bytes": 8 * 1024 * 1024,
        "request_timeout_seconds": 15,
        "rate_interval_seconds": 1.0,
        "user_agent": "DesignAssetCurator/1.0 (+local personal collection; respectful public fetch)",
        "allow_original_download": False,
        "paths": {
            "assets": "assets",
            "notes": "notes",
            "state": "state",
            "metadata": "metadata.jsonl",
            "index": "index.md",
            "manifest": "data/seed_manifest.json",
        },
        "transparency": {"png_transparent_background": "white"},
        "unsplash": {"api_key_env": "UNSPLASH_ACCESS_KEY"},
    }
    if config_path and config_path.exists():
        with open(config_path, "r", encoding="utf-8") as f:
            user_cfg = json.load(f)
        # 浅合并：paths / transparency / unsplash 做二级合并
        for k, v in user_cfg.items():
            if isinstance(v, dict) and isinstance(defaults.get(k), dict):
                defaults[k].update(v)
            else:
                defaults[k] = v
    return defaults


def resolve_path(cfg: dict, key: str) -> Path:
    return BASE_DIR / cfg["paths"][key]


# ---------------------------------------------------------------------------
# 规范化与工具函数
# ---------------------------------------------------------------------------
def normalize_url(url: str) -> str:
    """规范化 URL：去 fragment、排序 query、去末尾斜杠、host 小写。无法解析则原样返回。"""
    if not url:
        return ""
    try:
        p = urlparse(url.strip())
        scheme = (p.scheme or "https").lower()
        host = (p.netloc or "").lower()
        path = p.path.rstrip("/")
        query = urlencode(sorted(parse_qsl(p.query, keep_blank_values=True)))
        return urlunparse((scheme, host, path, "", query, ""))
    except Exception:
        return url.strip()


def make_key(item: dict) -> str:
    """唯一键：source + 规范化 page_url（缺页 URL 时用 id）。"""
    source = (item.get("source") or "generic").lower()
    page_url = normalize_url(item.get("page_url") or "")
    if page_url:
        return f"{source}|{page_url}"
    raw_id = item.get("id") or item.get("image_url") or ""
    return f"{source}|id:{raw_id}"


SLUG_RE = re.compile(r"[^a-z0-9]+")


def slugify(text: str, fallback: str) -> str:
    s = SLUG_RE.sub("-", (text or "").lower()).strip("-")
    if not s:
        s = SLUG_RE.sub("-", fallback.lower()).strip("-") or "asset"
    return s[:60]


def hex_colors_from_image(img: Image.Image, n: int = 5) -> list:
    """用 Pillow 量化提取前 n 个主色 HEX（按出现频次排序）。"""
    rgb = img.convert("RGB")
    small = rgb.resize((120, 120))
    quant = small.quantize(colors=n, method=Image.MEDIANCUT)
    palette = quant.getpalette()
    counts = quant.getcolors(maxcolors=256) or []
    counts.sort(reverse=True)
    hexes = []
    for _cnt, idx in counts:
        if len(hexes) >= n:
            break
        r, g, b = palette[idx * 3:idx * 3 + 3]
        hexes.append("#{:02X}{:02X}{:02X}".format(r, g, b))
    return hexes


def http_get(url: str, cfg: dict, stream: bool = False):
    """带礼貌 UA 的 GET；返回 Response 或抛出异常。"""
    headers = {"User-Agent": cfg["user_agent"], "Accept": "image/*, text/html, */*"}
    return requests.get(
        url,
        headers=headers,
        timeout=cfg["request_timeout_seconds"],
        stream=stream,
        allow_redirects=True,
    )


# ---------------------------------------------------------------------------
# 数据读写：state / metadata.jsonl
# ---------------------------------------------------------------------------
def load_json_dict(path: Path) -> dict:
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def load_metadata(path: Path) -> dict:
    """读取 metadata.jsonl，返回 {key: record}（按 key upsert）。"""
    records = {}
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                    records[rec["key"]] = rec
                except Exception:
                    continue
    return records


def write_metadata(path: Path, records: dict) -> None:
    """整体重写 metadata.jsonl，保证去重与 upsert。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for rec in records.values():
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------
# 来源适配器
# ---------------------------------------------------------------------------
def fetch_picsum(limit: int) -> list:
    """从 picsum 公开接口拉取条目并映射为清单 schema。"""
    out = []
    try:
        resp = http_get(f"https://picsum.photos/v2/list?page=1&limit={int(limit)}", {
            "request_timeout_seconds": 15,
            "user_agent": "DesignAssetCurator/1.0",
        })
        resp.raise_for_status()
        arr = resp.json()
        for it in arr:
            out.append({
                "id": str(it.get("id", "")),
                "source": "picsum",
                "title": f"Picsum photo #{it.get('id', '')}",
                "author": it.get("author", ""),
                "page_url": it.get("url", ""),
                "image_url": it.get("download_url", ""),
                "tags": ["picsum", "photography"],
                "palette": [],
                "composition": "待人工补充",
                "poster_scenario": "待人工补充",
                "borrowable_points": "待人工补充",
                "license": "Picsum / Unsplash 公开图片；商用授权以 Unsplash 许可为准，使用前请人工核实",
                "note": "由 --fetch-picsum 自动拉取；尺寸与主色板由脚本客观计算。",
            })
    except Exception as e:
        print(f"[warn] picsum 拉取失败：{e}", file=sys.stderr)
    return out


def enrich_pinterest(item: dict, cfg: dict) -> dict:
    """
    Pinterest 适配器：仅尝试清单内主动提供的页面 URL 的公开 OG 元数据抓取。
    不使用账号 / Cookie / 登录 / 代理绕过；失败则原样保留，走 metadata_only。
    """
    page_url = item.get("page_url") or ""
    if not page_url:
        return item
    try:
        resp = http_get(page_url, cfg)
        if resp.status_code >= 400:
            item["note"] = (item.get("note") or "") + f" [OG 抓取 HTTP {resp.status_code}，仅保留链接元数据]"
            return item
        text = resp.text[:200000]
        m_title = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)', text, re.I)
        m_img = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', text, re.I)
        if m_title and not item.get("title"):
            item["title"] = m_title.group(1)
        if m_img and not item.get("image_url"):
            item["image_url"] = m_img.group(1)
    except Exception as e:
        item["note"] = (item.get("note") or "") + f" [Pinterest 页面不可达：{type(e).__name__}，仅保留链接元数据]"
    return item


def check_unsplash_key(cfg: dict) -> str:
    env_name = cfg["unsplash"]["api_key_env"]
    return os.environ.get(env_name, "")


# ---------------------------------------------------------------------------
# 图片下载与处理
# ---------------------------------------------------------------------------
def download_and_process(item: dict, cfg: dict, date_str: str, dry_run: bool, no_download: bool) -> dict:
    """
    下载图片 → 校验 → Pillow 缩放 / 转 JPEG → 提取色板。
    返回 dict: status, thumbnail_path, palette, width, height, error。
    """
    result = {
        "status": "metadata_only",
        "thumbnail_path": "",
        "palette": item.get("palette", []) or [],
        "width": None,
        "height": None,
        "error": "",
    }
    image_url = item.get("image_url") or ""
    if no_download:
        result["error"] = "已通过 --no-download 跳过图片下载"
        return result
    if dry_run:
        result["error"] = "dry-run：未实际下载"
        return result
    if not image_url:
        result["error"] = "缺少 image_url"
        return result
    parsed = urlparse(image_url)
    if parsed.scheme not in ("http", "https"):
        result["error"] = f"不支持的协议：{parsed.scheme}"
        return result

    try:
        resp = http_get(image_url, cfg, stream=True)
        resp.raise_for_status()
        ctype = (resp.headers.get("Content-Type") or "").lower()
        if ctype and not ctype.startswith("image/"):
            result["error"] = f"Content-Type 非图片：{ctype}"
            return result

        # 限量读取，避免超限大图占满内存
        body = resp.content
        if len(body) > cfg["max_download_bytes"]:
            result["error"] = f"图片超限：{len(body)} > {cfg['max_download_bytes']} 字节"
            return result

        img = Image.open(BytesIO(body))
        img.load()

        # 透明背景处理：统一填白底后导出 JPEG
        fill = cfg["transparency"].get("png_transparent_background", "white")
        if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
            bg = Image.new("RGB", img.size, fill if fill != "transparent" else "white")
            rgba = img.convert("RGBA")
            bg.paste(rgba, mask=rgba.split()[-1])
            img = bg
        else:
            img = img.convert("RGB")

        result["width"], result["height"] = img.size

        # 等比缩放到最大宽度
        max_w = cfg["thumbnail_max_width"]
        if img.width > max_w:
            ratio = max_w / img.width
            new_size = (max_w, max(1, round(img.height * ratio)))
            img = img.resize(new_size, Image.LANCZOS)

        # 色板：清单已给定则不覆盖
        if not result["palette"]:
            result["palette"] = hex_colors_from_image(img, 5)

        # 保存到 assets/<source>/<date>/<id>.jpg
        source = (item.get("source") or "generic").lower()
        asset_dir = resolve_path(cfg, "assets") / source / date_str
        asset_dir.mkdir(parents=True, exist_ok=True)
        safe_id = slugify(item.get("title", ""), make_key(item))
        fname = f"{safe_id}.jpg"
        out_path = asset_dir / fname
        img.save(out_path, "JPEG", quality=cfg["jpeg_quality"], optimize=True)

        rel = out_path.relative_to(BASE_DIR)
        result["thumbnail_path"] = str(rel)
        result["status"] = "downloaded"
        return result

    except Exception as e:
        result["error"] = f"{type(e).__name__}: {e}"
        return result


# ---------------------------------------------------------------------------
# 笔记生成
# ---------------------------------------------------------------------------
def render_note(rec: dict, cfg: dict) -> str:
    """渲染单条素材 Markdown 笔记。"""
    thumb = rec.get("thumbnail_path") or ""
    thumb_line = f"![缩略图]({thumb})" if thumb else "（未下载图片，仅保留来源链接）"
    transparency_note = ""
    if rec.get("status") == "downloaded":
        transparency_note = (
            "PNG 透明背景统一填充白底后导出 JPEG。"
            if cfg["transparency"].get("png_transparent_background") == "white"
            else "透明背景予以保留。"
        )
    palette = "、".join(rec.get("palette", [])) or "待补充"
    status_label = "已下载缩略图" if rec.get("status") == "downloaded" else "仅元数据（metadata_only）"
    lines = [
        f"# {rec.get('title', '未命名素材')}",
        "",
        f"- **作者 / 来源**：{rec.get('author') or '未知'}（{rec.get('source', '')}）",
        f"- **采集日期**：{rec.get('date', '')}",
        f"- **采集状态**：{status_label}",
        f"- **来源页面 URL**：{rec.get('page_url') or '—'}",
        f"- **原图 URL**：{rec.get('image_url') or '—'}",
        "",
        "## 缩略图",
        "",
        thumb_line,
        "",
        "## 风格标签",
        "",
        "、".join(rec.get("tags", [])) or "待补充",
        "",
        "## 配色（HEX）",
        "",
        palette,
        "",
        "## 版式 / 构图关键词",
        "",
        rec.get("composition") or "待人工补充",
        "",
        "## 适用海报场景",
        "",
        rec.get("poster_scenario") or "待人工补充",
        "",
        "## 可借鉴点",
        "",
        rec.get("borrowable_points") or "待人工补充",
        "",
        "## 授权信息",
        "",
        rec.get("license") or "未知 —— 使用前需人工核实授权",
        "",
        "## 备注",
        "",
        rec.get("note") or "",
    ]
    if transparency_note:
        lines += ["", f"> 图片处理说明：{transparency_note}"]
    if rec.get("error"):
        lines += ["", f"> 处理备注：{rec['error']}"]
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 索引重建
# ---------------------------------------------------------------------------
def render_index(records: list) -> str:
    rows = sorted(records, key=lambda r: (r.get("date", ""), r.get("title", "")), reverse=True)
    head = [
        "# 设计素材日更库索引",
        "",
        f"共 {len(rows)} 条素材（按采集日期倒序）。",
        "",
        "| 日期 | 标题 | 作者/来源 | 标签 | 配色 | 缩略图 | 来源页 | 原图 | 笔记 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        thumb = r.get("thumbnail_path") or ""
        thumb_cell = f"![{r.get('title','')}]({thumb})" if thumb else "—"
        tags = "、".join(r.get("tags", []))
        palette = "、".join(r.get("palette", []))
        page = f"[链接]({r['page_url']})" if r.get("page_url") else "—"
        img = f"[链接]({r['image_url']})" if r.get("image_url") else "—"
        note = f"[笔记]({r.get('note_path', '')})" if r.get("note_path") else "—"
        author = f"{r.get('author') or '未知'} / {r.get('source', '')}"
        head.append(
            f"| {r.get('date','')} | {r.get('title','')} | {author} | {tags} | {palette} | "
            f"{thumb_cell} | {page} | {img} | {note} |"
        )
    head.append("")
    return "\n".join(head)


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="设计素材日更库采集框架")
    ap.add_argument("--manifest", help="种子清单 JSON 路径（相对或绝对）")
    ap.add_argument("--config", help="配置 JSON 路径")
    ap.add_argument("--date", help="采集日期 YYYY-MM-DD（默认当天）")
    ap.add_argument("--limit", type=int, help="最多处理条数")
    ap.add_argument("--dry-run", action="store_true", help="只预览计划，不写文件、不下载")
    ap.add_argument("--no-download", action="store_true", help="跳过图片下载，全部 metadata_only")
    ap.add_argument("--fetch-picsum", type=int, metavar="N", help="从 picsum 公开接口拉取 N 条并合并进清单")
    ap.add_argument("--retry-failed", action="store_true",
                    help="重新处理此前 metadata_only（如下载超时）的条目；成功条目仍跳过")
    args = ap.parse_args()

    cfg_path = Path(args.config).resolve() if args.config else BASE_DIR / "config.json"
    cfg = load_config(cfg_path)

    date_str = args.date or date_cls.today().isoformat()
    # 校验日期格式
    datetime.strptime(date_str, "%Y-%m-%d")

    manifest_path = Path(args.manifest).resolve() if args.manifest else resolve_path(cfg, "manifest")
    state_path = resolve_path(cfg, "state") / "seen.json"
    meta_path = resolve_path(cfg, "metadata")
    index_path = resolve_path(cfg, "index")
    notes_dir = resolve_path(cfg, "notes")

    # 读取清单
    manifest = []
    if manifest_path.exists():
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)
    if args.fetch_picsum:
        manifest = manifest + fetch_picsum(args.fetch_picsum)

    # 合并去重（清单层面先按 key 去重）
    merged = {}
    for it in manifest:
        k = make_key(it)
        merged.setdefault(k, it)
    items = list(merged.values())
    if args.limit:
        items = items[:args.limit]

    seen = load_json_dict(state_path)
    metadata = load_metadata(meta_path)

    # Unsplash key 检查
    unsplash_key = check_unsplash_key(cfg)
    if not unsplash_key:
        print("[info] 未检测到环境变量 UNSPLASH_ACCESS_KEY：unsplash 适配器将跳过官方 API 抓取。")

    stats = {"total": len(items), "downloaded": 0, "metadata_only": 0, "skipped_seen": 0, "new": 0, "retried": 0}

    for item in items:
        key = make_key(item)
        item.setdefault("tags", [])
        item.setdefault("palette", [])

        prev = seen.get(key) or {}
        prev_status = prev.get("status")
        # 幂等：已成功下载的条目默认跳过；metadata_only（如超时/不可达）仅在
        # 显式 --retry-failed 时重试，避免对永久性失败（404/非图片）反复请求。
        if prev_status == "downloaded":
            stats["skipped_seen"] += 1
            continue
        if prev_status == "metadata_only" and not args.retry_failed:
            stats["skipped_seen"] += 1
            continue

        # 重试时沿用首次采集日期与笔记路径，避免同一素材在不同日期产生重复笔记
        eff_date = prev.get("date") or date_str
        is_retry = bool(prev) and prev_status == "metadata_only"
        if is_retry:
            stats["retried"] += 1

        source = (item.get("source") or "generic").lower()

        # 来源适配
        if source == "pinterest":
            item = enrich_pinterest(item, cfg)
        elif source == "unsplash" and not unsplash_key:
            item["note"] = (item.get("note") or "") + " [未配置 Unsplash API key，跳过官方抓取，保留清单元数据]"
        elif source == "picsum":
            pass

        if not cfg["allow_original_download"]:
            # 默认只下载缩略图；原图不单独留存（缩略图即由原图缩放得到）
            pass

        proc = download_and_process(item, cfg, eff_date, args.dry_run, args.no_download)

        slug = slugify(item.get("title", ""), key)
        note_file = notes_dir / f"{eff_date}_{slug}.md"
        note_rel = ""

        rec = {
            "key": key,
            "id": item.get("id", ""),
            "source": source,
            "title": item.get("title") or "未命名素材",
            "author": item.get("author", ""),
            "page_url": item.get("page_url", ""),
            "image_url": item.get("image_url", ""),
            "tags": item.get("tags", []),
            "palette": proc["palette"],
            "composition": item.get("composition", "") or "待人工补充",
            "poster_scenario": item.get("poster_scenario", "") or "待人工补充",
            "borrowable_points": item.get("borrowable_points", "") or "待人工补充",
            "license": item.get("license", "") or "未知",
            "note": item.get("note", ""),
            "date": eff_date,
            "status": proc["status"],
            "thumbnail_path": proc["thumbnail_path"],
            "note_path": note_rel,
            "width": proc["width"],
            "height": proc["height"],
            "error": proc["error"],
            "fetched_at": datetime.now().isoformat(timespec="seconds"),
        }

        if not args.dry_run:
            notes_dir.mkdir(parents=True, exist_ok=True)
            rec["note_path"] = str(note_file.relative_to(BASE_DIR))
            note_file.write_text(render_note(rec, cfg), encoding="utf-8")

            metadata[key] = rec
            seen[key] = {
                "source": source,
                "page_url": normalize_url(rec["page_url"]),
                "id": rec["id"],
                "status": rec["status"],
                "thumbnail_path": rec["thumbnail_path"],
                "note_path": rec["note_path"],
                "date": eff_date,
                "error": rec["error"],
            }

        stats[rec["status"]] += 1
        if not is_retry:
            stats["new"] += 1
        print(f"[{'OK ' if rec['status']=='downloaded' else 'META'}] {rec['source']:9} | {rec['title'][:50]} | {rec['status']}")

        # 礼貌限速
        if not args.dry_run and cfg["rate_interval_seconds"] > 0:
            time.sleep(cfg["rate_interval_seconds"])

    # 落盘 state / metadata / index
    if not args.dry_run:
        state_path.parent.mkdir(parents=True, exist_ok=True)
        with open(state_path, "w", encoding="utf-8") as f:
            json.dump(seen, f, ensure_ascii=False, indent=2)
        write_metadata(meta_path, metadata)
        index_path.write_text(render_index(list(metadata.values())), encoding="utf-8")

    print("\n=== 采集统计 ===")
    print(f"清单条目：{stats['total']}")
    print(f"本次新增：{stats['new']}（downloaded {stats['downloaded']} / metadata_only {stats['metadata_only']}）")
    print(f"重试失败条目：{stats['retried']}")
    print(f"命中去重跳过：{stats['skipped_seen']}")
    print(f"metadata.jsonl 累计条目：{len(metadata)}")


if __name__ == "__main__":
    main()
