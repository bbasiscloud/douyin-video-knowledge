#!/usr/bin/env bash
# 日更采集包装脚本：拉取 picsum 公开素材 → 采集 → 重建索引。
# 仅提供思路，不替用户配置实际 cron。
#
# 用法：
#   bash scripts/run_daily.sh                 # 默认拉取 12 条
#   PICSUM_N=20 bash scripts/run_daily.sh     # 自定义条数
#   bash scripts/run_daily.sh --no-download   # 透传其他 Python 参数

set -euo pipefail

# 脚本所在目录 → design-assets 根目录（不依赖调用时的 cwd）
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

PICSUM_N="${PICSUM_N:-12}"

cd "${ROOT_DIR}"

python3 scripts/collect_design_assets.py \
  --manifest data/seed_manifest.json \
  --config config.json \
  --fetch-picsum "${PICSUM_N}" \
  "$@"

echo "[run_daily] 完成。索引：${ROOT_DIR}/index.md；元数据：${ROOT_DIR}/metadata.jsonl"
