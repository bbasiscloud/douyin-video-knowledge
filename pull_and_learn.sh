#!/usr/bin/env bash
# 定时拉取仓库最新解析文案，供 Codex / 反重力读取学习
set -e

REPO_DIR="$HOME/video-scripts"

cd "$REPO_DIR"
git pull --ff-only

# 拉取完成后，由本地 agent 读取 scripts/ 目录：
# - 提炼选题方向、口播结构、开头钩子、结尾话术模板
# - 或基于已有脚本仿写新主题初稿
echo "[$(date '+%Y-%m-%d %H:%M:%S')] 已拉取最新 scripts/ 文案"
