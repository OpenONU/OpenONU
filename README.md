<div align="center">

<img src="package/luci-theme-openonu/htdocs/luci-static/openonu/logo_1024.png" width="88" height="88" alt="OpenONU Logo" />

# OpenONU

**Modern OpenWrt-Based Optical Network Unit (ONU) Firmware for Airoha AN7581/AN7583, Realtek RTL9617C (Taurus), ZTE ZX279133/ZX279132 & ZTE ZX279128 Platforms**

**English** | [简体中文](README.zh-CN.md)

[![Kernel](https://img.shields.io/badge/Kernel-Linux%207.4%20Final-394eff?style=flat-square&logo=linux&logoColor=white)](target/linux/generic/kernel-7.4)
[![Airoha](https://img.shields.io/badge/Airoha-AN7581%20%26%20AN7583%20(17%20Profiles)-1f2da0?style=flat-square)](target/linux/airoha)
[![Realtek](https://img.shields.io/badge/Realtek-RTL9617C%20Taurus%20(10%20Profiles)-007f39?style=flat-square)](target/linux/rtl9617c)
[![ZTE](https://img.shields.io/badge/ZTE-ZX279133%20%2F%20ZX279128%20(18%20Profiles)-0f6bd0?style=flat-square)](target/linux/zte)
[![Release](https://img.shields.io/github/v/release/OpenONU/OpenONU?style=flat-square&color=394eff)](https://github.com/OpenONU/OpenONU/releases)
[![License](https://img.shields.io/badge/License-GPL--2.0-404042?style=flat-square)](LICENSE)

</div>

---

**OpenONU** is a unified, production-grade OpenWrt firmware distribution powered by **Linux `7.4` Final** supporting **four major PON optical gateway & router SoC targets** — **45 device profiles** in total:

1. **Airoha AN7581 (quad-core) & AN7583 (dual-core)** — **17 profiles** (16 UBI FIT `.itb` + **VSOL V2902A-S** stock-compatible `tcboot.bin`/`tclinux.bin`/`sysupgrade.bin`/`uImage.itb`) integrating the `pbs05/ponwrt` XPON/GPON/EPON stack, **Native L2B Bridge & Bridged PPPoE PPE Hardware Offload**, **`luci-app-airoha-npu` v1.4.0** (NPU / FE / PPE / PLL), SkyHigh SPI-NAND premature-ready bitflip workaround, hitless XG-PON multicast GEM hardware gate (`multicast_gem_rx`), Huawei OLT O5 PLOAMd hardening, fixed USB 3.0 SerDes initialization, safe **1.4 GHz CPU `turbo-mode` scaling** (default `1.2 GHz`), and wired-only NPU/crypto tailoring.
2. **Realtek RTL9617C (Taurus, quad-core)** — **10 FIT `.itb` profiles** combining all clean-room drivers, board trees, and 2026-12-25 fixes from `lyq1996/rtl9617c-openwrt` and `crysister/rtl9617c-immortalwrt` on **Linux `7.4` Final**, strictly compliant with RTL9617C U-Boot memory windows (`< 48 MiB` `.itb`, `< 16 MiB` kernel `Image`), now with **DAE `v2.1.3` + `luci-app-dae` + detached CO-RE BTF (`vmlinux-btf`)** baked into every `.itb` plus **`honk` `v0.1.0-beta.8` + `luci-app-honk`** `.apk` packages attached directly to the Release, alongside dual-core 800 MHz Taroko MIPS Packet Engines (**PE0/PE1 hardware offload + Wi-Fi WFO**), non-ACE RX default & per-channel indirect register locks, RTL8852CE/RTL8192XBE AP firmware `0.27.112`, Native ARM64 FXS, Tianyi TYFZA1 FTTR FPGA/ASIC support, first-packet L7 DPI QoS v2, IPTV v2, and Multi-WAN v2.
3. **ZTE ZX279133 / ZX279132 (quad-core ARM64)** — **17 PON ONU profiles** (including **Skyworth SK-D847N** and **ZTE ZXHN F7615TV3**) ported from `fxfall/ZWRT` to **Linux `7.4` Final**, featuring native XG-PON/XGS-PON/GPON/10G-EPON (`zte-pond` + multi-BOSA auto-calibration), **NPPT NPU** full-stack L2/L3/PPPoE/NAT44/NAT66/WireGuard/IPsec/GRE/VXLAN hardware offload, Unified Smart SQM v5 + 32 MiB SE-DDR, Zero-polling NPU L7 Audit, Dedicated IPTV, **BTTL SEC/TRNG** 24-algorithm hardware crypto + kTLS, `kmod-npu-tun` 64-frame batched XDP TUN offload, **MT7916 Wi-Fi 6 WOE 0-CPU offload**, **QCN9224 Wi-Fi 7 (`ath12k`)**, and **ZX279201 10GBASE-R / FTTR OLT** support.
4. **ZTE ZX279128 (dual-core ARMv7 Cortex-A9)** — **ZTE ZXHN Z500** (`zte_zxhn-z500`) ported from `fxfall/ZWRT` to **Linux `7.4` Final**, featuring on-SoC PPE + 3×GE switch, MT7613BE (5 GHz) + MT7603E (2.4 GHz) with L2C-310 IO read lock, FullCone NAT, native nftables TPROXY/Socket/TUN kmods, and lean OpenONU LuCI fitting the 8 MiB `openwrt` SquashFS slot.

All 64-bit platforms feature **DAE `v2.1.3`** and **`daeuniverse/honk` `v0.1.0-beta.8`** (with embedded `doona` Web UI + Clash/Native API) managed via official **`luci-app-dae` / `luci-app-honk` / `luci-lib-daeuniverse`**, full native **nftables TPROXY / Socket / NFQUEUE / TUN** kernel modules, **default `65536` max conntrack**, **FullCone NAT** (with `NF_CONNTRACK_CHAIN_EVENTS`), **USB 3.0 UASP + universal auto-mount (`fstab`) + Samba 4 NAS**, **WireGuard & Tailscale**, and the **OpenONU** frosted-glass LuCI theme with a **live 4-chart homepage telemetry dashboard**.

<img width="1306" height="876" alt="OpenONU Dashboard Light" src="https://github.com/user-attachments/assets/ae5d8e87-a86a-4f78-b133-6a3d9a47e145" />
<img width="1309" height="870" alt="OpenONU Dashboard Dark" src="https://github.com/user-attachments/assets/a376aa11-6528-40ce-85b2-7e412ea6fee1" />

> [!CAUTION]
> **Always back up your original optical calibration & board identity partitions** (`bosa`, `ri`, `factory`, `reservearea`, `parameter tags`, `wlan`, `usercfg`, or vendor calibration partitions) before flashing!
> Losing optical calibration data will prevent the optical transceiver from registering or functioning properly.
> **Never cross-flash firmware or U-Boot across SoCs or board variants**: `Airoha AN7581`, `Airoha AN7583`, `Realtek RTL9617C`, `ZTE ZX279133/ZX279132`, and `ZTE ZX279128` images are strictly incompatible, and individual board profiles enforce `SUPPORTED_DEVICES` verification.

---

## 1. Quad-Target Device & Firmware Matrix (45 Profiles)

All automated cloud workflows build **Linux `7.4` Final** firmware with isolated per-device root filesystems (`CONFIG_TARGET_PER_DEVICE_ROOTFS=y`) so wired, Wi-Fi 6/7, FXS, and FTTR devices only receive packages matching their hardware.

### 1.1 Platform A: Airoha AN7581 & AN7583 (`target/linux/airoha` · 17 Profiles)

> [!IMPORTANT]
> **Wired-Only Tailoring (AN7581 / AN7583 Flagship Models)**: Both flagship wired models (`XG-040G-MD` & `XG-040G-MF`) have no Wi-Fi, so MT7916/MT7996-specific WED / 98K NPU patches are intentionally excluded to avoid breaking stock NPU firmware loading; `eip93` is likewise not force-enabled (preventing DMA priority inversion from throttling throughput), with **ARM64 NEON AES** enabled on AN7581 and **ARMv8 Crypto Extensions** enabled on AN7583.

#### Airoha AN7581 (`airoha/an7581` · 4× Cortex-A53 · ARM64 NEON AES · up to 1.4 GHz Turbo)

| Vendor | Model | Profile | Wi-Fi | Hardware / Notes |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MD (UBI) | `nokia_xg-040g-md-ubi` | — | **Recommended for standard MD**: 1×2.5G (`lan1`, EN8811H) + 3×1G + **fixed USB 3.0** + EN7572 PON + SkyHigh SPI-NAND fix |
| **Nokia** | XG-040G-MD (USB-SFP) | `nokia_xg-040g-md-ubi-usb-sfp` | — | Reallocates USB 3.0 SerDes lane to 2.5G `lan5` (USB downgraded to USB 2.0, hardware mod only) |
| **Nokia** | XG-040G-TF (UBI) | `nokia_xg-040g-tf-ubi` | — | 1×2.5G + 3×1G + fixed USB 3.0 + EN7572 PON |
| **Gemtek** | XG2010G | `gemtek_xg2010g` | — | 2×10G (RTL8261N) + 1×2.5G (EN8811H) + 1×1G + EN7572 PON |
| **FiberHome** | HG5382A | `fiberhome_hg5382a` | — | Parallel NAND + MaxLinear 2.5G PHY + `paged-bosa` + Native L2B bridged PPPoE offload |
| **FiberHome** | HG5585F (CT / CU) | `fiberhome_hg5585f-ct` / `-cu` | MT7916 | Parallel NAND + 2.5G + **fixed USB 3.0** + `paged-bosa` + multicast GEM gate |
| **FiberHome** | HG5585F (USB-SFP) | `fiberhome_hg5585f-ct-usb-sfp` / `-cu-usb-sfp` | MT7916 | Reallocates USB 3.0 SerDes lane to 2.5G `lan5` |
| **FiberHome** | AN4475-G2 | `fiberhome_an4475-g2` | — | 2 MiB factory UBI layout + PCA953x LEDs + Realtek/Motorcomm PHY + USB 3.0 |
| **ZNXT** | ZN504XG-D | `znxt_zn504xg-d` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **ZNXT** | ZN515XG-D | `znxt_zn515xg-d` | MT7916 | 1×2.5G (EN8811H) + USB 3.0 + MT7916 calibration EEPROM + EN7572 PON |
| **UnionMan** | UNG00A | `unionman_ung00a` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **H3C** | HM2004-DU | `h3c_hm2004-du` | MT7916 | FTTR main gateway + 1×2.5G (EN8811H) + USB 3.0 + 1 MiB factory layout |

#### Airoha AN7583 (`airoha/an7583` · 2× Cortex-A53 · ARMv8 Crypto Extensions · up to 1.4 GHz Turbo)

| Vendor | Model | Profile | Wi-Fi | Hardware / Notes |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MF (UBI) | `nokia_xg-040g-mf-ubi` | — | 1×2.5G (`lan1`, EN8811H) + 3×1G (`lan2..4`) + **fixed USB 3.0** + Native L2B bridged PPPoE offload + EN7572 PON |
| **FiberHome** | HG5580A / HG5380A (UBI) | `fiberhome_hg5580a-ubi` | — | Universal UBI image for HG5580A & HG5380A (1×2.5G YT8821 + 3×1G + `paged-bosa` / EN7572) |
| **VSOL** | V2902A-S | `vsol_v2902a-s` | — | 1GbE + 10G SFP+ + EN7572 XG/XGS-PON + lean 32 MiB profile (`tcboot.bin`, `tclinux.bin`, `sysupgrade.bin`, `initramfs-uImage.itb`) |

#### Airoha Platform Notes
- **`-usb-sfp` SerDes Multiplexing**: On AN7581 hardware, the USB 3.0 SuperSpeed differential lane is multiplexed with an HSGMII 2.5G SerDes lane. Only flash `-usb-sfp` variants if your hardware has been modified to route USB 3.0 pins to an external 2.5G SFP cage. For USB 3.0 storage / Samba 4 NAS usage, **always flash the standard `-ubi` build**.
- **Linux `7.4` Final Mainline**: Unified on Linux `7.4` Final across all Airoha subtargets (`an7581`, `an7583`, `en7523`) with zero-fuzz patch stack.
- **AN7583 XG-PON Queue Recovery**: Both `xgpon_rx_overrun_recovery` and `xgpon_stock_bwmap=-1` (auto-enabled on AN7583) are built in.

---

### 1.2 Platform B: Realtek RTL9617C / Taurus (`target/linux/rtl9617c` · 10 FIT `.itb` Profiles)

Native **Linux `7.4` Final** support for the Realtek RTL9617C (Taurus) quad-core ARM64 Cortex-A53 10G PON SoC with dual 800 MHz Taroko MIPS Packet Engines (`PE0`/`PE1`), merging all upstream hardware drivers, security fixes, and 2026-12-25 fixes from `lyq1996/rtl9617c-openwrt` and `crysister/rtl9617c-immortalwrt`.

> [!IMPORTANT]
> **RTL9617C U-Boot Memory-Window Compliance (Plan A) + DAE / Honk**: Every `.itb` image is CI-gated to stay strictly **`< 48 MiB`** (below `rtl9617c-uboot`'s `0x05000000 -> 0x08000000` decompression window) and every uncompressed kernel `Image` is strictly **`< 16 MiB`** (below `0x09000000` NI packet memory). To provide full eBPF CO-RE without inflating kernel `Image`, RTL9617C ships detached BTF via **`vmlinux-btf`** (`/usr/lib/debug/boot/vmlinux*`, ~220 KiB) with **`dae` v2.1.3 + `luci-app-dae`** baked directly into every `.itb`, while **`honk` v0.1.0-beta.8 + `luci-app-honk`** are published as `.apk` files in the same Release for 1-command install onto the writable UBIFS overlay (`apk add --allow-untrusted honk-*.apk luci-app-honk-*.apk`).

| Vendor | Model | Profile | Interfaces | Wireless / WFO | FXS / FTTR |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Youhua** | PT1500-H10 2.5G | `youhua_pt1500_h10_2p5g` | 1×2.5G + 3×GE, 10G PON | — | Native ARM64 FXS (Le964x) |
| **Youhua** | PT1500-H01 2.5G | `youhua_pt1500_h01_2p5g` | 1×2.5G + 3×GE, 10G PON | — | — |
| **Youhua** | PT1570-H10-CU 2.5G | `youhua_pt1570_h10_cu_2p5g` | 1×2.5G + 3×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | Native ARM64 FXS (Le964x) |
| **Youhua** | PT1570-H10-CT 2.5G | `youhua_pt1570_h10_ct_2p5g` | 1×2.5G + 3×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO, shared LED) | Native ARM64 FXS (Le964x) |
| **Youhua** | PT1570-R10 4GE | `youhua_pt1570_r10_4ge` | 4×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | — |
| **Tianyi** | TYFCA1 2.5G (RTL9607DM) | `tianyi_tyfca1_2p5g` | 1×2.5G + 3×GE, GPON/EPON | RTL8852CE + RTL8192XBE (WFO) | — |
| **Tianyi** | TYFZA1 2.5G (FPGA) | `tianyi_tyfza1_2p5g` | 1×2.5G + 3×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | PEF31001 FXS + Pango 2.5G FTTR FPGA |
| **Tianyi** | TYFZA1 4GE (FPGA) | `tianyi_tyfza1_4ge` | 4×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | PEF31001 FXS + Pango 2.5G FTTR FPGA |
| **Tianyi** | TYFZA1 2.5G (ASIC) | `tianyi_tyfza1_2p5g_asic` | 1×2.5G + 3×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | PEF31001 FXS + UMM1001M FTTR ASIC |
| **Tianyi** | TYFZA1 4GE (ASIC) | `tianyi_tyfza1_4ge_asic` | 4×GE, 10G PON | RTL8852CE + RTL8192XBE (WFO) | PEF31001 FXS + UMM1001M FTTR ASIC |

---

### 1.3 Platform C: ZTE ZX279133 / ZX279132 (`target/linux/zte` · 17 PON ONU Profiles)

Native **Linux `7.4` Final** support ported from `fxfall/ZWRT` for ZTE's 10G PON optical gateway family (`zx279133` & `zx279132`), shipping 16 flashable `*-squashfs-sysupgrade.bin` images + 17 RAM-boot `*-initramfs.itb` images (`zte_f7615mv3` is Stage-1 initramfs-only).

| Vendor | Model | Profile | SoC / Flash Layout | Interfaces | Wireless / Extra |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **STAR** | SG350H | `star_sg350h` | ZX279133, `zxboot-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **CMDC** | HX5-9saLite | `cmdc_hx5-9salite` | ZX279133, `zxboot-ubi` (multi-conf) | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **Skyworth** | SK-D840N | `skyworth_sk-d840n` | ZX279133, `zxboot-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **Skyworth** | SK-D847N | `skyworth_sk-d847n` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **Skyworth** | SK-D849N CU | `skyworth_sk-d849n-cu` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7005MV3 | `zte_f7005mv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7005TV3 | `zte_f7005tv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G-EPON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7015TV3 | `zte_f7015tv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, XG-PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7015UV3b | `zte_f7015uv3b` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN G7615 | `zte_g7615` | ZX279132, Syzygy dual-UBI | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) + ZTE Mesh |
| **ZTE** | ZXHN F7615MV3 | `zte_f7615mv3` | ZX279133, Stage-1 initramfs-only | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE), `.itb` RAM-boot only |
| **ZTE** | ZXHN F7615MV30 | `zte_f7615mv30` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN F7615TV3 | `zte_f7615tv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN F7615UV3b | `zte_f7615uv3b` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN G7615AV5 | `zte_g7615av5` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, Combo PON | MT7916 Wi-Fi 6 (WOE) + FTTR OLT + Mesh + SR LEDs |
| **ZTE** | ZXHN G7615V2 | `zte_g7615v2` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, 10G PON | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN G7715V5 | `zte_g7715v5` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, 10G PON | QCN9224 Wi-Fi 7 (`ath12k` dual-MAC) |

### 1.4 Platform D: ZTE ZX279128 (`target/linux/zx279128` · ARMv7 Dual Cortex-A9 · 1 Profile)

Ported from `fxfall/ZWRT` to **Linux `7.4` Final** (`kernel2` + 8 MiB `openwrt` SquashFS + 66 MiB UBIFS `rootfs_data` with stock-compatible dual-slot fail-safe `sysupgrade.bin` and RAM-boot `initramfs.uImage`).

| Vendor | Model | Profile | SoC / Flash Layout | Interfaces | Wireless |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ZTE** | ZXHN Z500 (HW V11) | `zte_zxhn-z500` | ZX279128S, 128 MiB DDR3 / 128 MiB SPI-NAND | 3×GE (WAN + LAN1 + LAN2, on-SoC PPE) | MT7613BE (5 GHz) + MT7603E (2.4 GHz, L2C IO lock) |

---

## 2. Core Architecture & Patch Inventory

### 2.1 Airoha AN7581 / AN7583 Stack (`target/linux/airoha` & `package/pon/`)
- **Optical PON Stack & Multi-Vendor OLT Compatibility**:
  - Integrates `airoha-pon-frontends` (`en7572` with blank-NVMEM fallback BoB firmware & `paged-bosa` for GN28L95/UX3363), `airoha-xpon`, `airoha-ponctl`, `airoha-pon-daemons`, `airoha-pon-debug`, `luci-app-pon`, and `luci-app-iptv`.
  - **XG-PON O5 Deactivate / Huawei OLT PLOAMd Hardening**: ACKs zero-delta unicast `Ranging_Time` in O5, handles `Sleep_Allow` (`0x12`) and `Change_Power_Level` (`0x1a`), and logs unmasked unicast rejected PLOAMd payloads for fast OLT diagnosis.
  - **XG-PON Hitless Multicast GEM Hardware Gate (`multicast_gem_rx`)**: Polls `pon0->mc` (automatically synced by Linux `8021q` across VLANs) and closes multicast GEM reception at the silicon MAC level when no real IGMP/MLD multicast subscribers exist, eliminating unsolicited OLT garbage multicast floods on HG5585F and AN758x without dropping PPPoE.
  - **SkyHigh SPI-NAND (`S35ML01G3/02G3/04G3`) Premature Ready Workaround**: Implements `SPINAND_PREMATURE_READY_QUIRK` with SkyHigh AN `002-23239`'s 15–25 µs settle confirmation loop across read, continuous read, program, erase, and reset — eliminating spurious UBI bit-flip warnings on Nokia XG-040G-MD / TF / MF.
- **Native L2B Bridge & Bridged PPPoE PPE Offload (`999-06`) + `luci-app-airoha-npu` v1.4.0**:
  - Enables native `L2B` PPE hardware offload on BOTH AN7581 and AN7583 for VLAN-aware bridges (`pon0:t <-> lanX:t`), VLAN-subinterface bridges (`pon0.VID <-> lanX`), DSA switch ports (`lan2..lan4`), and pure L2 bridge setups (initializing NPU on `FLOW_BLOCK_BIND`), fixing high CPU usage and sub-line-rate throughput in bridge / downstream-PPPoE modes.
  - Includes **`luci-app-airoha-npu` v1.4.0** (+ `zh-cn`, `/dev/mem`, BusyBox `devmem`) for live NPU status, Frame Engine counters, PPE offload table inspection, and CPU frequency / PLL monitoring.
- **USB 3.0 SerDes Fix + Safe 1.4 GHz CPU `turbo-mode` Overclocking**:
  - Fixed AN7581 (`an7581.dtsi` + `220-07` USB2-only PCIe/USB mux guard) and AN7583 (`an7583.dtsi` + `607-02` `AIROHA_SCU_SSUSB_HSGMII_SEL_USB` init) so USB 3.0 SuperSpeed drives enumerate cleanly.
  - Preserves factory `smcc_opp0..14` (`500..1200 MHz`) and appends `smcc_opp15..18` (`1250..1400 MHz`, `turbo-mode`, default `boost=0`).
  - **Wired-Only Tailoring**: Deliberately excludes MT7916/MT7996-only WED / 98K NPU patches so stock NPU firmware loading stays intact on wired-only models, avoids forcing `eip93` (eliminating DMA priority inversion slowdowns), and selects **ARM64 NEON AES** on AN7581 and **ARMv8 Crypto Extensions** on AN7583.

### 2.2 Realtek RTL9617C (Taurus) Linux `7.4` Final Stack (`target/linux/rtl9617c/`)
- **Clean-Room Taurus SoC, Network & PON Drivers (`files-7.4/`, Linux 7.4 Final)**:
  - `pinctrl-taurus` (`realtek,taurus-pinctrl`) built-in, OEM `ca-ne` quad GPHY `revB` MCU voltage & SRAM `vpatch`, 2026-12-25 upstream sync (`ace_rx=0` non-ACE WFO RX / WAN DeepQ default + per-channel indirect register serialization locks `ni_ind.c`), Winbond `W25N04KVZEIR` 512 MiB NAND fix, WDS `AP_VLAN` flowtable fallback, and TYFCA1 `700 MHz` default OPP.
  - **Detached CO-RE BTF (`vmlinux-btf`) + DAE `v2.1.3` + Honk `v0.1.0-beta.8` (`.apk`)**: Full eBPF CO-RE support with `< 16 MiB` uncompressed `Image` and `< 48 MiB` `.itb` compliance.
  - Source-built Taroko MIPS `pe-offload.bin` + `pe-radio.bin`, `rtw89` AP firmware `0.27.112`, Native ARM64 FXS, Tianyi TYFZA1 FPGA/ASIC FTTR, and full RTL9617C LuCI suite.

### 2.3 ZTE ZX279133 / ZX279132 & ZX279128 Linux `7.4` Final Stack (`target/linux/zte/`, `target/linux/zx279128/`)
- **ZX279133 / ZX279132 (17 Profiles)**: 90 platform patches on Linux `7.4` Final, native XG-PON/XGS-PON/GPON/10G-EPON (`zte-pond` + multi-BOSA auto-calibration), **NPPT NPU** full-stack hardware offload, Smart SQM v5 + 32 MiB SE-DDR, Zero-polling NPU L7 Audit, Dedicated IPTV, **BTTL SEC/TRNG** 24-algorithm crypto + kTLS, `kmod-npu-tun` XDP TUN offload, **MT7916 Wi-Fi 6 WOE 0-CPU offload** (now including `skyworth_sk-d847n` & `zte_f7615tv3`), **QCN9224 Wi-Fi 7 (`ath12k`)**, **ZX279201 10GBASE-R / FTTR OLT**, and `CONFIG_NF_CONNTRACK_CHAIN_EVENTS=y` for FullCone NAT.
- **ZX279128 (ZXHN Z500)**: 15 hardware patches + `spi-zx.c` + L2C-310 IO read lock (including serialized `mt76` MMIO reads) + atomic `kernel2`/`openwrt`/`vendor_header` fail-safe `sysupgrade.bin`.

### 2.4 Shared Cross-Platform Features (45 Profiles)
- **DAE `v2.1.3` + Honk `v0.1.0-beta.8` eBPF Ecosystem** *(all 64-bit targets)*:
  - Pre-installed **`dae` v2.1.3** + **`luci-app-dae`** + **`luci-lib-daeuniverse`** across Airoha, RTL9617C, and ZTE ZX279133, plus **`honk` v0.1.0-beta.8** (with embedded `doona` Web UI at `:9527`, Clash API, Native API, and NFQUEUE UDP staging) + **`luci-app-honk`** pre-installed on Airoha & ZTE and attached as 1-click `.apk` packages for RTL9617C.
  - All native **nftables TPROXY (`kmod-nft-tproxy`, `kmod-nf-tproxy`), Socket (`kmod-nft-socket`), NFQUEUE (`kmod-nft-queue`, `kmod-nfnetlink-queue`), and TUN (`kmod-tun` / `kmod-npu-tun`)** kernel modules are preserved across every platform.
- **OpenONU Frosted-Glass Web UI (`luci-theme-openonu`) + Live 4-Chart Homepage Telemetry**:
  - Default theme on first boot (Simplified Chinese + HTTPS), 4 HiDPI smooth spline history charts (Real-Time Network Speed RX/TX, CPU Temperature, CPU Frequency, Memory Usage) + active conntrack bar backed by a zero-flash-wear 4-minute RAM ring buffer.
- **Default Max Conntrack = `65536`**, **FullCone NAT**, **USB 3.0 UASP + Universal Auto-Mount (`anon_mount=1` / `auto_mount=1` / `auto_swap=1`) + Samba 4 NAS**, **WireGuard & Tailscale**.

---

## 3. Flashing & Quick Configuration Guide

### 3.1 Airoha AN7581 / AN7583 Installation
- **UBI Boards (Nokia / FiberHome / Gemtek / ZNXT / UnionMan / H3C)**: Back up `bosa`/`ri`/`factory`/`reservearea`, ensure UBI-capable U-Boot is installed, verify `SHA256SUMS.txt`, and flash `openonu-*-squashfs-sysupgrade.itb`. Access **`https://192.168.1.1`**.
- **VSOL V2902A-S (`vsol_v2902a-s`)**: First install uses `initramfs-uImage.itb` / `tcboot.bin` / `tclinux.bin` via U-Boot TFTP (`run upgrade_tcboot` and `run upgrade_tclinux`); subsequent upgrades use `*-squashfs-sysupgrade.bin`.

### 3.2 Realtek RTL9617C Installation (FIT `.itb` + Optional `honk` `.apk`)
1. Back up full NAND flash and verify `cat /tmp/sysinfo/board_name`.
2. When migrating from ImmortalWrt (`opkg`) to OpenONU (`apk`), **do NOT keep settings** (`sysupgrade -n`). For U-Boot Web Recovery (`http://192.168.0.1`), always use a **1G LAN port**.
3. **Optional Honk Install on RTL9617C** (`dae` + `vmlinux-btf` + all kmods are already baked in!):
   ~~~sh
   apk add --allow-untrusted honk-*.apk luci-app-honk-*.apk
   ~~~

### 3.3 ZTE ZX279133 / ZX279132 & ZX279128 Installation
- **ZX279133 / ZX279132**: Back up `parameter tags`, `wlan`, `usercfg`. `zte_g7615` requires Syzygy dual-UBI U-Boot; `zte_f7615mv3` is Stage-1 initramfs-only.
- **ZX279128 (`zte_zxhn-z500`)**: Boot `*-initramfs.uImage` via U-Boot TFTP (`0x42800040`) first, then run `sysupgrade -n openonu-*-zx279128-generic-zte_zxhn-z500-squashfs-sysupgrade.bin`.

### 3.4 DAE, Honk, USB Auto-Mount, Samba 4, WireGuard & Tailscale
- **DAE / Honk**: Configure directly in LuCI under **Services → dae** or **Services → honk** (Honk's embedded `doona` UI listens on `http://<router-ip>:9527/`). Note that `dae` and `honk` share the `dae0`/`daens` datapath and cannot run simultaneously (LuCI automatically stops the other when switching).
- **USB 3.0 Auto-Mount & Samba 4**: Plugged USB drives auto-mount under `/mnt/sd*` automatically; run `smbpasswd -a root` and configure shares in **Services → Network Shares**.

---

## 4. Building from Source

### 4.1 Automated Cloud Builds (GitHub Actions)
- **Airoha AN7581 & AN7583 (17 profiles)**: [`.github/workflows/build-firmware.yml`](.github/workflows/build-firmware.yml)
- **Realtek RTL9617C Fleet (10 profiles + `honk` `.apk`)**: [`.github/workflows/build-rtl9617c.yml`](.github/workflows/build-rtl9617c.yml)
- **ZTE ZX279133 / ZX279132 Fleet (17 profiles)**: [`.github/workflows/build-zte.yml`](.github/workflows/build-zte.yml)
- **ZTE ZX279128 (ZXHN Z500, ARMv7)**: [`.github/workflows/build-zx279128.yml`](.github/workflows/build-zx279128.yml)

---

## 5. Credits & License

- Built upon [OpenWrt](https://openwrt.org/), Linux `7.4` Final, and [`OpenWRT-fanboy/OpenW1700k`](https://github.com/OpenWRT-fanboy/OpenW1700k).
- **Airoha AN7581 / AN7583**: [`pbs05/ponwrt`](https://github.com/pbs05/ponwrt), [`Li-tian-suo/ponwrt-hg5380a`](https://github.com/Li-tian-suo/ponwrt-hg5380a), [`Enceka/luci-app-airoha-npu`](https://github.com/Enceka/luci-app-airoha-npu), and OpenWrt PR `#24847`.
- **Realtek RTL9617C (Taurus)**: [`lyq1996/rtl9617c-openwrt`](https://github.com/lyq1996/rtl9617c-openwrt), [`crysister/rtl9617c-immortalwrt`](https://github.com/crysister/rtl9617c-immortalwrt), [`crysister/rtl9617c-packages`](https://github.com/crysister/rtl9617c-packages), [`crysister/rtl9617c-toys`](https://github.com/crysister/rtl9617c-toys), and [`LazuliKao/openwrt-fttr`](https://github.com/LazuliKao/openwrt-fttr).
- **ZTE ZX279133 / ZX279132 / ZX279128**: [`fxfall/ZWRT`](https://github.com/fxfall/ZWRT).
- **eBPF Proxy Stack**: [`daeuniverse/dae`](https://github.com/daeuniverse/dae), [`daeuniverse/honk`](https://github.com/daeuniverse/honk), and [`daeuniverse/openwrt-packages`](https://github.com/daeuniverse/openwrt-packages).
- Licensed under **GPL-2.0** (with LuCI components under **Apache-2.0** / **GPL-3.0**). See [`LICENSE`](LICENSE) for details.
