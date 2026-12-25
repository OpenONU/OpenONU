# SPDX-License-Identifier: GPL-2.0-only
#
# ZTE ZXHN F7615TV3 (HW V3.0, vid=142):
#  - ZX279133 (133s, dual Cortex-A53), 512 MiB DDR, 256 MiB SPI-NAND
#    (16 MiB raw FIT kernel @ 0x01700000 + 216 MiB shared dynamic UBI)
#  - 1x 2.5G (ZX279051 / RTL8221B C45 @ MDIO0 PHY1) + 3x 1G + USB
#  - MediaTek MT7916 Wi-Fi 6 DBDC (kmod-mt7915e + zte-wlan-caldata)

define Device/zte_f7615tv3
  $(Device/zte-xgpon-onu-nand-ubi)
  DEVICE_VENDOR := ZTE
  DEVICE_MODEL := ZXHN F7615TV3
  DEVICE_DTS := zx279133-zte-f7615tv3
  KERNEL_SIZE := 16384k
  DEVICE_PACKAGES += \
	kmod-mt7915e \
	kmod-mt7916-firmware \
	wpad-openssl \
	zte-wlan-caldata
  SUPPORTED_DEVICES := zte,f7615tv3 zte,zxhn-f7615tv3
endef
TARGET_DEVICES += zte_f7615tv3
