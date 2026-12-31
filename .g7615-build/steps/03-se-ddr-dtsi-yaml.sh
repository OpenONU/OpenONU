#!/usr/bin/env bash
# Step 03 (group 2, A2 stage 1: DTSI reclaim + yaml enum only).
#
# Deterministic, link-safe slice: drop the 32 MiB se_ddr_reserved reserved-memory
# node and its nppt memory-region/names entry from the ZX279132 DTSI, and remove
# the se-ddr binding enum/description from the nppt yaml. The seddr driver object,
# all C struct fields, prepare/restore/offload call sites and wrappers stay
# compiled and linked in this stage; with the DT region absent the driver takes
# the no-se-ddr degrade path. No C source or Makefile is touched here.
set -euo pipefail

ASSET="/tmp/g7615-steps/assets/901-net-zx279133-se-ddr-dtsi-yaml.patch"
TARGET_DIR="target/linux/zte/patches-7.4"
TARGET="$TARGET_DIR/901-net-zx279133-se-ddr-dtsi-yaml.patch"

[ -f "$ASSET" ] || { echo "STEP03 missing asset: $ASSET"; exit 1; }
mkdir -p "$TARGET_DIR"
cp -v "$ASSET" "$TARGET"
echo "STEP03 OK: SE-DDR DT region and yaml enum removed (901 patch staged)"
