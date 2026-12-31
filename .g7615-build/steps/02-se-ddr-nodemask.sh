#!/usr/bin/env bash
# Step 02 (group 2, A1 node-only neutralization).
#
# Keep the ZTE seddr driver compiled and linked, but remove the misc_register
# call so /dev/zx279133-seddr is never created. The 32 MiB DT reserved-memory
# region, telemetry, SDT bind, prepare/restore and all offload/qos call sites
# are left untouched for this first build. Other coupling patches are not
# modified.
set -euo pipefail

ASSET="/tmp/g7615-steps/assets/900-net-zx279133-se-ddr-nodemask.patch"
TARGET_DIR="target/linux/zte/patches-7.4"
TARGET="$TARGET_DIR/900-net-zx279133-se-ddr-nodemask.patch"

[ -f "$ASSET" ] || { echo "STEP02 missing asset: $ASSET"; exit 1; }
mkdir -p "$TARGET_DIR"
cp -v "$ASSET" "$TARGET"
echo "STEP02 OK: seddr misc node disabled (900 nodemask patch staged)"
