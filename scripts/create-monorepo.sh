#!/usr/bin/env bash
set -euo pipefail
GLABFLOW=${1:?glabflow path required}
COMPOSER=${2:?debian-composer path required}
DEST=${3:-$HOME/opsforge}
PACK_ROOT=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$DEST/services"
cp -R "$GLABFLOW" "$DEST/services/glabflow"
cp -R "$COMPOSER" "$DEST/services/debian-composer"
find "$PACK_ROOT" -mindepth 1 -maxdepth 1 ! -name scripts -exec cp -R {} "$DEST" \;
cp -R "$PACK_ROOT/scripts" "$DEST/scripts"
echo "OpsForge monorepo created at $DEST"
