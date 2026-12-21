<div align="center">

<img src="package/luci-theme-openonu/htdocs/luci-static/openonu/logo_1024.png" width="88" height="88" alt="OpenONU Logo" />

# OpenONU

**Modern OpenWrt-Based Optical Network Unit (ONU) Firmware for Airoha AN7581/AN7583, Realtek RTL9617C (Taurus) & ZTE ZX279133/ZX279132 Platforms**

**English** | [简体中文](README.zh-CN.md)

[![Kernel](https://img.shields.io/badge/Kernel-Linux%207.4--rc6%20%2F%206.18.66%20LTS-394eff?style=flat-square&logo=linux&logoColor=white)](configs/kernel-7.4.config)
[![Airoha](https://img.shields.io/badge/Airoha-AN7581%20%26%20AN7583%20(16%20Profiles)-1f2da0?style=flat-square)](target/linux/airoha)
[![Realtek](https://img.shields.io/badge/Realtek-RTL9617C%20Taurus%20(10%20Profiles)-007f39?style=flat-square)](target/linux/rtl9617c)
[![ZTE](https://img.shields.io/badge/ZTE-ZX279133%20%2F%20ZX279132%20(15%20Profiles)-0f6bd0?style=flat-square)](target/linux/zte)
[![Release](https://img.shields.io/github/v/release/OpenONU/OpenONU?style=flat-square&color=394eff)](https://github.com/OpenONU/OpenONU/releases)
[![License](https://img.shields.io/badge/License-GPL--2.0-404042?style=flat-square)](LICENSE)

</div>

---

**OpenONU** is a unified, production-grade OpenWrt firmware distribution powered by **Linux `7.4-rc6`** (with Linux `6.18.66` LTS retained for local Airoha builds) supporting **three major 10G PON optical gateway SoC platforms** — **41 device profiles** in total:

1. **Airoha AN7581 (quad-core) & AN7583 (dual-core)** — **16 UBI FIT `.itb` profiles** integrating the `pbs05/ponwrt` XPON/GPON/EPON stack, SkyHigh SPI-NAND premature-ready bitflip workaround, hitless XG-PON multicast GEM hardware gate (`multicast_gem_rx`), safe **1.4 GHz CPU `turbo-mode` scaling** (default `1.2 GHz`), and wired-only NPU/crypto tailoring.
2. **Realtek RTL9617C (Taurus, quad-core)** — **10 FIT `.itb` profiles** combining all clean-room drivers, board trees, and fixes from `lyq1996/rtl9617c-openwrt` and `crysister/rtl9617c-immortalwrt` upgraded to **Linux `7.4-rc6`**, strictly compliant with RTL9617C U-Boot memory windows (`< 48 MiB` `.itb`, `< 16 MiB` kernel `Image`), featuring dual-core 800 MHz Taroko MIPS Packet Engines (**PE0/PE1 hardware offload + Wi-Fi WFO**), RTL8852CE/RTL8192XBE AP firmware `0.27.112`, Native ARM64 FXS, Tianyi TYFZA1 FTTR FPGA/ASIC support, first-packet L7 DPI QoS v2, IPTV v2, and Multi-WAN v2.
3. **ZTE ZX279133 / ZX279132 (quad-core)** — **15 PON ONU profiles** ported from `fxfall/ZWRT` to **Linux `7.4-rc6`** (90 platform patches), featuring native XG-PON/XGS-PON/GPON/10G-EPON (`zte-pond` + multi-BOSA auto-calibration), **NPPT NPU** full-stack L2/L3/PPPoE/NAT44/NAT66/WireGuard/IPsec/GRE/VXLAN hardware offload, Unified Smart SQM v5 + 32 MiB SE-DDR, Zero-polling NPU L7 Audit, Dedicated IPTV, **BTTL SEC/TRNG** 24-algorithm hardware crypto + kTLS, `kmod-npu-tun` 64-frame batched XDP TUN offload, **MT7916 Wi-Fi 6 WOE 0-CPU offload**, **QCN9224 Wi-Fi 7 (`ath12k`)**, and **ZX279201 10GBASE-R / FTTR OLT** support.

All three platforms share **default `65536` max conntrack connections** (`net.netfilter.nf_conntrack_max=65536`), **FullCone NAT** (hashed O(1) tuple lookup + batched GC), **USB 3.0 UASP + Samba 4 NAS**, **WireGuard & Tailscale** mesh networking, and the custom **OpenONU** frosted-glass LuCI theme featuring a **live 4-chart homepage telemetry dashboard** (Real-Time Network Speed RX/TX, CPU Temperature, CPU Frequency, and Memory Usage backed by a zero-flash-wear 4-minute RAM ring buffer). Airoha and ZTE additionally include **DAE `v2.1.3` eBPF/BTF** traffic routing.

<img width="1306" height="876" alt="OpenONU Dashboard Light" src="https://github.com/user-attachments/assets/ae5d8e87-a86a-4f78-b133-6a3d9a47e145" />
<img width="1309" height="870" alt="OpenONU Dashboard Dark" src="https://github.com/user-attachments/assets/a376aa11-6528-40ce-85b2-7e412ea6fee1" />

> [!CAUTION]
> **Always back up your original optical calibration & board identity partitions** (`bosa`, `ri`, `factory`, `reservearea`, `parameter tags`, `wlan`, `usercfg`, or vendor calibration partitions) before flashing!
> Losing optical calibration data will prevent the optical transceiver from registering or functioning properly.
> **Never cross-flash firmware or U-Boot across SoCs or board variants**: `Airoha AN7581`, `Airoha AN7583`, `Realtek RTL9617C`, and `ZTE ZX279133/ZX279132` images are strictly incompatible, and individual board profiles enforce `SUPPORTED_DEVICES` verification.

---

## 1. Tri-Platform Device & Firmware Matrix (41 Profiles)

All three automated cloud workflows build **Linux `7.4-rc6`** firmware with isolated per-device root filesystems (`CONFIG_TARGET_PER_DEVICE_ROOTFS=y`) so wired, Wi-Fi 6/7, FXS, and FTTR devices only receive packages matching their hardware.

### 1.1 Platform A: Airoha AN7581 & AN7583 (`target/linux/airoha` · 16 UBI FIT `.itb` Profiles)

> [!IMPORTANT]
> **Wired-Only Tailoring (AN7581 / AN7583 Flagship Models)**: Both flagship wired models (`XG-040G-MD` & `XG-040G-MF`) have no Wi-Fi, so MT7916/MT7996-specific WED / 98K NPU patches are intentionally excluded to avoid breaking stock NPU firmware loading; `eip93` is likewise not force-enabled (preventing DMA priority inversion from throttling throughput), with **ARM64 NEON AES** enabled on AN7581 and **ARMv8 Crypto Extensions** enabled on AN7583.

#### Airoha AN7581 (`airoha/an7581` · 4× Cortex-A53 · ARM64 NEON AES · up to 1.4 GHz Turbo)

| Vendor | Model | Profile | Wi-Fi | Hardware / Notes |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MD (UBI) | `nokia_xg-040g-md-ubi` | — | **Recommended for standard MD**: 1×2.5G (`lan1`, EN8811H) + 3×1G + **full USB 3.0** + EN7572 PON + SkyHigh SPI-NAND fix |
| **Nokia** | XG-040G-MD (USB-SFP) | `nokia_xg-040g-md-ubi-usb-sfp` | — | Reallocates USB 3.0 SerDes lane to 2.5G `lan5` (USB downgraded to USB 2.0, hardware mod only) |
| **Nokia** | XG-040G-TF (UBI) | `nokia_xg-040g-tf-ubi` | — | 1×2.5G + 3×1G + USB 3.0 + EN7572 PON |
| **Gemtek** | XG2010G | `gemtek_xg2010g` | — | 2×10G (RTL8261N) + 1×2.5G (EN8811H) + 1×1G + EN7572 PON |
| **FiberHome** | HG5382A | `fiberhome_hg5382a` | — | Parallel NAND + MaxLinear 2.5G PHY + `paged-bosa` |
| **FiberHome** | HG5585F (CT / CU) | `fiberhome_hg5585f-ct` / `-cu` | MT7916 | Parallel NAND + 2.5G + **full USB 3.0** + `paged-bosa` + multicast GEM gate |
| **FiberHome** | HG5585F (USB-SFP) | `fiberhome_hg5585f-ct-usb-sfp` / `-cu-usb-sfp` | MT7916 | Reallocates USB 3.0 SerDes lane to 2.5G `lan5` |
| **FiberHome** | AN4475-G2 | `fiberhome_an4475-g2` | — | 2 MiB factory UBI layout + PCA953x LEDs + Realtek/Motorcomm PHY + USB 3.0 |
| **ZNXT** | ZN504XG-D | `znxt_zn504xg-d` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **ZNXT** | ZN515XG-D | `znxt_zn515xg-d` | MT7916 | 1×2.5G (EN8811H) + USB 3.0 + MT7916 calibration EEPROM + EN7572 PON |
| **UnionMan** | UNG00A | `unionman_ung00a` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **H3C** | HM2004-DU | `h3c_hm2004-du` | MT7916 | FTTR main gateway + 1×2.5G (EN8811H) + USB 3.0 + 1 MiB factory layout |

#### Airoha AN7583 (`airoha/an7583` · 2× Cortex-A53 · ARMv8 Crypto Extensions · up to 1.4 GHz Turbo)

| Vendor | Model | Profile | Wi-Fi | Hardware / Notes |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MF (UBI) | `nokia_xg-040g-mf-ubi` | — | 1×2.5G (`lan1`, EN8811H) + 3×1G (`lan2..4`) + **full USB 3.0** + EN7572 PON |
| **FiberHome** | HG5580A / HG5380A (UBI) | `fiberhome_hg5580a-ubi` | — | Universal UBI image for HG5580A & HG5380A (1×2.5G YT8821 + 3×1G + `paged-bosa` / EN7572) |

#### Airoha Platform Notes
- **`-usb-sfp` SerDes Multiplexing**: On AN7581 hardware, the USB 3.0 SuperSpeed differential lane is multiplexed with an HSGMII 2.5G SerDes lane. Only flash `-usb-sfp` variants if your hardware has been modified to route USB 3.0 pins to an external 2.5G SFP cage. For USB 3.0 storage / Samba 4 NAS usage, **always flash the standard `-ubi` build**.
- **Dual-Kernel Tree (`7.4-rc6` & `6.18.66` LTS)**: Cloud CI builds Linux `7.4-rc6` (`CONFIG_TESTING_KERNEL=y`) with all PonWrt, FullCone, parallel NAND, SkyHigh SPI-NAND, and community patches ported at `--fuzz=0`. The source tree also retains full Linux `6.18.66` LTS support for local builds.
- **AN7583 XG-PON Queue Recovery**: Both `xgpon_rx_overrun_recovery` and `xgpon_stock_bwmap=-1` (auto-enabled on AN7583) are built in.

---

### 1.2 Platform B: Realtek RTL9617C / Taurus (`target/linux/rtl9617c` · 10 FIT `.itb` Profiles)

Native **Linux `7.4-rc6`** support for the Realtek RTL9617C (Taurus) quad-core ARM64 Cortex-A53 10G PON SoC with dual 800 MHz Taroko MIPS Packet Engines (`PE0`/`PE1`), merging all upstream hardware drivers, security fixes, and board profiles from `lyq1996/rtl9617c-openwrt` and `crysister/rtl9617c-immortalwrt`.

> [!IMPORTANT]
> **RTL9617C U-Boot Memory-Window Compliance (Plan A)**: Every `.itb` image is CI-gated to stay strictly **`< 48 MiB`** (below `rtl9617c-uboot`'s `0x05000000 -> 0x08000000` decompression window) and every uncompressed kernel `Image` is strictly **`< 16 MiB`** (below `0x09000000` NI packet memory). To preserve these hard boot limits, RTL9617C intentionally omits `DEBUG_INFO`/`BTF`/`dae` (and uses `SQUASHFS_BLOCK_SIZE=1024`).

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

### 1.3 Platform C: ZTE ZX279133 / ZX279132 (`target/linux/zte` · 15 PON ONU Profiles)

Native **Linux `7.4-rc6`** support ported from `fxfall/ZWRT` for ZTE's 10G PON optical gateway family (`zx279133` & `zx279132`), shipping 14 flashable `*-squashfs-sysupgrade.bin` images + 15 RAM-boot `*-initramfs.itb` images (`zte_f7615mv3` is Stage-1 initramfs-only).

| Vendor | Model | Profile | SoC / Flash Layout | Interfaces | Wireless / Extra |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **STAR** | SG350H | `star_sg350h` | ZX279133, `zxboot-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **CMDC** | HX5-9saLite | `cmdc_hx5-9salite` | ZX279133, `zxboot-ubi` (multi-conf) | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **Skyworth** | SK-D840N | `skyworth_sk-d840n` | ZX279133, `zxboot-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **Skyworth** | SK-D849N CU | `skyworth_sk-d849n-cu` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7005MV3 | `zte_f7005mv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7005TV3 | `zte_f7005tv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G-EPON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7015TV3 | `zte_f7015tv3` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, XG-PON, 2×USB | Wired-only |
| **ZTE** | ZXHN F7015UV3b | `zte_f7015uv3b` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | Wired-only |
| **ZTE** | ZXHN G7615 | `zte_g7615` | ZX279132, Syzygy dual-UBI | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) + ZTE Mesh |
| **ZTE** | ZXHN F7615MV3 | `zte_f7615mv3` | ZX279133, Stage-1 initramfs-only | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE), `.itb` RAM-boot only |
| **ZTE** | ZXHN F7615MV30 | `zte_f7615mv30` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN F7615UV3b | `zte_f7615uv3b` | ZX279133, `nand-ubi` | 1×2.5G + 3×GE, 10G PON, 2×USB | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN G7615AV5 | `zte_g7615av5` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, Combo PON | MT7916 Wi-Fi 6 (WOE) + FTTR OLT + Mesh + SR LEDs |
| **ZTE** | ZXHN G7615V2 | `zte_g7615v2` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, 10G PON | MT7916 Wi-Fi 6 (WOE) |
| **ZTE** | ZXHN G7715V5 | `zte_g7715v5` | ZX279133, `nand-ubi` | 1×2.5G (ZX279201) + 3×GE, 10G PON | QCN9224 Wi-Fi 7 (`ath12k` dual-MAC) |

---

## 2. Core Architecture & Patch Inventory

### 2.1 Airoha AN7581 / AN7583 Stack (`target/linux/airoha` & `package/pon/`)
- **Optical PON Stack & Multi-Vendor OLT Compatibility**:
  - Integrates `airoha-pon-frontends` (`en7572` & `paged-bosa` for GN28L95/UX3363), `airoha-xpon`, `airoha-ponctl`, `airoha-pon-daemons`, `airoha-pon-debug`, `luci-app-pon`, and `luci-app-iptv`.
  - **XG-PON Hitless Multicast GEM Hardware Gate (`multicast_gem_rx`)**: Polls `pon0->mc` (automatically synced by Linux `8021q` across VLANs) and closes multicast GEM reception at the silicon MAC level when no real IGMP/MLD multicast subscribers exist (filtering out `224.0.0.0/24`, SSDP, and IPv6 link-local/NDP), eliminating unsolicited OLT garbage multicast floods on HG5585F and AN758x without dropping PPPoE (`auto` default / `off` / `on` in LuCI + automatic L2 IPTV bridge synergy).
  - **SkyHigh SPI-NAND (`S35ML01G3/02G3/04G3`) Premature Ready Workaround**: Implements `SPINAND_PREMATURE_READY_QUIRK` (`BIT(6)` on Linux 7.4, `BIT(5)` on 6.18) with SkyHigh AN `002-23239`'s 15–25 µs settle confirmation loop across read, continuous read, program, erase, and reset — eliminating spurious UBI bit-flip warnings and unnecessary PEB scrubbing on Nokia XG-040G-MD / TF / MF.
  - **Laser Safety, IPTV 802.1p QoS & OLT Fixes**: Prevents 107 mA laser overdrive under 10G-EPON; fixes CTC 2.1/3.0 OAM serial reporting (`airoha-pon-daemons`), SFP TX/DDM telemetry, IPTV egress 802.1p PCP mapping (`omcproxy` + `luci-app-iptv`) with non-destructive boot, Huawei OLT private MEs (`0xfff9`, `0xffb1`), and China Unicom ALCL XG-PON (`omcc_version = '0xb2'`).
- **Safe 1.4 GHz CPU `turbo-mode` Overclocking**:
  - Preserves factory `smcc_opp0..14` (`500..1200 MHz`) and appends `smcc_opp15..18` (`1250 / 1300 / 1350 / 1400 MHz`, `turbo-mode`, default `boost=0`). Companion TF-A BL31 patch (`uboot-patches/002-tf-a-cpufreq-turbo-1400mhz.patch`) exposes `AVS_OP_GET_MAX_OPP (0xddddddd3)`; unpatched stock BL31 safely clamps at `1.2 GHz`.
- **Ethernet / PPE / PCS & NAND Storage**:
  - Parallel NAND controller + MediaTek ECC (`140`, `141`) and SPI-NAND BMT + extended flash IDs; L2/L3 PPE flowtable offload (`930`–`961`), SRAM congestion threshold initialization (`947`), external PHY HSGMII RX lock recovery (`948/949`), dual-PPE MTU/UPDMEM sync (`952/953`), coherent NPU mailbox DMA (`924`), `pon0` GRO disable, and `ubi.fm_autoconvert=1`.
  - **Wired-Only Tailoring**: Deliberately excludes MT7916/MT7996-only WED / 98K NPU patches so stock NPU firmware loading stays intact on wired-only models, avoids forcing `eip93` (eliminating DMA priority inversion slowdowns), and selects **ARM64 NEON AES** on AN7581 and **ARMv8 Crypto Extensions** on AN7583.

### 2.2 Realtek RTL9617C (Taurus) Linux `7.4-rc6` Stack (`target/linux/rtl9617c/`)
- **Clean-Room Taurus SoC, Network & PON Drivers (`files-7.4/`, Upgraded for Linux 7.4)**:
  - `pinctrl-taurus` (`realtek,taurus-pinctrl`) properly gated and linked into Linux 7.4 `Image`; `rtl9617c-ni`/`fe`/`te` (`phylink`, `page_pool`, hardware L2/L3 flowtable offload, 8-VoQ ETS + HW TBF + WRED + POL1/POL2, locked `rtl_ni_reset_rmw()`), OEM `ca-ne` quad GPHY `revB` MCU voltage & SRAM patches (`ocp_timeout=0xff`), Winbond `W25N04KVZEIR` 512 MiB NAND geometry fix, WDS `AP_VLAN` flowtable fallback, and TYFCA1 `700 MHz` default CPU OPP.
  - `rtl9617c-pon` + `rtl9617c-bosa`: Native 10G EPON / XG(S)-PON MAC, EPON PDC, XGTC OMCC AES retry, I2C BOSA DDMI & NVMEM calibration, `120 °C` thermal guard, and TrustZone `no-map;` isolation.
  - **Linux 7.4 Kernel API Port & 40 Zero-Fuzz Patches (`patches-7.4/`)**: Migrated `irq_domain_create_linear`, DesignWare PCIe `msi_irq_domain`, per-netns `arp_table()`/`ipv6_neigh_lookup()`, Linux 7.4 AES library (`aes_enckey`/`aes_key`), unified flowtable `info->dev` + `upper_ifidx`, 32-bit `flow_offload_tuple` bitfield, L2TP/PPTP/DS-Lite/6RD hardware offload, and pre-`dst_release()` neighbour UAF fix.
- **Taroko MIPS Packet Engines, Wi-Fi WFO, FXS & FTTR**:
  - Source-built `pe-offload.bin` + `pe-radio.bin` (Clang/LLVM/LLD MIPS bare-metal), `rtw89` (`RTL8852CE` + `RTL8192XBE`) AP firmware `0.27.112`, Native ARM64 FXS, Tianyi TYFZA1 FPGA/ASIC FTTR, and full RTL9617C LuCI suite (`-pon`, `-pe`, `-qos-v2` L7 DPI, `-iptv-v2`, `-multiwan`, `-status-temp`, `-client-stats`).

### 2.3 ZTE ZX279133 / ZX279132 Linux `7.4-rc6` Stack (`target/linux/zte/` & `package/zte/`)
- **90 Platform Patches Upgraded to Linux `7.4-rc6`**: Complete port of `fxfall/ZWRT` including `zx279133`/`zx279132` clock, reset, pinctrl, PVT thermal sensor, NAND/SPI-NAND (`zxboot-ubi`, `nand-ubi`, Syzygy dual-UBI `Build/ubinize-rootfs-tar` per-device rootfs fix), dual-port USB, and ZX279201 10GBASE-R companion switch.
- **NPPT NPU, BTTL Crypto, PON, Wi-Fi 6 WOE & Wi-Fi 7**:
  - Native XG-PON / XGS-PON / GPON / 10G-EPON (`/dev/zte-pon`, `zte-pond`, `zte-pon-calibrate` multi-BOSA auto-detection, `luci-app-zte-pon`).
  - **NPPT NPU Full-Stack Hardware Offload**: L2/L3, VLAN, PPPoE, NAT44/NAT66, 4in6, WireGuard, IPsec, GRE, VXLAN, `kmod-npu-tun` 64-frame batched XDP TUN offload, Unified Smart SQM v5 + 32 MiB SE-DDR (`luci-app-zte-sqm`), Zero-polling NPU L7 Audit (`luci-app-zte-audit`), and Dedicated IPTV (`luci-app-zte-iptv`).
  - **BTTL SEC/TRNG**: 24 hardware crypto algorithms + `/dev/crypto` + kTLS acceleration.
  - **Wireless & FTTR**: `MT7916` Wi-Fi 6 with WOE 0-CPU hardware offload (`mt76`), `QCN9224` Wi-Fi 7 (`ath12k` dual-MAC on `zte_g7715v5`), `zte-fttrd` FTTR downlink OLT (`luci-app-zte-fttr`), and ZTE Mesh (`luci-app-zte-mesh`).

### 2.4 Shared Cross-Platform Features (All 3 Platforms · 41 Profiles)
- **OpenONU Frosted-Glass Web UI (`luci-theme-openonu`) + Live 4-Chart Homepage Telemetry**:
  - Default theme on first boot (`/luci-static/openonu`, Simplified Chinese + HTTPS), pop-out frosted-glass module drawer, instant global search (`Ctrl / Cmd + K`), and one-click dark/light toggle.
  - **Live Homepage Telemetry Dashboard (`05_openonu_telemetry.js` + `luci.openonu`)**: Zero-flash-wear in-process `rpcd/ucode` 4-minute RAM ring buffer (`120 × 2s` samples) rendering 4 HiDPI smooth spline area charts right on the LuCI homepage — **Real-Time Network Speed (RX/TX with interface switcher & `MB/s`/`Mbps` toggle)**, **CPU Temperature History**, **CPU Frequency History**, and **Memory Usage History** — plus live CPU load and active conntrack progress bar, interactive hover/touch crosshair tooltips, and full dark/light adaptation.
  - Fixed modal dropdown clipping/upward height collapse, multi-column table right-edge overflow, dark-mode `zonebadge` contrast, and `Save & Apply` ComboButton sizing.
- **Default Max Conntrack = `65536`**: `net.netfilter.nf_conntrack_max=65536` enabled out of the box via `/etc/sysctl.d/11-nf-conntrack.conf` across all 41 profiles (overridable in `/etc/sysctl.conf`).
- **FullCone NAT & Flowtable Coexistence**: `fullconenat-nft` (O(1) hashed tuple table + batched GC) + `firewall4` LuCI toggles with automatic bypass for policy-marked traffic and virtual tunnels.
- **DAE `v2.1.3` eBPF Traffic Routing Engine** *(Airoha & ZTE)*: Built from official source with `dae-geoip` & `dae-geosite` and full kernel `DEBUG_INFO_BTF`, `BPF_EVENTS`, `KPROBES`, `CGROUP_BPF`, and `XDP_SOCKETS`.
- **USB 3.0 Storage & Samba 4 NAS**: `kmod-usb3`, UASP, in-kernel `ntfs3`/`exfat`/`ext4`/`vfat` (UTF-8), `block-mount`, **Samba 4** (`luci-app-samba4`), `wsdd2`, and `luci-app-hd-idle`.
- **WireGuard & Tailscale Mesh Networking**: In-kernel WireGuard (`kmod-wireguard`, `wireguard-tools`, `luci-proto-wireguard`, QR code in LuCI) and **Tailscale**.

---

## 3. Flashing & Quick Configuration Guide

### 3.1 Airoha AN7581 / AN7583 Installation (UBI Layout)
1. **Backup Factory Data**: Back up `bosa`, `ri`, `factory`, or `reservearea` (ideally a full flash dump) before modifying partitions.
2. **Install UBI-Capable U-Boot**: For XG-040G-MD / XG-040G-MF, use the Web-recovery U-Boot (`pbs05/uboot-an758x` with TF-A BL31 1.4 GHz OPP support, recovery UI at `http://192.168.0.1`).
3. **Verify UBI Volumes & Restore Calibration**: Confirm `fip`, `ubootenv`, `ubootenv2`, and board-specific `bosa`/`ri` or `factory` volumes exist and restore backed-up calibration data.
4. **Flash OpenONU Firmware**: Upload the matching `openonu-*-squashfs-sysupgrade.itb` (verify `SHA256SUMS.txt`). After reboot, access **`https://192.168.1.1`**.

### 3.2 Realtek RTL9617C Installation (FIT `.itb`)
1. **Backup Vendor Partitions**: Back up full NAND flash / vendor calibration partitions before first install.
2. **Verify Exact Board Profile**: Check `cat /tmp/sysinfo/board_name` (`pt1500-h10` vs `pt1500-h01`, `pt1570-h10-cu` vs `pt1570-h10-ct`, and `tyfza1` FPGA vs ASIC are strictly distinct).
3. **Migration & Recovery Tips**:
   - When migrating from ImmortalWrt (`opkg`) to OpenONU (`apk`), **do NOT keep settings** (`sysupgrade -n`)!
   - For U-Boot Web Recovery (`http://192.168.0.1`), **always plug your PC into a 1G LAN port** (the 2.5G PHY is inactive in U-Boot).
   - For first install / recovery via TFTP, boot `*-initramfs-recovery.itb` into RAM first, then flash `*-squashfs-sysupgrade.itb`.
4. **Sysupgrade**:
   ~~~sh
   sysupgrade -T openonu-*-rtl9617c-generic-<board>-squashfs-sysupgrade.itb
   sysupgrade -n openonu-*-rtl9617c-generic-<board>-squashfs-sysupgrade.itb
   ~~~

### 3.3 ZTE ZX279133 / ZX279132 Installation (`.bin` & `.itb`)
1. **Backup Vendor Partitions**: Always back up `parameter tags`, `wlan` (Wi-Fi calibration), and `usercfg` before flashing!
2. **Board-Specific Prerequisites**:
   - **`zte_g7615` (ZX279132)**: Requires **Syzygy dual-UBI U-Boot** installed before flashing `*-squashfs-sysupgrade.bin`.
   - **`zte_f7615mv3`**: Stage-1 **initramfs-only** (`.itb` RAM-boot only; do not flash permanent sysupgrade).
3. **Verify & Flash**: Test `*-initramfs.itb` via U-Boot TFTP first if installing for the first time, then verify `cat /tmp/sysinfo/board_name` and run:
   ~~~sh
   sysupgrade -T openonu-*-zte-zx279133-<board>-squashfs-sysupgrade.bin
   sysupgrade -n openonu-*-zte-zx279133-<board>-squashfs-sysupgrade.bin
   ~~~

### 3.4 Common PON OLT Tuning
- **Airoha (`/etc/config/pon`)**:
  - **Multicast GEM Hardware Gate**: Managed in LuCI PON settings or `/sys/class/net/pon0/multicast_gem_rx` (`auto` default / `off` / `on`).
  - **ALCL (China Unicom XG-PON)**: `option omcc_version '0xb2'`, optional `option veip_entity_id '0x0701'` (`0x0a01`/`0xff01` built in).
  - **Huawei CTC EPON**: `option huawei_compat '1'`, `option force_service_ready '1'`, `option loid_padding 'leading'` (or `'trailing'`).
- **Realtek RTL9617C & ZTE**: Configure PON mode, LOID/SN/OMCI identity, hardware offload, QoS/SQM, IPTV, FXS, Mesh, and FTTR directly in the **OpenONU LuCI** web interface.

### 3.5 Enabling 1.4 GHz CPU Turbo Mode (Airoha AN7581 / AN7583 Only, Default = 1.2 GHz)
> [!WARNING]
> Requires flashing the companion **`bl31-u-boot.fip`** with 1.4 GHz OPP support (unpatched BL31 is safely clamped to `1.2 GHz`). Ensure adequate cooling before enabling `1.4 GHz`.

~~~sh
dmesg | grep airoha-cpu-pmdomain
uci set cpufreq.settings.boost='1' && uci commit cpufreq && /etc/init.d/cpufreq restart
cat /sys/devices/system/cpu/cpufreq/policy0/cpuinfo_cur_freq
~~~

### 3.6 USB 3.0 Storage, Samba 4, WireGuard, Tailscale & DAE
- **Samba 4 (Windows 11 24H2+ Compatible)**: Mount USB drive under **System → Mount Points**, run `smbpasswd -a root`, add share under **Services → Network Shares**, then access `\\192.168.1.1`.
- **WireGuard**: Configure under **Network → Interfaces → Add new interface (WireGuard VPN)** with built-in QR code (`qrencode`).
- **Tailscale**: `/etc/init.d/tailscale enable && /etc/init.d/tailscale start && tailscale up --advertise-routes=192.168.1.0/24 --accept-routes`.
- **DAE `v2.1.3` eBPF Engine** *(Airoha & ZTE)*: Copy `/etc/dae/config.dae.example` to `/etc/dae/config.dae` (`chmod 0600`), add `100.64.0.0/10`, WireGuard subnet, and UDP `41641`/`51820` as `direct`, then enable and start `/etc/init.d/dae`.

---

## 4. Building from Source

### 4.1 Automated Cloud Builds (GitHub Actions)
Three independent workflows are provided under **Actions**:
- **Airoha AN7581 & AN7583 (16 profiles)**: **`Build OpenONU AN7581 & AN7583 Firmware (Linux 7.4 UBI .itb)`** ([`.github/workflows/build-firmware.yml`](.github/workflows/build-firmware.yml))
- **Realtek RTL9617C Fleet (10 profiles)**: **`Build OpenONU RTL9617C Fleet (Linux 7.4 FIT .itb)`** ([`.github/workflows/build-rtl9617c.yml`](.github/workflows/build-rtl9617c.yml))
- **ZTE PON ONU Fleet (15 profiles)**: **`Build OpenONU ZTE PON ONU Fleet (Linux 7.4)`** ([`.github/workflows/build-zte.yml`](.github/workflows/build-zte.yml))

### 4.2 Local Manual Build (Ubuntu 24.04 LTS)
~~~bash
# 1. Install host dependencies
sudo apt-get update && sudo apt-get install -y \
  build-essential clang llvm lld dwarves flex bison g++ gawk gettext git \
  libncurses-dev libssl-dev libelf-dev libdw-dev libzstd-dev zlib1g-dev \
  python3-dev python3-setuptools python3-pyelftools swig rsync unzip \
  wget curl file time xsltproc zstd xz-utils cmake ninja-build pkg-config \
  cpio bc kmod libgnutls28-dev uuid-dev device-tree-compiler u-boot-tools

# 2. Update, patch, and install feeds (run patch-feeds.py before update -i & install -a)
./scripts/feeds update -a
python3 scripts/patch-feeds.py --strict
./scripts/feeds update -i
./scripts/feeds install -a

# 3a. Airoha AN7581/AN7583 — Linux 7.4-rc6 (omit kernel-7.4.config for Linux 6.18.66 LTS)
cat configs/xg040gmd.config configs/common.config configs/kernel-7.4.config > .config

# 3b. Realtek RTL9617C — Linux 7.4-rc6 (example: Youhua PT1570-H10-CT 2.5G)
{
  echo "CONFIG_TARGET_rtl9617c=y"
  echo "CONFIG_TARGET_rtl9617c_generic=y"
  echo "CONFIG_TARGET_rtl9617c_generic_DEVICE_youhua_pt1570_h10_ct_2p5g=y"
  cat configs/rtl9617c.config
} > .config

# 3c. ZTE ZX279133 / ZX279132 — Linux 7.4-rc6 (example: ZTE ZXHN G7715V5 Wi-Fi 7)
{
  echo "CONFIG_TARGET_zte=y"
  echo "CONFIG_TARGET_zte_zx279133=y"
  echo "CONFIG_TARGET_zte_zx279133_DEVICE_zte_g7715v5=y"
  cat configs/zte.config
} > .config

# 4. Resolve config & compile
make defconfig
make download -j8
make -j"$(nproc)"
~~~

---

## 5. Credits & License

- Built upon [OpenWrt](https://openwrt.org/), the Linux Kernel, and [`OpenWRT-fanboy/OpenW1700k`](https://github.com/OpenWRT-fanboy/OpenW1700k).
- **Airoha AN7581 / AN7583** PON stack and board support adapted from [`pbs05/ponwrt`](https://github.com/pbs05/ponwrt) and [`Li-tian-suo/ponwrt-hg5380a`](https://github.com/Li-tian-suo/ponwrt-hg5380a); SkyHigh SPI-NAND premature-ready workaround adapted from OpenWrt PR `#24847` (VitaliySochniy & Mikhail Zhilkin) + SkyHigh AN `002-23239`.
- **Realtek RTL9617C (Taurus)** platform drivers, device trees, PE/WFO/FXS/FTTR packages, and fixes ported to Linux 7.4 from [`lyq1996/rtl9617c-openwrt`](https://github.com/lyq1996/rtl9617c-openwrt), [`crysister/rtl9617c-immortalwrt`](https://github.com/crysister/rtl9617c-immortalwrt), [`crysister/rtl9617c-packages`](https://github.com/crysister/rtl9617c-packages), [`crysister/rtl9617c-toys`](https://github.com/crysister/rtl9617c-toys), and [`LazuliKao/openwrt-fttr`](https://github.com/LazuliKao/openwrt-fttr).
- **ZTE ZX279133 / ZX279132** platform drivers, 90 kernel patches, NPPT NPU, BTTL crypto, PON/SQM/Audit/IPTV/FTTR/Mesh packages, and 15 ONU device trees ported to Linux 7.4 from [`fxfall/ZWRT`](https://github.com/fxfall/ZWRT).
- Licensed under **GPL-2.0** (with LuCI components under **Apache-2.0**). See [`LICENSE`](LICENSE) for details.
