# SPDX-License-Identifier: GPL-2.0-only
#
# Copyright (C) 2023-2026 ImmortalWrt.org / an7581

include $(TOPDIR)/rules.mk

PKG_NAME:=dae
PKG_VERSION:=2.1.3
PKG_RELEASE:=1

PKG_SOURCE:=$(PKG_NAME)-$(PKG_VERSION)-full-src.tar.xz
PKG_SOURCE_URL:=https://github.com/daeuniverse/dae/releases/download/v$(PKG_VERSION)/dae-full-src.tar.xz?
PKG_HASH:=36c5ec1c05c229cf5735d1368eec4940890f830e5b757b046140c7bc9abd077c

PKG_LICENSE:=AGPL-3.0-only
PKG_LICENSE_FILES:=LICENSE
PKG_MAINTAINER:=an7581 <an7581@hotmail.com>

PKG_BUILD_DEPENDS:=golang/host
PKG_BUILD_PARALLEL:=1
PKG_BUILD_FLAGS:=no-mips16

GO_PKG:=github.com/daeuniverse/dae
GO_PKG_EXCLUDES:=control/kern/tests
GO_PKG_LDFLAGS_X:= \
	$(GO_PKG)/cmd.Version=$(PKG_VERSION) \
	$(GO_PKG)/common/consts.MaxMatchSetLen_=1024
GO_PKG_TAGS:=trace

include $(INCLUDE_DIR)/package.mk
include $(INCLUDE_DIR)/bpf.mk
include $(TOPDIR)/feeds/packages/lang/golang/golang-package.mk

define Build/Prepare
	rm -rf $(PKG_BUILD_DIR)
	mkdir -p $(PKG_BUILD_DIR)
	xzcat $(DL_DIR)/$(PKG_SOURCE) | $(HOST_TAR) -C $(PKG_BUILD_DIR) $(TAR_OPTIONS)
	$(Build/Patch)
endef

define Package/dae/Default
  SECTION:=net
  CATEGORY:=Network
  SUBMENU:=Web Servers/Proxies
  URL:=https://github.com/daeuniverse/dae
endef

define Package/dae
  $(call Package/dae/Default)
  TITLE:=A lightweight and high-performance eBPF transparent proxy (v$(PKG_VERSION))
  # Requires KERNEL_DEBUG_INFO_BTF and KERNEL_BPF_EVENTS
  DEPENDS:=$(GO_ARCH_DEPENDS) $(BPF_DEPENDS) \
    +ca-bundle +kmod-sched-core +kmod-sched-bpf +kmod-xdp-sockets-diag \
    +kmod-veth
endef

define Package/dae-geoip
  $(call Package/dae/Default)
  TITLE:=geoip database symlink for dae
  DEPENDS:=+dae +v2ray-geoip
  PKGARCH:=all
endef

define Package/dae-geosite
  $(call Package/dae/Default)
  TITLE:=geosite database symlink for dae
  DEPENDS:=+dae +v2ray-geosite
  PKGARCH:=all
endef

define Package/dae/description
  dae (大鹅) is a lightweight, high-performance transparent proxy running
  traffic splitting and forwarding in the Linux kernel via eBPF. Direct
  traffic bypasses userspace completely for minimal overhead on wired
  2.5G / 10G-PON gateways.
endef

define Package/dae/conffiles
/etc/dae/config.dae
/etc/config/dae
endef

define Package/dae/preinst
#!/bin/sh
[ -z "$${IPKG_INSTROOT}" ] || exit 0
enabled="$$(uci -q get dae.config.enabled)"
[ -z "$$enabled" ] || echo "$$enabled" > /tmp/dae-autostart
exit 0
endef

define Package/dae/postinst
#!/bin/sh
[ -z "$${IPKG_INSTROOT}" ] || exit 0
case "$$(uci -q get dae.config.enabled)" in
1|on|true|yes|enabled) /etc/init.d/dae restart ;;
esac
exit 0
endef

DAE_CFLAGS:=-O2 -Wall -Werror -DMAX_MATCH_SET_LEN=1024

DAE_GOEXPERIMENT:=newinliner,simd,heapminimum512kib,randomizedheapbase64

define Build/Compile
	( \
		cd $(PKG_BUILD_DIR) && \
		export \
			$(GO_BIN_PATH) \
			$(GO_GENERAL_BUILD_CONFIG_VARS) \
			$(GO_PKG_BUILD_CONFIG_VARS) \
			$(GO_PKG_BUILD_VARS) && \
		export \
			CGO_ENABLED=0 \
			GOMODCACHE="$(PKG_BUILD_DIR)/go-mod" \
			GOEXPERIMENT="$(DAE_GOEXPERIMENT)" \
			BPF_CLANG="$(CLANG)" \
			BPF_STRIP_FLAG="-strip=$(LLVM_STRIP)" \
			BPF_CFLAGS="$(DAE_CFLAGS)" \
			BPF_TARGET="bpfel" \
			BPF_TRACE_TARGET="$(GO_ARCH)" && \
		{ [ -d "$(PKG_BUILD_DIR)/go-mod" ] || export GOMODCACHE="$(GO_MOD_CACHE_DIR)"; } && \
		unset GOOS GOARCH GOARM GOARM64 GOAMD64 && \
		go generate -x ./common/consts/ebpf.go && \
		go generate -x ./control/control.go && \
		go generate -x -tags="$(GO_PKG_TAGS)" ./trace/trace.go && \
		ls -la control/*bpf*.go trace/*bpf*.go && \
		export $(GO_PKG_VARS) && \
		export \
			CGO_ENABLED=0 \
			GOEXPERIMENT="$(DAE_GOEXPERIMENT)" \
			GOMODCACHE="$(PKG_BUILD_DIR)/go-mod" && \
		{ [ -d "$(PKG_BUILD_DIR)/go-mod" ] || export GOMODCACHE="$(GO_MOD_CACHE_DIR)"; } && \
		mkdir -p $(GO_PKG_BUILD_BIN_DIR) && \
		go build -v -trimpath -tags="$(GO_PKG_TAGS)" \
			-ldflags "-s -w -X $(GO_PKG)/cmd.Version=$(PKG_VERSION) -X $(GO_PKG)/common/consts.MaxMatchSetLen_=1024" \
			-o $(GO_PKG_BUILD_BIN_DIR)/dae . \
		$(if $(filter arm64,$(GO_ARCH)),&& readelf -h $(GO_PKG_BUILD_BIN_DIR)/dae | grep -q 'AArch64') \
	)
endef

define Package/dae/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) $(GO_PKG_BUILD_BIN_DIR)/dae $(1)/usr/bin/dae

	$(INSTALL_DIR) $(1)/etc/dae
	$(INSTALL_CONF) $(PKG_BUILD_DIR)/example.dae $(1)/etc/dae/config.dae
	$(INSTALL_DATA) $(PKG_BUILD_DIR)/example.dae $(1)/etc/dae/example.dae
	$(INSTALL_DATA) $(CURDIR)/files/config.dae.example $(1)/etc/dae/config.dae.example

	$(INSTALL_DIR) $(1)/etc/config
	$(INSTALL_CONF) $(CURDIR)/files/dae.config $(1)/etc/config/dae

	$(INSTALL_DIR) $(1)/etc/init.d
	$(INSTALL_BIN) $(CURDIR)/files/dae.init $(1)/etc/init.d/dae

	$(INSTALL_DIR) $(1)/etc/uci-defaults
	$(INSTALL_BIN) $(CURDIR)/files/dae.uci-defaults $(1)/etc/uci-defaults/90-dae-autostart
endef

define Package/dae-geoip/install
	$(INSTALL_DIR) $(1)/usr/share/dae
	$(LN) ../v2ray/geoip.dat $(1)/usr/share/dae/geoip.dat
endef

define Package/dae-geosite/install
	$(INSTALL_DIR) $(1)/usr/share/dae
	$(LN) ../v2ray/geosite.dat $(1)/usr/share/dae/geosite.dat
endef

$(eval $(call GoBinPackage,dae))
$(eval $(call BuildPackage,dae))
$(eval $(call BuildPackage,dae-geoip))
$(eval $(call BuildPackage,dae-geosite))
