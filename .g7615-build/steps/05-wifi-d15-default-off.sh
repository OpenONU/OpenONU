#!/usr/bin/env bash
# Step 05: default wifi_d15_en=N (linux-sw-only Wi-Fi fastpath) at build time.
#
# Why: in the r16 baseline the npu driver declares
#   static bool wifi_d15_en = true;      (MODULE_PARM_DESC ... default: Y)
# so a fresh flash boots with D-15/NPU Wi-Fi fastpath enabled, which breaks
# Wi-Fi client traffic (uplink packets dropped by fnoffload) until userspace
# writes 0 to /sys/module/npu/parameters/wifi_d15_en. The squashfs
# /etc/modules.d/30-zte-npu only carries "npu vlan_offload=1" (generated from
# zte.mk MODPARAMS), and it is the ROM copy that kmodloader reads during the
# early /etc/modules-boot.d pass, so editing modules.d on the device does not
# help. Fix it in the firmware:
#   1) 428 patch: drop the "= true" initializer so the default is false (N)
#   2) 428 + 737 patches: MODULE_PARM_DESC text "(default: Y)" -> "(default: N)"
#      (both sides of the 737 hunk are updated so patch context stays valid)
#   3) zte.mk: append wifi_d15_en=0 to MODPARAMS.npu so the generated
#      /etc/modules.d/30-zte-npu passes the parameter at module load time
#      as a belt-and-braces guard.
set -euo pipefail

P428="target/linux/zte/patches-7.4/428-net-zx279133-wifi-woe-offload.patch"
P737="target/linux/zte/patches-7.4/737-net-zx279133-v3-zfp-debrand-phy-pon-tnl-mesh.patch"
MK="package/kernel/linux/modules/zte.mk"

for f in "$P428" "$P737" "$MK"; do
	[ -f "$f" ] || { echo "STEP05 missing file: $f"; exit 1; }
done

# sanity: expected baseline content present
grep -qx '+static bool wifi_d15_en = true;' "$P428" || { echo "STEP05 unexpected 428 content (wifi_d15_en default)"; exit 1; }
grep -q 'Auto-bind WLAN netdevs for D-15 NPU fastpath when hardware WOE is disabled (default: Y)' "$P428" || { echo "STEP05 unexpected 428 desc"; exit 1; }
grep -q '^[[:space:]]*MODPARAMS.npu:=vlan_offload=\$(if \$(CONFIG_ZTE_NPU_VLAN_OFFLOAD),1,0)$' "$MK" || { echo "STEP05 unexpected zte.mk MODPARAMS.npu"; exit 1; }

# 1) kernel default -> false (N)
sed -i 's/^+static bool wifi_d15_en = true;$/+static bool wifi_d15_en;/' "$P428"

# 2) MODULE_PARM_DESC text in 428 and both sides of the 737 hunk
sed -i 's/when hardware WOE is disabled (default: Y)/when hardware WOE is disabled (default: N)/g' "$P428" "$P737"

# 3) kmodloader autoload parameter: npu vlan_offload=1 wifi_d15_en=0
sed -i 's#^\([[:space:]]*MODPARAMS\.npu:=vlan_offload=\$(if \$(CONFIG_ZTE_NPU_VLAN_OFFLOAD),1,0)\)$#\1 wifi_d15_en=0#' "$MK"

# verify results
grep -qx '+static bool wifi_d15_en;' "$P428" || { echo "STEP05 verify failed: default"; exit 1; }
[ "$(grep -c 'hardware WOE is disabled (default: Y)' "$P428" "$P737" | awk -F: '{s+=$2} END{print s+0}')" = "0" ] || { echo "STEP05 verify failed: desc Y left"; exit 1; }
grep -q '^[[:space:]]*MODPARAMS.npu:=vlan_offload=\$(if \$(CONFIG_ZTE_NPU_VLAN_OFFLOAD),1,0) wifi_d15_en=0$' "$MK" || { echo "STEP05 verify failed: MODPARAMS"; exit 1; }

grep -n 'static bool wifi_d15_en' "$P428"
grep -n 'default: N' "$P428" | head -3
grep -n 'MODPARAMS.npu:=' "$MK"
echo "STEP05 OK: wifi_d15_en defaults to N + npu autoload passes wifi_d15_en=0"