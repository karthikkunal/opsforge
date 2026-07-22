#!/usr/bin/env bash
set -euo pipefail
DEST="${1:-$HOME/opsforge}"
SRC="$(cd "$(dirname "$0")/.." && pwd)"
[ -d "$DEST" ] || { echo "OpsForge destination not found: $DEST" >&2; exit 1; }
cp -a "$SRC"/. "$DEST"/
echo "OpsForge v2 features applied to $DEST"
