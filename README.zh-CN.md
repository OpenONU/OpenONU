<div align="center">

<img src="package/luci-theme-openonu/htdocs/luci-static/openonu/logo_1024.png" width="88" height="88" alt="OpenONU Logo" />

# OpenONU

**面向 Airoha AN7581/AN7583、Realtek RTL9617C（Taurus）与 ZTE ZX279133/ZX279132 三大光猫平台的新一代 OpenWrt 整合固件**

[English](README.md) | **简体中文**

[![Kernel](https://img.shields.io/badge/Kernel-Linux%207.4--rc6%20%2F%206.18.66%20LTS-394eff?style=flat-square&logo=linux&logoColor=white)](configs/kernel-7.4.config)
[![Airoha](https://img.shields.io/badge/Airoha-AN7581%20%26%20AN7583%20(16%20机型)-1f2da0?style=flat-square)](target/linux/airoha)
[![Realtek](https://img.shields.io/badge/Realtek-RTL9617C%20Taurus%20(10%20机型)-007f39?style=flat-square)](target/linux/rtl9617c)
[![ZTE](https://img.shields.io/badge/ZTE-ZX279133%20%2F%20ZX279132%20(15%20机型)-0f6bd0?style=flat-square)](target/linux/zte)
[![Release](https://img.shields.io/github/v/release/OpenONU/OpenONU?style=flat-square&color=394eff)](https://github.com/OpenONU/OpenONU/releases)
[![License](https://img.shields.io/badge/License-GPL--2.0-404042?style=flat-square)](LICENSE)

</div>

---

**OpenONU** 是基于主线 OpenWrt 与前沿 **Linux `7.4-rc6`** 内核（Airoha 平台同时保留 Linux `6.18.66` LTS 本地构建支持）打造的高性能开源光猫固件发行版，一站式支持**三大主流 10G PON 光猫硬件平台**、共计 **41 款独立机型配置**：

1. **Airoha 达发 AN7581（四核）/ AN7583（双核）平台**（**16 款** UBI FIT `.itb` 机型）：完整整合 `pbs05/ponwrt` XPON/GPON/EPON 协议栈、**SkyHigh SPI-NAND 伪位反转修复**、**XG-PON 组播 GEM 硬件无感门控**（`multicast_gem_rx`）、安全 **1.4 GHz CPU `turbo-mode` 超频**（默认 `1.2 GHz`），并针对无无线旗舰机型实施有线专用裁剪与硬件加速优化。
2. **Realtek 瑞昱 RTL9617C（Taurus，四核）平台**（**10 款** FIT `.itb` 机型）：深度融合 `lyq1996/rtl9617c-openwrt` 与 `crysister/rtl9617c-immortalwrt` 双仓库的全部板级支持、净室平台驱动与漏洞稳定性修复并升级至 **Linux `7.4-rc6`**；通过**方案 A 严格 U-Boot 内存窗口门禁**（全系 `.itb < 48 MiB`、解压内核 `< 16 MiB`、`pinctrl-taurus` 与 `revB` GPHY 完整内置），支持双核 800 MHz Taroko MIPS 硬件包引擎（**PE0/PE1 硬件卸载 + Wi-Fi WFO**）、RTL8852CE/RTL8192XBE AP 固件 `0.27.112`、原生 ARM64 FXS、天翼 TYFZA1 FTTR FPGA/ASIC、首包 L7 DPI QoS v2、IPTV v2 与 Multi-WAN v2。
3. **ZTE 中兴 ZX279133 / ZX279132（四核）平台**（**15 款** PON 光猫机型）：完整移植 `fxfall/ZWRT` 的全部 90 个平台内核补丁与 15 款光猫设备树至 **Linux `7.4-rc6`**，涵盖原生 XG-PON / XGS-PON / GPON / 10G-EPON 协议栈与多 BOSA 自动校准、**NPPT NPU 全栈硬件卸载**（L2/L3/PPPoE/NAT44/NAT66/WireGuard/IPsec/GRE/VXLAN）、统一智能 SQM v5 + 32 MiB SE-DDR、零轮询 NPU L7 行为审计、专用 IPTV、**BTTL SEC/TRNG 24 算法硬件加解密 + kTLS**、`kmod-npu-tun` 64 帧批处理 XDP TUN 卸载、**MT7916 Wi-Fi 6 WOE 0-CPU 卸载**、**QCN9224 Wi-Fi 7（`ath12k`）** 与 **ZX279201 万兆伴随交换 / FTTR 下联 OLT**。

三大平台统一默认启用 **`65536` 最大连接数**（`net.netfilter.nf_conntrack_max=65536`）、**FullCone NAT**（O(1) 哈希表 + 批量 GC）、**USB 3.0 UASP + Samba 4 轻 NAS**、**WireGuard & Tailscale** 异地组网，以及全新升级的 **OpenONU** 毛玻璃 LuCI 主题（内置**首页 4 张 HiDPI 实时历史曲线图**：实时网速、CPU 温度、CPU 频率、内存占用 + 活动连接数指示条，零闪存损耗内存环形缓冲）；Airoha 与 ZTE 平台另内置 **DAE `v2.1.3` eBPF/BTF** 高性能流量路由引擎。

<img width="1320" height="879" alt="OpenONU 中文界面浅色" src="https://github.com/user-attachments/assets/5314faad-570b-4e53-a41e-14320567e501" />
<img width="1314" height="878" alt="OpenONU 中文界面深色" src="https://github.com/user-attachments/assets/8c9434b7-ef4d-4d34-a177-15c3b94b02fb" />

> [!CAUTION]
> **刷机前务必备份原机光模块校准与身份分区**（如 `bosa`、`ri`、`factory`、`reservearea`、`parameter tags`、`wlan`、`usercfg` 或原厂校准分区）！
> 丢失光模块校准数据将导致光口无法正常发光或无法在 OLT 注册上线。
> **严禁跨平台/跨芯片/跨机型混刷固件或 U-Boot**：`Airoha AN7581`、`Airoha AN7583`、`Realtek RTL9617C` 与 `ZTE ZX279133/ZX279132` 底层架构完全不同，切勿混刷。

---

## 1. 三大光猫平台支持机型与产物矩阵（共 41 款）

云端 3 条独立 GitHub Actions 工作流统一基于 **Linux `7.4-rc6`** 内核编译，并开启 `CONFIG_TARGET_PER_DEVICE_ROOTFS=y` 为每款机型生成互不污染的独立 rootfs（纯有线、Wi-Fi 6/7、FXS 语音、FTTR FPGA/ASIC/OLT 各自精准按需打包）。

### 1.1 平台一：Airoha AN7581 & AN7583（`target/linux/airoha` · 16 款 UBI FIT `.itb`）

> [!IMPORTANT]
> **有线专用裁剪**：两款机型均无 Wi-Fi，已刻意排除 MT7916/MT7996 专属 WED / 98K NPU 补丁，避免破坏原版 NPU 固件加载；同时未强制启用 eip93（防止 DMA 优先级反转拖慢网速），AN7581 启用 ARM64 NEON AES，AN7583 启用 ARMv8 Crypto Extensions。

#### Airoha AN7581（`airoha/an7581` · 4× Cortex-A53 · ARM64 NEON AES · 最高 1.4 GHz Turbo）

| 品牌 | 机型 | 编译 Profile | 无线 Wi-Fi | 硬件规格与刷机说明 |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MD (UBI) | `nokia_xg-040g-md-ubi` | — | **未改机 MD 首选**：1×2.5G (`lan1`, EN8811H) + 3×1G + **满血 USB 3.0** + EN7572 PON + SkyHigh 闪存伪位反转修复 |
| **Nokia** | XG-040G-MD (USB-SFP) | `nokia_xg-040g-md-ubi-usb-sfp` | — | 将 USB 3.0 SerDes 复用为第二路 2.5G `lan5`（USB 降为 2.0，仅限硬件改机版） |
| **Nokia** | XG-040G-TF (UBI) | `nokia_xg-040g-tf-ubi` | — | 1×2.5G + 3×1G + 满血 USB 3.0 + EN7572 PON |
| **Gemtek** | XG2010G | `gemtek_xg2010g` | — | 2×10G (RTL8261N) + 1×2.5G (EN8811H) + 1×1G + EN7572 PON |
| **FiberHome** | HG5382A | `fiberhome_hg5382a` | — | 平行 NAND + MaxLinear GPY211 2.5G + `paged-bosa` 光模块驱动 |
| **FiberHome** | HG5585F (电信 CT / 联通 CU) | `fiberhome_hg5585f-ct` / `-cu` | MT7916 | 平行 NAND + 2.5G + **满血 USB 3.0** + `paged-bosa` + 组播 GEM 硬件门控 |
| **FiberHome** | HG5585F (USB-SFP) | `fiberhome_hg5585f-ct-usb-sfp` / `-cu-usb-sfp` | MT7916 | 将 USB 3.0 SerDes 通道复用为 2.5G `lan5` |
| **FiberHome** | AN4475-G2 | `fiberhome_an4475-g2` | — | 2 MiB `factory` UBI 卷 + PCA953x 灯控 + Realtek/Motorcomm PHY + USB 3.0 |
| **ZNXT** | ZN504XG-D | `znxt_zn504xg-d` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **ZNXT** | ZN515XG-D | `znxt_zn515xg-d` | MT7916 | 1×2.5G (EN8811H) + USB 3.0 + 内置 MT7916 校准 EEPROM + EN7572 PON |
| **UnionMan** | UNG00A | `unionman_ung00a` | — | 1×2.5G (EN8811H) + 3×1G + EN7572 PON |
| **H3C** | HM2004-DU | `h3c_hm2004-du` | MT7916 | FTTR 主网关 + 1×2.5G (EN8811H) + USB 3.0 + 1 MiB `factory` 布局 |

#### Airoha AN7583（`airoha/an7583` · 2× Cortex-A53 · ARMv8 Crypto Extensions · 最高 1.4 GHz Turbo）

| 品牌 | 机型 | 编译 Profile | 无线 Wi-Fi | 硬件规格与刷机说明 |
| :--- | :--- | :--- | :---: | :--- |
| **Nokia** | XG-040G-MF (UBI) | `nokia_xg-040g-mf-ubi` | — | 1×2.5G (`lan1`, EN8811H) + 3×1G (`lan2..4`) + **满血 USB 3.0** + EN7572 PON |
| **FiberHome** | HG5580A / HG5380A (UBI) | `fiberhome_hg5580a-ubi` | — | **HG5580A 与 HG5380A 双机通刷 UBI 镜像**（1×2.5G YT8821 + 3×1G + `paged-bosa`/EN7572） |

#### Airoha 平台选型提示
- **`-usb-sfp` 版本选型警告**：在 AN7581 硬件上，USB 3.0 高速通道与一路 HSGMII 2.5G 共享同一条 SerDes 通道。**未做 USB 转 SFP 硬件改机或需要使用 USB 3.0 移动硬盘跑 Samba 4 的用户，请务必刷标准 `-ubi` 版本**。
- **双内核说明（`7.4-rc6` 与 `6.18.66` LTS）**：Airoha 源码树同时维护 `6.18.66` LTS 与 `7.4-rc6` 两套全量 `--fuzz=0` 补丁；云端 Releases 默认提供 `7.4-rc6` 固件。

---

### 1.2 平台二：Realtek RTL9617C / Taurus（`target/linux/rtl9617c` · 10 款 FIT `.itb`）

基于 **Linux `7.4-rc6`** 原生支持瑞昱 RTL9617C（Taurus）四核 Cortex-A53 10G PON SoC 与双核 800 MHz Taroko MIPS 硬件包引擎（`PE0`/`PE1`），完整整合 `lyq1996/rtl9617c-openwrt` 与 `crysister/rtl9617c-immortalwrt` 的全部 10 款机型与修复补丁。

> [!IMPORTANT]
> **RTL9617C 方案 A U-Boot 内存窗口硬门禁**：由于 `rtl9617c-uboot` 存在 `48 MiB` 解压窗口（`0x05000000 -> 0x08000000`）与 `16 MiB` 内核窗口（`0x08000000 -> 0x09000000` NI 包内存），RTL9617C 平台已刻意裁剪 `DEBUG_INFO`/`BTF`/`dae` 并采用 `SQUASHFS_BLOCK_SIZE=1024`，CI 编译后自动硬校验每份 `.itb < 48 MiB` 且解压后内核 `Image < 16 MiB`（实测 `13.38 MiB`）且包含 `pinctrl-taurus` 与 `revB` GPHY 驱动，彻底杜绝超窗变砖。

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

### 1.3 平台三：ZTE 中兴 ZX279133 / ZX279132（`target/linux/zte` · 15 款 PON 光猫）

完整移植自 `fxfall/ZWRT` 并升级至 **Linux `7.4-rc6`** 内核，云端单次构建输出 14 款可刷写 `*-squashfs-sysupgrade.bin` + 全部 15 款内存启动 `*-initramfs.itb`（`zte_f7615mv3` 仅限第一阶段 initramfs 内存引导）。

| 品牌 | 机型 | 编译 Profile | SoC / 闪存布局 | 接口规格 | 无线 Wi-Fi / 扩展能力 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **星网 STAR** | SG350H | `star_sg350h` | ZX279133，`zxboot-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **移动 CMDC** | HX5-9saLite | `cmdc_hx5-9salite` | ZX279133，`zxboot-ubi`（多配置） | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **创维 Skyworth** | SK-D840N | `skyworth_sk-d840n` | ZX279133，`zxboot-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **创维 Skyworth** | SK-D849N 联通 | `skyworth_sk-d849n-cu` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7005MV3 | `zte_f7005mv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7005TV3 | `zte_f7005tv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G-EPON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7015TV3 | `zte_f7015tv3` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，XG-PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN F7015UV3b | `zte_f7015uv3b` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | 纯有线光猫 |
| **中兴 ZTE** | ZXHN G7615 | `zte_g7615` | ZX279132，Syzygy 双 UBI | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE）+ ZTE Mesh |
| **中兴 ZTE** | ZXHN F7615MV3 | `zte_f7615mv3` | ZX279133，仅 initramfs | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE），仅 `.itb` 内存引导 |
| **中兴 ZTE** | ZXHN F7615MV30 | `zte_f7615mv30` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN F7615UV3b | `zte_f7615uv3b` | ZX279133，`nand-ubi` | 1×2.5G + 3×GE，10G PON，2×USB | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN G7615AV5 | `zte_g7615av5` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，Combo PON | MT7916 Wi-Fi 6（WOE）+ FTTR OLT + Mesh + SR 灯控 |
| **中兴 ZTE** | ZXHN G7615V2 | `zte_g7615v2` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，10G PON | MT7916 Wi-Fi 6（WOE） |
| **中兴 ZTE** | ZXHN G7715V5 | `zte_g7715v5` | ZX279133，`nand-ubi` | 1×2.5G（ZX279201）+ 3×GE，10G PON | QCN9224 Wi-Fi 7（`ath12k` 双 MAC） |

---

## 2. 核心架构与补丁清单

### 2.1 Airoha AN7581 / AN7583 平台架构（`target/linux/airoha` & `package/pon/`）
- **PON 驱动与用户态协议栈**：
  - 完整整合 `pbs05/openwrt-pon-drivers` 与 `pbs05/openwrt-pon-userspace`（`airoha-pon-frontends`、`airoha-xpon`、`airoha-ponctl`、`airoha-pon-daemons`、`airoha-pon-debug`、`luci-app-pon`、`luci-app-iptv`）。
  - **XG-PON 组播 GEM 硬件无感门控（`multicast_gem_rx`）**：周期性追踪 `pon0->mc` 真实组播订阅（覆盖 `8021q` VLAN 子口，过滤 `224.0.0.0/24`、SSDP 与 IPv6 链路本地组播），无活跃订阅时直接在芯片 MAC 层关闭组播 GEM 接收，彻底杜绝 HG5585F 等机型 `pon0` 收到 OLT 下发的垃圾组播洪泛；纯组播更新不触发 `netif_carrier_off`、永不断 PPPoE 拨号，并支持 LuCI 模式切换（`auto` 默认 / `off` / `on`）及 L2 IPTV 桥接联动。
  - **SkyHigh SPI-NAND 伪位反转修复（`902-mtd-spinand-skyhigh-workaround-premature-ready-bit.patch`）**：融合 OpenWrt PR `#24847` 与 SkyHigh AN `002-23239`（`15–25 µs` 稳定延时确认循环），覆盖读/连续读/写/擦除/复位全部 5 条路径，彻底消除 Nokia XG-040G-MD / TF / MF 等机型 `S35ML-3` 闪存在 50 MHz SNFI 下的大量误报 UBI 位反转与无效 PEB 擦写损耗。
  - **多厂商 OLT 与 IPTV 修复**：修复 CTC 2.1/3.0 OAM SN 上报（`airoha-pon-daemons`）、SFP 发射光功率与 DDM 读取、IPTV 802.1p 出口 QoS 优先级映射（`omcproxy` + `luci-app-iptv` 开机无损配置），完整支持华为 OLT 私有能力 ME（`0xfff9`/`0xffb1`）及联通 ALCL XG-PON OLT（`omcc_version = '0xb2'`）。
- **安全 1.4 GHz CPU `turbo-mode` 超频**：保留原厂 `smcc_opp0..14`（`500..1200 MHz`）并追加 `1250–1400 MHz`（默认 `boost=0`），旧版未打补丁 BL31 自动钳位至 `1.2 GHz`。
- **有线专用裁剪与硬件加速**：
  - **有线专用裁剪**：两款机型均无 Wi-Fi，已刻意排除 MT7916/MT7996 专属 WED / 98K NPU 补丁，避免破坏原版 NPU 固件加载；同时未强制启用 eip93（防止 DMA 优先级反转拖慢网速），AN7581 启用 ARM64 NEON AES，AN7583 启用 ARMv8 Crypto Extensions。
  - **以太网 / PPE / PCS 与闪存**：平行 NAND + MediaTek ECC、SPI-NAND BMT；L2/L3 PPE 流表卸载、SRAM 拥塞阈值初始化（`947`）、外部 PHY HSGMII 失锁恢复（`948`/`949`）、双 PPE MTU/UPDMEM 同步（`952`/`953`）、`pon0` 自动关 GRO 与 `ubi.fm_autoconvert=1`。

### 2.2 Realtek RTL9617C（Taurus）Linux `7.4-rc6` 平台架构（`target/linux/rtl9617c/`）
- **核心启动与硬件修复（方案 A）**：修复 Linux 7.4 `drivers/pinctrl/Makefile` 条件门控确保 `pinctrl-taurus` 编入内核 `Image`；同步 OEM `ca-ne` 四口 GPHY `revB` MCU 电压与 SRAM 补丁（`ocp_timeout=0xff`，修复友华 PT1570/PT1500 千兆口协商）、Winbond `W25N04KVZEIR` 512 MiB NAND 几何修正、WDS `AP_VLAN` 流表回退及 TYFCA1 `700 MHz` 默认 CPU OPP。
- **Linux 7.4 API 迁移与 40 个零 Fuzz 补丁**：适配统一流表 `info->dev` + `upper_ifidx`、32 位 `flow_offload_tuple` 位域、L2TP/PPTP/DS-Lite/6RD 硬件卸载、Linux 7.4 AES 库与 `dst_release()` 提前释放 UAF 修复。
- **Taroko MIPS 双核包引擎、WFO、FXS 与 FTTR**：源码编译 `pe-offload.bin` + `pe-radio.bin`，集成 `rtw89` AP 固件 `0.27.112`、原生 ARM64 FXS、天翼 TYFZA1 FPGA/ASIC FTTR 与全套原生 LuCI 面板（`-pon`、`-pe`、`-qos-v2` L7 DPI、`-iptv-v2`、`-multiwan`、`-status-temp`、`-client-stats`）。

### 2.3 ZTE 中兴 ZX279133 / ZX279132 Linux `7.4-rc6` 平台架构（`target/linux/zte/` & `package/zte/`）
- **全部 90 个内核补丁零 Fuzz 升级至 Linux `7.4-rc6`**：完整适配时钟、复位、引脚复用、PVT 芯片温感、`zxboot-ubi`/`nand-ubi`/Syzygy 双 UBI 打包（修复多机型独立 rootfs 下 `ubinize-image.sh` 路径解析）、双口 USB 与 ZX279201 万兆伴随交换芯片。
- **NPPT NPU、BTTL 加解密、Wi-Fi 6 WOE 与 Wi-Fi 7**：
  - 原生 XG-PON / XGS-PON / GPON / 10G-EPON 协议栈与多 BOSA 自动校准（`zte-pond` + `luci-app-zte-pon`）。
  - **NPPT NPU 全栈硬件卸载**：L2/L3/VLAN/PPPoE/NAT44/NAT66/4in6/WireGuard/IPsec/GRE/VXLAN 硬件加速、`kmod-npu-tun` 64 帧批处理 XDP TUN 卸载、统一智能 SQM v5 + 32 MiB SE-DDR（`luci-app-zte-sqm`）、零轮询 NPU L7 行为审计（`luci-app-zte-audit`）与专用 IPTV（`luci-app-zte-iptv`）。
  - **BTTL SEC/TRNG**：24 种硬件密码学算法 + `/dev/crypto` + kTLS 加速。
  - **Wi-Fi 6 WOE / Wi-Fi 7 / FTTR**：`MT7916` Wi-Fi 6 WOE 0-CPU 卸载（`mt76`）、`QCN9224` Wi-Fi 7（`ath12k` 双 MAC，`zte_g7715v5`）、`zte-fttrd` 下联 FTTR OLT（`luci-app-zte-fttr`）与 ZTE Mesh（`luci-app-zte-mesh`）。

### 2.4 三平台共享核心能力
- **OpenONU 定制毛玻璃主题（`luci-theme-openonu`）与首页 4 曲线实时遥测看板**：
  - 刷机首次启动默认启用（简体中文 + HTTPS），具备弹出式磨砂选项卡模块管理、`Ctrl / ⌘ + K` 全局搜索与亮/暗双模切换；彻底修复弹窗下拉框截断与向上展开高度塌陷、多列表格右侧越界错位、暗黑模式 `zonebadge` 对比度及 `Save & Apply` 分体按钮宽度问题。
  - **首页实时遥测看板（`05_openonu_telemetry.js` + `luci.openonu`）**：内置零闪存损耗 `rpcd/ucode` 内存 4 分钟环形采样（`120 × 2s`），在 LuCI 首页顶部直出 **4 张 HiDPI 平滑渐变曲线图**（**实时网速 RX/TX** 支持接口切换与 `MB/s`/`Mbps` 切换、**CPU 温度历史**、**CPU 频率历史**、**内存占用历史**）及实时 CPU 占用与活动连接数进度条，支持鼠标/触控十字准星历史回溯。
- **全平台默认最大连接数 `65536`**：通过 `/etc/sysctl.d/11-nf-conntrack.conf` 统一默认设置 `net.netfilter.nf_conntrack_max=65536`（支持在 `/etc/sysctl.conf` 覆盖）。
- **FullCone NAT、DAE `v2.1.3`（Airoha & ZTE）、USB 3.0 + Samba 4、WireGuard & Tailscale**：开箱即用。

---

## 3. 刷机与快速配置指南

### 3.1 Airoha AN7581 / AN7583 刷机步骤（UBI 布局）
1. **备份校准与身份分区**：务必先备份 `bosa`、`ri`、`factory` 或 `reservearea`。
2. **刷入 UBI 版 U-Boot**：如 XG-040G-MD / MF 可刷入配套 Web 恢复版 U-Boot（`http://192.168.0.1`，支持 TF-A BL31 1.4 GHz OPP）。
3. **刷入 OpenONU 固件**：核对 `SHA256SUMS.txt` 后上传对应 `openonu-*-squashfs-sysupgrade.itb`，重启访问 **`https://192.168.1.1`**。

### 3.2 Realtek RTL9617C 刷机步骤（FIT `.itb`）
1. **备份原厂分区并核对机型**：执行 `cat /tmp/sysinfo/board_name` 确认精确型号。
2. **重要避坑提示**：
   - 从 ImmortalWrt（`opkg`）迁移至 OpenONU（`apk`）时，**切勿保留配置**（务必使用 `sysupgrade -n` 或在网页取消勾选“保留配置”）。
   - 进入 U-Boot Web 恢复页面（`http://192.168.0.1`）时，**网线务必插在千兆 LAN 口**（U-Boot 阶段 2.5G 网口未初始化）。
3. **校验与升级**：
   ~~~sh
   sysupgrade -T openonu-*-rtl9617c-generic-<机型>-squashfs-sysupgrade.itb
   sysupgrade -n openonu-*-rtl9617c-generic-<机型>-squashfs-sysupgrade.itb
   ~~~

### 3.3 ZTE 中兴 ZX279133 / ZX279132 刷机步骤（`.bin` & `.itb`）
1. **备份原厂分区**：刷机前务必备份 `parameter tags`、`wlan`（无线校准）与 `usercfg`。
2. **特定机型前提**：
   - **`zte_g7615`（ZX279132）**：刷入 `*-squashfs-sysupgrade.bin` 前需先安装 **Syzygy 双 UBI U-Boot**。
   - **`zte_f7615mv3`**：第一阶段**仅提供 `*-initramfs.itb` 内存引导镜像**，暂不写入闪存。
3. **首次引导与升级**：首次刷机建议先通过 U-Boot TFTP 加载 `*-initramfs.itb` 验证硬件正常后，再刷写正式固件：
   ~~~sh
   sysupgrade -T openonu-*-zte-zx279133-<机型>-squashfs-sysupgrade.bin
   sysupgrade -n openonu-*-zte-zx279133-<机型>-squashfs-sysupgrade.bin
   ~~~

### 3.4 常用功能速查
- **Airoha 1.4 GHz 超频（默认 1.2 GHz，需配套 BL31）**：`uci set cpufreq.settings.boost='1' && uci commit cpufreq && /etc/init.d/cpufreq restart`。
- **Samba 4 共享（兼容 Win11 24H2+）**：挂载硬盘后执行 `smbpasswd -a root`，在「服务 → 网络共享」添加目录并通过 `\\192.168.1.1` 访问。
- **Tailscale / WireGuard / DAE**：WireGuard 直接在 LuCI 接口页扫码导入；Tailscale 执行 `/etc/init.d/tailscale enable && /etc/init.d/tailscale start && tailscale up --advertise-routes=192.168.1.0/24 --accept-routes`；Airoha/ZTE 开启 DAE 时请将 `100.64.0.0/10`、WireGuard 网段及 UDP `41641`/`51820` 设为 `direct`。

---

## 4. 编译指南

### 4.1 云端自动编译（GitHub Actions）
仓库 **Actions** 页面提供三套独立并行工作流，均可一键触发并自动生成 `SHA256SUMS.txt` 发布至 **Releases**：
- **Airoha AN7581 & AN7583（16 机型）**：**`Build OpenONU AN7581 & AN7583 Firmware (Linux 7.4 UBI .itb)`**（[`.github/workflows/build-firmware.yml`](.github/workflows/build-firmware.yml)）
- **Realtek RTL9617C（10 机型）**：**`Build OpenONU RTL9617C Fleet (Linux 7.4 FIT .itb)`**（[`.github/workflows/build-rtl9617c.yml`](.github/workflows/build-rtl9617c.yml)）
- **ZTE 中兴（15 机型）**：**`Build OpenONU ZTE PON ONU Fleet (Linux 7.4)`**（[`.github/workflows/build-zte.yml`](.github/workflows/build-zte.yml)）

### 4.2 本地手动编译（Ubuntu 24.04 LTS）
~~~bash
# 1. 安装宿主机编译依赖
sudo apt-get update && sudo apt-get install -y \
  build-essential clang llvm lld dwarves flex bison g++ gawk gettext git \
  libncurses-dev libssl-dev libelf-dev libdw-dev libzstd-dev zlib1g-dev \
  python3-dev python3-setuptools python3-pyelftools swig rsync unzip \
  wget curl file time xsltproc zstd xz-utils cmake ninja-build pkg-config \
  cpio bc kmod libgnutls28-dev uuid-dev device-tree-compiler u-boot-tools

# 2. 更新、打补丁并安装 feeds（须在 update -i 与 install -a 之前运行 patch-feeds.py）
./scripts/feeds update -a
python3 scripts/patch-feeds.py --strict
./scripts/feeds update -i
./scripts/feeds install -a

# 3a. Airoha AN7581/AN7583 — Linux 7.4-rc6（去掉 kernel-7.4.config 可编译 Linux 6.18.66 LTS）
cat configs/xg040gmd.config configs/common.config configs/kernel-7.4.config > .config

# 3b. Realtek RTL9617C — Linux 7.4-rc6（以友华 PT1570-H10-CT 2.5G 为例）
{
  echo "CONFIG_TARGET_rtl9617c=y"
  echo "CONFIG_TARGET_rtl9617c_generic=y"
  echo "CONFIG_TARGET_rtl9617c_generic_DEVICE_youhua_pt1570_h10_ct_2p5g=y"
  cat configs/rtl9617c.config
} > .config

# 3c. ZTE 中兴 ZX279133 / ZX279132 — Linux 7.4-rc6（以中兴 G7715V5 Wi-Fi 7 为例）
{
  echo "CONFIG_TARGET_zte=y"
  echo "CONFIG_TARGET_zte_zx279133=y"
  echo "CONFIG_TARGET_zte_zx279133_DEVICE_zte_g7715v5=y"
  cat configs/zte.config
} > .config

# 4. 生成配置并编译
make defconfig
make download -j8
make -j"$(nproc)"
~~~

---

## 5. 致谢与开源协议

- 基于 [OpenWrt](https://openwrt.org/)、Linux Kernel 及 [`OpenWRT-fanboy/OpenW1700k`](https://github.com/OpenWRT-fanboy/OpenW1700k) 构建。
- **Airoha AN7581 / AN7583** PON 协议栈与板级支持源自 [`pbs05/ponwrt`](https://github.com/pbs05/ponwrt) 及 [`Li-tian-suo/ponwrt-hg5380a`](https://github.com/Li-tian-suo/ponwrt-hg5380a)；SkyHigh SPI-NAND 伪位反转修复源自 OpenWrt PR `#24847`（VitaliySochniy & Mikhail Zhilkin）及 SkyHigh AN `002-23239`。
- **Realtek RTL9617C（Taurus）** 平台驱动、设备树、PE/WFO/FXS/FTTR 软件包与修复补丁移植自 [`lyq1996/rtl9617c-openwrt`](https://github.com/lyq1996/rtl9617c-openwrt)、[`crysister/rtl9617c-immortalwrt`](https://github.com/crysister/rtl9617c-immortalwrt)、[`crysister/rtl9617c-packages`](https://github.com/crysister/rtl9617c-packages)、[`crysister/rtl9617c-toys`](https://github.com/crysister/rtl9617c-toys) 及 [`LazuliKao/openwrt-fttr`](https://github.com/LazuliKao/openwrt-fttr)。
- **ZTE 中兴 ZX279133 / ZX279132** 平台驱动、90 个内核补丁、NPPT NPU、BTTL 加解密、PON/SQM/Audit/IPTV/FTTR/Mesh 软件包与 15 款光猫设备树移植自 [`fxfall/ZWRT`](https://github.com/fxfall/ZWRT)。
- 本仓库遵循 **GPL-2.0** 开源协议发布（LuCI 相关组件遵循 **Apache-2.0** 协议），详见 [`LICENSE`](LICENSE)。
