#!/usr/bin/env bash
# Step 01: #47 ROOT_DEV hijack fix + PCIe dual-HIF/D3cold hardening + pci=pcie_bus_safe
set -euo pipefail
MAIN="https://raw.githubusercontent.com/OpenONU/OpenONU/aef5fc5599e4bac2e1719e279bd0cce956f18c8a"
fetch() { curl -fsSL --retry 3 "$MAIN/$1" -o "$1"; }
fetch target/linux/generic/hack-7.4/420-mtd-support-OpenWrt-s-MTD_ROOTFS_ROOT_DEV.patch
fetch target/linux/zte/patches-7.4/242-pci-zx279133-pcie.patch
fetch target/linux/zte/zx279133/config-7.4
echo "STEP01 OK: #47 + PCIe 242 + cmdline"
