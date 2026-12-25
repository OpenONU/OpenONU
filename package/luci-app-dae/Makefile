include $(TOPDIR)/rules.mk

LUCI_NAME:=luci-app-dae
PKG_VERSION:=1.0.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-3.0-or-later

LUCI_TITLE:=LuCI support for dae
LUCI_DEPENDS:=+luci-lib-daeuniverse +dae
LUCI_PKGARCH:=all

include $(TOPDIR)/feeds/luci/luci.mk

# call BuildPackage - OpenWrt buildroot signature
