define Build/an7583-preloader
  $(STAGING_DIR_HOST)/bin/fiptool create \
		--tb-fw $(STAGING_DIR_IMAGE)/an7583-bl2.bin \
		$(STAGING_DIR_IMAGE)/an7583_$1-bl2.fip
  cat $(STAGING_DIR_IMAGE)/an7583_$1-bl2.fip >> $@
endef

define Build/an7583-bl31-uboot
  $(STAGING_DIR_HOST)/bin/fiptool create \
		--soc-fw $(STAGING_DIR_IMAGE)/an7583-bl31.lzma \
		--nt-fw $(STAGING_DIR_IMAGE)/an7583_$1-u-boot.lzma \
		$(STAGING_DIR_IMAGE)/an7583_$1-bl31-u-boot.fip
  cat $(STAGING_DIR_IMAGE)/an7583_$1-bl31-u-boot.fip >> $@
endef

define Device/FitImageLzma
  KERNEL_SUFFIX := -uImage.itb
  KERNEL = kernel-bin | lzma | \
	fit lzma $$(KDIR)/image-$$(DEVICE_DTS).dtb
  KERNEL_NAME := Image
endef

define Device/airoha_an7583-evb-multievb
  $(call Device/FitImageLzma)
  DEVICE_VENDOR := Airoha
  DEVICE_MODEL := AN7583 Evaluation Board (Multi-evb)
  DEVICE_PACKAGES := aeonsemi-as21xxx-firmware kmod-leds-pwm \
	kmod-pwm-airoha kmod-input-gpio-keys-polled kmod-phy-airoha-en8811h
  DEVICE_DTS := an7583-evb-multievb
  DEVICE_DTS_OVERLAY := an7583-evb an7583-evb-emmc
  IMAGE/sysupgrade.bin := append-kernel | pad-to 128k | append-rootfs | \
	pad-rootfs | append-metadata
  ARTIFACT/preloader.bin := an7583-preloader rfb
  ARTIFACT/bl31-uboot.fip := an7583-bl31-uboot rfb
  ARTIFACTS := preloader.bin bl31-uboot.fip
endef
TARGET_DEVICES += airoha_an7583-evb-multievb

define Device/nokia_xg-040g-mf-common
  $(call Device/FitImageLzma)
  DEVICE_VENDOR := Nokia
  DEVICE_MODEL := XG-040G-MF
  BLOCKSIZE := 128k
  PAGESIZE := 2048
  UBINIZE_OPTS := -E 5
  DEVICE_PACKAGES := kmod-phy-airoha-en8811h \
	kmod-regulator-userspace-consumer kmod-usb-ledtrig-usbport kmod-usb3 \
	kmod-airoha-en7572 kmod-airoha-xpon airoha-ponctl airoha-pond \
	$(AIROHA_USB_STORAGE_PACKAGES)
endef

define Device/nokia_xg-040g-mf
  $(call Device/nokia_xg-040g-mf-common)
  DEVICE_DTS := an7583-nokia_xg-040g-mf
  DEVICE_DTS_CONFIG := config@1
  IMAGE_SIZE := 131968k
  KERNEL_SIZE := 8192k
  IMAGES += factory-kernel.bin factory-rootfs.bin
  IMAGE/factory-kernel.bin := append-kernel
  IMAGE/factory-rootfs.bin := append-ubi | check-size
  IMAGE/sysupgrade.bin := sysupgrade-tar | append-metadata
endef
TARGET_DEVICES += nokia_xg-040g-mf

define Device/nokia_xg-040g-mf-ubi
  $(call Device/nokia_xg-040g-mf-common)
  DEVICE_VARIANT := (UBI)
  DEVICE_DTS := an7583-nokia_xg-040g-mf-ubi
  UBOOTENV_IN_UBI := 1
  KERNEL_IN_UBI := 1
  KERNEL := kernel-bin | gzip
  KERNEL_INITRAMFS := kernel-bin | lzma | \
	fit lzma $$(KDIR)/image-$$(firstword $$(DEVICE_DTS)).dtb with-initrd | pad-to 128k
  KERNEL_INITRAMFS_SUFFIX := -recovery.itb
  IMAGES := sysupgrade.itb
  IMAGE/sysupgrade.itb := append-kernel | \
	fit gzip $$(KDIR)/image-$$(firstword $$(DEVICE_DTS)).dtb external-static-with-rootfs | \
	append-metadata
  DEVICE_PACKAGES += fitblk
  ARTIFACT/bl31-uboot.fip := an7583-bl31-uboot nokia_xg-040g-mf
  ARTIFACT/preloader.bin := an7583-preloader nokia_xg-040g-mf
  ARTIFACTS := bl31-uboot.fip preloader.bin
endef
TARGET_DEVICES += nokia_xg-040g-mf-ubi

define Device/fiberhome_hg5580a-ubi
	SUPPORTED_DEVICES := fiberhome,hg5580a-ubi fiberhome,hg5380a-ubi
	$(call Device/FitImageLzma)
	DEVICE_VENDOR := FiberHome
	DEVICE_MODEL := HG5580A
	DEVICE_VARIANT := (UBI)
	DEVICE_DTS := an7583-fiberhome-hg5580a-ubi
	# The platform default (0x80200000, from image/Makefile's loadaddr-y) lands
	# inside the NPU reserved windows declared in an7583.dtsi: those start at
	# 0x84000000, and a 28 MiB lzma payload from 0x80200000 expands past that
	# boundary, so lmb rejects the load with
	#   Unable to allocate memory 0x80200000 for loading OS
	# 0x88000000 is clear of them (NPU ends 0x86e00000) and below U-Boot.
	KERNEL_LOADADDR := 0x88000000
	BLOCKSIZE := 128k
	PAGESIZE := 2048
	UBOOTENV_IN_UBI := 1
	KERNEL_IN_UBI := 1
	KERNEL := kernel-bin | gzip
	KERNEL_INITRAMFS := kernel-bin | lzma | \
		fit lzma $$(KDIR)/image-$$(firstword $$(DEVICE_DTS)).dtb with-initrd | pad-to 128k
	KERNEL_INITRAMFS_SUFFIX := -recovery.itb
	IMAGES := sysupgrade.itb
	IMAGE/sysupgrade.itb := append-kernel | \
		fit gzip $$(KDIR)/image-$$(firstword $$(DEVICE_DTS)).dtb external-static-with-rootfs | \
		append-metadata
	# fitblk 让内核从 UBI 卷 fit 里读 rootfs（cmdline 有 ubi.block=0,fit）。
	#
	# luci-app-pon 提供 PON 的管理页面（status/config/diagnostics/hardware
	# 四个视图 + airoha-pon-data 后端），数据来源就是 airoha-ponctl。
	# 不加这个包，LuCI 里没有 PON 菜单，/usr/lib/lua/luci/controller/
	# 会是空的，只能用串口敲 ponctl。
	#
	#
	# fw4 会同时渲染 inet 和 bridge 两个 flowtable，bridge 那个的链上是
	#
	#     meta l4proto { tcp, udp } flow offload @fb;
	#
	# 而 nft_flow_offload_init() 末行是
	#
	#     return nf_ct_netns_get(ctx->net, ctx->family);
	#
	# 走 NFPROTO_BRIDGE 分支时进入 nf_ct_netns_do_get()：
	#
	#     case NFPROTO_BRIDGE:
	#             if (!nf_ct_bridge_info) {
	#                     if (!retry) { err = -EPROTO; goto out_unlock; }
	#                     request_module("nf_conntrack_bridge");
	#                     ...
	#
	# nf_ct_bridge_info 由 nf_conntrack_bridge.ko 注册，而这个 .ko 只在
	# CONFIG_NF_CONNTRACK_BRIDGE 下编译。缺它时 request_module 必然失败，
	# 规则加载返回 -EPROTO，nft 打印成
	#
	#     Error: Could not process rule: Protocol error
	#             meta l4proto { tcp, udp } flow offload @fb;
	#     The rendered ruleset contains errors, not doing firewall restart.
	#
	# 于是 fw4 拒绝整个规则集 —— 后果不是"offload 没了"，而是任何防火墙
	# 改动都无法生效，且失败是静默的。
	#
	# 实测（2026-11-11，本板）：加这个包之前 fw4 check 必失败；加上之后
	# fw4 check 通过，两个 flowtable（bridge fb / inet ft）都带 flags offload
	# 建起来，规则 flow add @fb / flow add @ft 正常下发。
	DEVICE_PACKAGES := kmod-phy-motorcomm \
		kmod-airoha-paged-bosa kmod-airoha-en7572 kmod-airoha-xpon \
		airoha-ponctl airoha-pond fitblk luci-app-pon
endef
TARGET_DEVICES += fiberhome_hg5580a-ubi

define Device/vsol_an7583-common
  DEVICE_VENDOR := VSOL
  DEVICE_DTS_CONFIG := config@1
  DEVICE_PACKAGES := fitblk kmod-airoha-en7572 kmod-airoha-xpon \
	airoha-ponctl airoha-pond luci-app-pon
  KERNEL_SUFFIX := -kernel.bin
  KERNEL := kernel-bin | lzma
  KERNEL_NAME := Image
  KERNEL_INITRAMFS = kernel-bin | lzma | fit lzma $$(KDIR)/image-$$(DEVICE_DTS).dtb with-initrd
  KERNEL_INITRAMFS_SUFFIX := -uImage.itb
  BLOCKSIZE := 128k
  PAGESIZE := 2048
  IMAGE_SIZE := 32768k
  IMAGE/sysupgrade.bin = append-kernel | fit lzma $$(KDIR)/image-$$(DEVICE_DTS).dtb \
	external-static-with-rootfs | airoha-image-tclinux an7583 an7583_vsol | check-size | append-metadata
  ARTIFACT/tcboot.bin := airoha-image-tcboot an7583 an7583_vsol | check-size 512k
  ARTIFACT/tclinux.bin := append-image squashfs-sysupgrade.bin
  ARTIFACTS := tcboot.bin tclinux.bin
endef

define Device/vsol_v2902a-s
  $(call Device/vsol_an7583-common)
  DEVICE_MODEL := V2902A-S
  DEVICE_DTS := an7583-vsol-v2902a-s
  DEVICE_PACKAGES += kmod-sfp
endef
TARGET_DEVICES += vsol_v2902a-s
