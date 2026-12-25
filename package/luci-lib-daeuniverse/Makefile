include $(TOPDIR)/rules.mk

LUCI_NAME:=luci-lib-daeuniverse
PKG_VERSION:=1.0.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-3.0-or-later

LUCI_TITLE:=Shared LuCI page for dae and honk
LUCI_DEPENDS:=+luci-base +jshn +flock +coreutils-timeout
LUCI_PKGARCH:=all

include $(TOPDIR)/feeds/luci/luci.mk

# call BuildPackage - OpenWrt buildroot signature
