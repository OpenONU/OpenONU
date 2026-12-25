<div align="center">

<img src="package/luci-theme-openonu/htdocs/luci-static/openonu/logo_1024.png" width="88" height="88" alt="OpenONU Logo" />

# OpenONU

**面向 Airoha AN7581/AN7583、Realtek RTL9617C（Taurus）、ZTE ZX279133/ZX279132 与 ZTE ZX279128 四大平台的新一代 OpenWrt 整合固件**

[English](README.md) | **简体中文**

[![Kernel](https://img.shields.io/badge/Kernel-Linux%207.4%20正式版-394eff?style=flat-square&logo=linux&logoColor=white)](target/linux/generic/kernel-7.4)
[![Airoha](https://img.shields.io/badge/Airoha-AN7581%20%26%20AN7583%20(17%20机型)-1f2da0?style=flat-square)](target/linux/airoha)
[![Realtek](https://img.shields.io/badge/Realtek-RTL9617C%20Taurus%20(10%20机型)-007f39?style=flat-square)](target/linux/rtl9617c)
[![ZTE](https://img.shields.io/badge/ZTE-ZX279133%20%2F%20ZX279128%20(18%20机型)-0f6bd0?style=flat-square)](target/linux/zte)
[![Release](https://img.shields.io/github/v/release/OpenONU/OpenONU?style=flat-square&color=394eff)](https://github.com/OpenONU/OpenONU/releases)
[![License](https://img.shields.io/badge/License-GPL--2.0-404042?style=flat-square)](LICENSE)

</div>

---

**OpenONU** 是基于主线 OpenWrt 与最新 **Linux `7.4` 正式版**内核打造的高性能开源光猫与网关固件发行版，一站式支持**四大主流硬件平台**、共计 **45 款独立机型配置**：

1. **Airoha 达发 AN7581（四核）/ AN7583（双核）平台**（**17 款机型**，含新增 **VSOL V2902A-S**）：完整整合 `pbs05/ponwrt` XPON/GPON/EPON 协议栈、**原生 L2B 桥接与桥接 PPPoE 硬件加速**、**`luci-app-airoha-npu` v1.4.0**（NPU / FE / PPE / PLL 状态与超频）、**SkyHigh SPI-NAND 伪位反转修复**、**XG-PON 组播 GEM 硬件无感门控**（`multicast_gem_rx`）、华为 OLT O5 PLOAMd 抗退网加固、**AN7581/AN7583 USB 3.0 SerDes 修复**、安全 **1.4 GHz CPU `turbo-mode` 超频**（默认 `1.2 GHz`），并针对无无线旗舰机型实施有线专用裁剪与硬件加速优化。
2. **Realtek 瑞昱 RTL9617C（Taurus，四核）平台**（**10 款** FIT `.itb` 机型）：深度融合 `lyq1996/rtl9617c-openwrt`（同步至 2026-12-25 最新非 ACE RX 默认路径与分通道间接寄存器锁）与 `crysister/rtl9617c-immortalwrt` 全部驱动与修复并升级至 **Linux `7.4` 正式版**；通过**方案 A 严格 U-Boot 内存窗口门禁**（全系 `.itb < 48 MiB`、解压内核 `< 16 MiB`），创新采用**外置分离式 CO-RE BTF（`vmlinux-btf`）**在不增加内核 `Image` 体积的前提下内置 **DAE `v2.1.3` + `luci-app-dae`**，并在同一 Release 附带 **`honk` `v0.1.0-beta.8` + `luci-app-honk`** `.apk` 一键安装包，同时保留双核 800 MHz Taroko MIPS 硬件包引擎（**PE0/PE1 硬件卸载 + Wi-Fi WFO**）、RTL8852CE/RTL8192XBE AP 固件 `0.27.112`、原生 ARM64 FXS、天翼 TYFZA1 FTTR FPGA/ASIC、首包 L7 DPI QoS v2、IPTV v2 与 Multi-WAN v2。
3. **ZTE 中兴 ZX279133 / ZX279132（四核 ARM64）平台**（**17 款** PON 光猫机型，新增 **创维 SK-D847N** 与 **中兴 F7615TV3**）：完整移植 `fxfall/ZWRT` 的全部平台内核补丁与 17 款光猫设备树至 **Linux `7.4` 正式版**，涵盖原生 XG-PON / XGS-PON / GPON / 10G-EPON 协议栈与多 BOSA 自动校准、**NPPT NPU 全栈硬件卸载**、统一智能 SQM v5 + 32 MiB SE-DDR、零轮询 NPU L7 行为审计、专用 IPTV、**BTTL SEC/TRNG 24 算法硬件加解密 + kTLS**、`kmod-npu-tun` 64 帧批处理 XDP TUN 卸载、**MT7916 Wi-Fi 6 WOE 0-CPU 卸载**、**QCN9224 Wi-Fi 7（`ath12k`）** 与 **ZX279201 万兆伴随交换 / FTTR 下联 OLT**。
4. **ZTE 中兴 ZX279128（双核 ARMv7 Cortex-A9）平台**（新增 **中兴 ZXHN Z500**）：移植自 `fxfall/ZWRT` 并升级至 **Linux `7.4` 正式版**，完整支持片上 PPE + 3 口千兆交换、MT7613BE（5 GHz）+ MT7603E（2.4 GHz）+ L2C-310 IO 读锁、FullCone NAT、原生 nftables TPROXY/Socket/TUN 内核模块及精简版 OpenONU LuCI（适配 8 MiB `openwrt` 分区）。

全系 64 位平台全面升级 **DAE `v2.1.3` + 最新 `honk` `v0.1.0-beta.8`（内置 `doona` Web UI + Clash/Native API）** 与官方 **`luci-app-dae` / `luci-app-honk` / `luci-lib-daeuniverse`**，同时完整保留所有原生 **nftables TPROXY / Socket / NFQUEUE / TUN** 内核模块、**默认 `65536` 最大连接数**、**FullCone NAT**、**USB 3.0 UASP + 自动挂载（`fstab`）+ Samba 4 轻 NAS**、**WireGuard & Tailscale**，以及内置**首页 4 张 HiDPI 实时历史曲线图**的 **OpenONU** 毛玻璃 LuCI 主题。

<img width="1320" height="879" alt="OpenONU 中文界面浅色" src="https://github.com/user-attachments/assets/5314faad-570b-4e53-a41e-14320567e501" />
<img width="1314" height="878" alt="OpenONU 中文界面深色" src="https://github.com/user-attachments/assets/8c9434b7-ef4d-4d34-a177-15c3b94b02fb" />

> [!CAUTION]
> **刷机前务必备份原机光模块校准与身份分区**（如 `bosa`、`ri`、`factory`、`reservearea`、`parameter tags`、`wlan`、`usercfg` 或原厂校准分区）！
> 丢失光模块校准数据将导致光口无法正常发光或无法在 OLT 注册上线。
> **严禁跨平台/跨芯片/跨机型混刷固件或 U-Boot**：`Airoha AN7581`、`Airoha AN7583`、`Realtek RTL9617C`、`ZTE ZX279133/ZX279132` 与 `ZTE ZX279128` 底层架构完全不同，切勿混刷。

---

## 1. 四大平台支持机型与产物矩阵（共 45 款）

云端工作流统一基于 **Linux `7.4` 正式版**内核编译，并开启 `CONFIG_TARGET_PER_DEVICE_ROOTFS=y` 为每款机型生成互不污染的独立 rootfs。

### 1.1 平台一：Airoha AN7581 & AN7583（`target/linux/airoha` · 17 款机型）

> [!IMPORTANT]
> **有线专用裁剪**：两款机型均无 Wi-Fi，已刻意排除 MT7916/MT7996 专属 WED / 98K NPU 补丁，避免破坏原版 NPU 固件加载；同时未强制启用 eip93（防止 DMA 优先级反转拖慢网速），AN7581 启用 ARM64 NEON AES，AN7583 启用 ARMv8 Crypto Extensions。

#### Airoha AN7581（`airoha/an7581` · 4× Cortex-A53 · ARM64 NEON AES · 最高 1.4 GHz Turbo）

| 品牌 | 机型 | 编译 Profile | 无线 Wi-Fi | 硬件规格与刷机说明 |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MD (UBI) | `nokia_xg-040g-md-ubi` | — | **未改机 MD 首选**：1×2.5G (`lan1`, EN8811H) + 3×1G + **修复版满血 USB 3.0** + EN7572 PON + SkyHigh 闪存伪位反转修复 |
| **Nokia** | XG-040G-MD (USB-SFP) | `nokia_xg-040g-md-ubi-usb-sfp` | — | 将 USB 3.0 SerDes 复用为第二路 2.5G `lan5`（USB 降为 2.0，仅限硬件改机版） |
| **Nokia** | XG-040G-TF (UBI) | `nokia_xg-040g-tf-ubi` | — | 1×2.5G + 3×1G + 修复版满血 USB 3.0 + EN7572 PON |
| **Gemtek** | XG2010G | `gemtek_xg2010g` | — | 2×10G (RTL8261N) + 1×2.5G (EN8811H) + 1×1G + EN7572 PON |
| **FiberHome** | HG5382A | `fiberhome_hg5382a` | — | 平行 NAND + MaxLinear GPY211 2.5G + `paged-bosa` + 原生 L2B 桥接 PPPoE 硬件加速 |
| **FiberHome** | HG5585F (电信 CT / 联通 CU) | `fiberhome_hg5585f-ct` / `-cu` | MT7916 | 平行 NAND + 2.5G + **修复版满血 USB 3.0** + `paged-bosa` + 组播 GEM 硬件门控 |
| **FiberHome** | HG5585F (USB-SFP) | `fiberhome_hg5585f-ct-usb-sfp` / `-cu-usb-sfp` | MT7916 | 将 USB 3.0 SerDes 通道复用为 2.5G `lan5` |
| **FiberHome** | AN4475-G2 | `fiberhome_an4475-g2` | — | 2 MiB `factory` UBI 卷 + PCA953x 灯控 + Realtek/Motorcomm PHY + USB 3.0 |
| **ZNXT** | ZN504XG-D | `znxt_zn504xg-d` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **ZNXT** | ZN515XG-D | `znxt_zn515xg-d` | MT7916 | 1×2.5G (EN8811H) + USB 3.0 + 内置 MT7916 校准 EEPROM + EN7572 PON |
| **UnionMan** | UNG00A | `unionman_ung00a` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **H3C** | HM2004-DU | `h3c_hm2004-du` | MT7916 | FTTR 主网关 + 1×2.5G (EN8811H) + USB 3.0 + 1 MiB `factory` 布局 |

#### Airoha AN7583（`airoha/an7583` · 2× Cortex-A53 · ARMv8 Crypto Extensions · 最高 1.4 GHz Turbo）

| 品牌 | 机型 | 编译 Profile | 无线 Wi-Fi | 硬件规格与刷机说明 |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MF (UBI) | `nokia_xg-040g-mf-ubi` | — | 1×2.5G (`lan1`, EN8811H) + 3×1G (`lan2..4`) + **修复版满血 USB 3.0** + 原生 L2B 桥接 PPPoE 硬件加速 + EN7572 PON |
| **FiberHome** | HG5580A / HG5380A (UBI) | `fiberhome_hg5580a-ubi` | — | **HG5580A 与 HG5380A 双机通刷 UBI 镜像**（1×2.5G YT8821 + 3×1G + `paged-bosa`/EN7572） |
| **VSOL 芯德** | V2902A-S | `vsol_v2902a-s` | — | 1×GE + 1×10G SFP+ + EN7572 XG/XGS-PON，32 MiB 精简版（输出 `tcboot.bin` / `tclinux.bin` / `sysupgrade.bin` / `initramfs-uImage.itb`） |

---

### 1.2 平台二：Realtek RTL9617C / Taurus（`target/linux/rtl9617c` · 10 款 FIT `.itb`）

基于 **Linux `7.4` 正式版**原生支持瑞昱 RTL9617C（Taurus）四核 Cortex-A53 10G PON SoC 与双核 800 MHz Taroko MIPS 硬件包引擎（`PE0`/`PE1`），完整整合 `lyq1996/rtl9617c-openwrt` 与 `crysister/rtl9617c-immortalwrt` 的全部 10 款机型与最新修复补丁。

> [!IMPORTANT]
> **RTL9617C 方案 A 内存窗口硬门禁 + DAE / Honk 完整支持**：由于 `rtl9617c-uboot` 存在 `48 MiB` `.itb` 解压上限与 `16 MiB` 内核 `Image` 上限，RTL9617C 平台采用外置分离式 CO-RE BTF（`vmlinux-btf`，仅 ~220 KiB，不占内核 `Image` 空间），在严格满足 `< 48 MiB` / `< 16 MiB` CI 门禁的前提下将 **`dae` v2.1.3 + `luci-app-dae` + 全部 eBPF/NFQUEUE/TPROXY/Socket/TUN 内核模块**直接内置于每份 `.itb` 固件，并将 **`honk` v0.1.0-beta.8 + `luci-app-honk`** 打包为 `.apk` 随同一 Release 发布，一行命令即可安装到可写 UBIFS 分区（`apk add --allow-untrusted honk-*.apk luci-app-honk-*.apk`）。

| 品牌 | 机型 | 编译 Profile | 网口与光口 | 无线 Wi-Fi / WFO | FXS 语音 / FTTR 扩展 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **友华 Youhua** | PT1500-H10 2.5G | `youhua_pt1500_h10_2p5g` | 1×2.5G + 3×GE，10G PON | — | 原生 ARM64 FXS（Le964x） |
| **友华 Youhua** | PT1500-H01 2.5G | `youhua_pt1500_h01_2p5g` | 1×2.5G + 3×GE，10G PON | — | — |
| **友华 Youhua** | PT1570-H10-CU 2.5G | `youhua_pt1570_h10_cu_2p5g` | 1×2.5G + 3×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | 原生 ARM64 FXS（Le964x） |
| **友华 Youhua** | PT1570-H10-CT 2.5G | `youhua_pt1570_h10_ct_2p5g` | 1×2.5G + 3×GE，10G PON | RTL8852CE + RTL8192XBE（WFO + 共享 LED） | 原生 ARM64 FXS（Le964x） |
| **友华 Youhua** | PT1570-R10 4GE | `youhua_pt1570_r10_4ge` | 4×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | — |
| **天翼 Tianyi** | TYFCA1 2.5G（RTL9607DM） | `tianyi_tyfca1_2p5g` | 1×2.5G + 3×GE，GPON/EPON | RTL8852CE + RTL8192XBE（WFO） | — |
| **天翼 Tianyi** | TYFZA1 2.5G（FPGA） | `tianyi_tyfza1_2p5g` | 1×2.5G + 3×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | PEF31001 FXS + 紫光 2.5G FTTR FPGA |
| **天翼 Tianyi** | TYFZA1 4GE（FPGA） | `tianyi_tyfza1_4ge` | 4×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | PEF31001 FXS + 紫光 2.5G FTTR FPGA |
| **天翼 Tianyi** | TYFZA1 2.5G（ASIC） | `tianyi_tyfza1_2p5g_asic` | 1×2.5G + 3×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | PEF31001 FXS + UMM1001M FTTR ASIC |
| **天翼 Tianyi** | TYFZA1 4GE（ASIC） | `tianyi_tyfza1_4ge_asic` | 4×GE，10G PON | RTL8852CE + RTL8192XBE（WFO） | PEF31001 FXS + UMM1001M FTTR ASIC |

---

### 1.3 平台三：ZTE 中兴 ZX279133 / ZX279132（`target/linux/zte` · 17 款 PON 光猫）

完整移植自 `fxfall/ZWRT` 并升级至 **Linux `7.4` 正式版**内核，云端单次构建输出 16 款可刷写 `*-squashfs-sysupgrade.bin` + 全部 17 款内存启动 `*-initramfs.itb`（`zte_f7615mv3` 仅限第一阶段 initramfs 内存引导）。

| 品牌 | 机型 | 编译 Profile | SoC / 闪存布局 | 接口规格 | 无线 Wi-Fi / 扩展能力 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **星网 STAR** | SG350H | `star_sg350h` | ZX279133，`zxboot-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **移动 CMDC** | HX5-9saLite | `cmdc_hx5-9salite` | ZX279133，`zxboot-ubi`（多配置） | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **创维 Skyworth** | SK-D840N | `skyworth_sk-d840n` | ZX279133，`zxboot-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **创维 Skyworth** | SK-D847N | `skyworth_sk-d847n` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **创维 Skyworth** | SK-D849N 联通 | `skyworth_sk-d849n-cu` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7005MV3 | `zte_f7005mv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7005TV3 | `zte_f7005tv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G-EPON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7015TV3 | `zte_f7015tv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，XG-PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7015UV3b | `zte_f7015uv3b` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN G7615 | `zte_g7615` | ZX279132，Syzygy 双 UBI | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE）+ ZTE Mesh |
| **中兴 ZTE** | ZXHN F7615MV3 | `zte_f7615mv3` | ZX279133，仅 initramfs | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE），仅 `.itb` 内存引导 |
| **中兴 ZTE** | ZXHN F7615MV30 | `zte_f7615mv30` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN F7615TV3 | `zte_f7615tv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN F7615UV3b | `zte_f7615uv3b` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN G7615AV5 | `zte_g7615av5` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，Combo PON | MT7916 Wi-Fi 6（WOE）+ FTTR OLT + Mesh + SR 灯控 |
| **中兴 ZTE** | ZXHN G7615V2 | `zte_g7615v2` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，10G PON | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN G7715V5 | `zte_g7715v5` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，10G PON | QCN9224 Wi-Fi 7（`ath12k` 双 MAC） |

### 1.4 平台四：ZTE 中兴 ZX279128（`target/linux/zx279128` · ARMv7 双核 Cortex-A9 · 1 款）

移植自 `fxfall/ZWRT` 并升级至 **Linux `7.4` 正式版**，完整保留原厂双槽安全回退机制（`kernel2` + 8 MiB `openwrt` SquashFS + 66 MiB UBIFS `rootfs_data`，输出 `sysupgrade.bin` 与内存引导 `initramfs.uImage`）。

| 品牌 | 机型 | 编译 Profile | SoC / 闪存布局 | 接口规格 | 无线 Wi-Fi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **中兴 ZTE** | ZXHN Z500（HW V11） | `zte_zxhn-z500` | ZX279128S，128 MiB DDR3 / 128 MiB SPI-NAND | 3×GE（WAN + LAN1 + LAN2，片上 PPE） | MT7613BE（5 GHz）+ MT7603E（2.4 GHz，L2C IO 读锁） |

---

## 2. 核心架构与更新亮点

- **全系升级 Linux `7.4` 正式版内核**：Airoha、RTL9617C、ZTE ZX279133 与 ZTE ZX279128 四大平台统一至主线 Linux `7.4` 稳定正式版。
- **Airoha 原生 L2B 桥接与桥接 PPPoE 硬件卸载（`999-06`）+ `luci-app-airoha-npu` v1.4.0**：在 AN7581 与 AN7583 上同步支持 VLAN-aware 桥接（`pon0:t <-> lanX:t`）、VLAN 子口桥接（`pon0.VID <-> lanX`）与 DSA 口（`lan2..4`）原生 `L2B` PPE 硬件加速，并在 `FLOW_BLOCK_BIND` 自动拉起 NPU；同时内置 `luci-app-airoha-npu` v1.4.0（含 `/dev/mem` 与 BusyBox `devmem`）查看 NPU/FE/PPE/PLL 实时状态。
- **USB 3.0 与自动挂载全面修复**：修复 AN7581（`an7581.dtsi` + `220-07` SerDes 复用保护）与 AN7583（`an7583.dtsi` + `607-02` USB3 SerDes 切换）USB 3.0 枚举问题，并在全平台 `fstab` 默认开启 `anon_mount=1` / `auto_mount=1` / `auto_swap=1` 实现插盘即自动挂载。
- **DAE `v2.1.3` + Honk `v0.1.0-beta.8` 全平台 eBPF 生态**：Airoha 与 ZTE 内置 `dae` + `honk`（内置 `doona` Web UI `:9527` + Clash/Native API）及 `luci-app-dae` / `luci-app-honk`；RTL9617C 内置 `dae` + `vmlinux-btf` + `luci-app-dae` 并在 Release 提供 `honk` + `luci-app-honk` `.apk` 一键包；全平台完整保留原生 nftables TPROXY / Socket / NFQUEUE / TUN 内核模块。
- **OpenONU 定制主题与实时 4 曲线遥测看板**：默认最大连接数 `65536`，首页 4 张 HiDPI 实时历史曲线（实时网速 RX/TX、CPU 温度、CPU 频率、内存占用），零闪存损耗内存环形缓冲。

---

## 3. 刷机与快速配置指南

- **Airoha AN7581 / AN7583**：核对 `SHA256SUMS.txt` 后刷入对应 `*-squashfs-sysupgrade.itb`；**VSOL V2902A-S** 首次通过 U-Boot TFTP 刷入 `tcboot.bin` / `tclinux.bin`（后续使用 `*-squashfs-sysupgrade.bin`）。
- **Realtek RTL9617C**：从 ImmortalWrt（`opkg`）跨系统刷入 OpenONU（`apk`）时务必执行 `sysupgrade -n` 不保留配置；U-Boot Web 恢复（`http://192.168.0.1`）请务必接千兆 LAN 口。如需启用 `honk`，在路由器执行 `apk add --allow-untrusted honk-*.apk luci-app-honk-*.apk` 即可（所有内核/BTF/规则库依赖均已内置）。
- **ZTE ZX279133 / ZX279132 & ZX279128**：刷前务必备份 `parameter tags`、`wlan` 与 `usercfg`；`zte_g7615` 需先刷 Syzygy 双 UBI U-Boot；`zte_zxhn-z500` 首次通过 U-Boot TFTP 引导 `*-initramfs.uImage` 后再执行 `sysupgrade -n`。
- **DAE & Honk 使用说明**：在 LuCI「服务 → dae」或「服务 → honk」直接管理配置与日志（`honk` 内置 `doona` 面板地址 `http://<路由器IP>:9527/`）；两者共用 `dae0`/`daens` 不可同时运行，LuCI 切换时会自动互斥停止另一项。

---

## 4. 云端自动编译（GitHub Actions）

- **Airoha AN7581 & AN7583（17 机型）**：[`.github/workflows/build-firmware.yml`](.github/workflows/build-firmware.yml)
- **Realtek RTL9617C（10 机型 + `honk` `.apk`）**：[`.github/workflows/build-rtl9617c.yml`](.github/workflows/build-rtl9617c.yml)
- **ZTE ZX279133 / ZX279132（17 机型）**：[`.github/workflows/build-zte.yml`](.github/workflows/build-zte.yml)
- **ZTE ZX279128（ZXHN Z500，ARMv7）**：[`.github/workflows/build-zx279128.yml`](.github/workflows/build-zx279128.yml)

---

## 5. 致谢与开源协议

- 基于 [OpenWrt](https://openwrt.org/)、Linux `7.4` 正式版内核及 [`OpenWRT-fanboy/OpenW1700k`](https://github.com/OpenWRT-fanboy/OpenW1700k) 构建。
- **Airoha AN7581 / AN7583**：[`pbs05/ponwrt`](https://github.com/pbs05/ponwrt)、[`Li-tian-suo/ponwrt-hg5380a`](https://github.com/Li-tian-suo/ponwrt-hg5380a)、[`Enceka/luci-app-airoha-npu`](https://github.com/Enceka/luci-app-airoha-npu) 及 OpenWrt PR `#24847`。
- **Realtek RTL9617C（Taurus）**：[`lyq1996/rtl9617c-openwrt`](https://github.com/lyq1996/rtl9617c-openwrt)、[`crysister/rtl9617c-immortalwrt`](https://github.com/crysister/rtl9617c-immortalwrt)、[`crysister/rtl9617c-packages`](https://github.com/crysister/rtl9617c-packages)、[`crysister/rtl9617c-toys`](https://github.com/crysister/rtl9617c-toys) 及 [`LazuliKao/openwrt-fttr`](https://github.com/LazuliKao/openwrt-fttr)。
- **ZTE ZX279133 / ZX279132 / ZX279128**：[`fxfall/ZWRT`](https://github.com/fxfall/ZWRT)。
- **eBPF 透明流量栈**：[`daeuniverse/dae`](https://github.com/daeuniverse/dae)、[`daeuniverse/honk`](https://github.com/daeuniverse/honk) 与 [`daeuniverse/openwrt-packages`](https://github.com/daeuniverse/openwrt-packages)。
- 本仓库遵循 **GPL-2.0** 开源协议发布（LuCI 组件遵循 **Apache-2.0** / **GPL-3.0** 协议），详见 [`LICENSE`](LICENSE)。
