include $(TOPDIR)/rules.mk

LUCI_NAME:=luci-app-honk
PKG_VERSION:=1.0.0
PKG_RELEASE:=1
PKG_LICENSE:=GPL-3.0-or-later

LUCI_TITLE:=LuCI support for honk
LUCI_DEPENDS:=+luci-lib-daeuniverse +honk
LUCI_PKGARCH:=all

include $(TOPDIR)/feeds/luci/luci.mk

# call BuildPackage - OpenWrt buildroot signature
