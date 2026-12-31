#!/usr/bin/env bash
# Step 04 (group 2, A2 stage 2: C-side stripping of the seddr driver references).
#
# After 901 the reserved-memory region and yaml enum are gone. This patch strips
# the C-side references that keep the seddr driver wired in:
#  - drop zx279133-seddr.o from the ZTE driver Makefile;
#  - remove se_*/seddr_* struct fields, DT probe block, prepare/restore calls,
#    offload/qos/meter wrappers and ops bindings;
#  - keep the ABI state field seddr_mb, the status strings and the kreq/sreq
#    passthrough; seddr_mb values are hard-coded to 0U.
# The seddr.c / seddr.h / zte_seddr.h objects remain in the tree but are no
# longer compiled or linked. The rx_sqm_port_hits field and the port_hw_hits
# chain are retained.
set -euo pipefail

ASSET="/tmp/g7615-steps/assets/902-net-zx279133-se-ddr-c-stripping.patch"
TARGET_DIR="target/linux/zte/patches-7.4"
TARGET="$TARGET_DIR/902-net-zx279133-se-ddr-c-stripping.patch"

[ -f "$ASSET" ] || { echo "STEP04 missing asset: $ASSET"; exit 1; }
mkdir -p "$TARGET_DIR"
cp -v "$ASSET" "$TARGET"
echo "STEP04 OK: seddr C-side references stripped (902 patch staged)"
