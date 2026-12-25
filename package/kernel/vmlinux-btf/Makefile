# SPDX-License-Identifier: GPL-2.0-only
#
# Detached kernel BTF (vmlinux) for CO-RE eBPF programs (dae, honk) on
# platforms whose bootloader caps uncompressed kernel Image size (e.g.
# Realtek RTL9617C 16 MiB window) so CONFIG_DEBUG_INFO_BTF cannot be built
# into the kernel image itself.

include $(TOPDIR)/rules.mk

PKG_NAME:=vmlinux-btf
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-only

include $(INCLUDE_DIR)/kernel.mk

PKG_VERSION:=$(if $(LINUX_VERSION),$(LINUX_VERSION),7.4)
PKG_BUILD_DIR:=$(KERNEL_BUILD_DIR)/$(PKG_NAME)-$(PKG_VERSION)

include $(INCLUDE_DIR)/package.mk

define Package/vmlinux-btf
  SECTION:=kernel
  CATEGORY:=Kernel
  TITLE:=Detached kernel BTF (vmlinux) for CO-RE eBPF programs
  URL:=https://github.com/daeuniverse/openwrt-packages
  DEPENDS:=@aarch64 +kmod-sched-bpf
endef

define Package/vmlinux-btf/description
  Detached BTF blob built from the target kernel headers and .config via
  pahole, installed at /usr/lib/debug/boot/vmlinux and
  /usr/lib/debug/boot/vmlinux-<release> so CO-RE eBPF programs (dae, honk)
  work without inflating the uncompressed kernel Image with .BTF.
endef

define Build/Prepare
	rm -rf $(PKG_BUILD_DIR)
	mkdir -p $(PKG_BUILD_DIR)
	$(CP) $(CURDIR)/src/shadow_btf_*.c $(PKG_BUILD_DIR)/
endef

define Build/Compile
	set -eu; \
	KDIR="$(LINUX_DIR)"; \
	CC="$(KERNEL_CROSS)gcc"; \
	LD="$(KERNEL_CROSS)ld"; \
	OBJCOPY="$(KERNEL_CROSS)objcopy"; \
	READELF="$(KERNEL_CROSS)readelf"; \
	PAHOLE="$$(command -v pahole || true)"; \
	[ -n "$$PAHOLE" ] || { echo "vmlinux-btf: host pahole (dwarves) not found in PATH" >&2; exit 1; }; \
	EXTRA_INC=""; \
	for hdr in "$$KDIR/include/linux/compiler-version.h" "$$KDIR/include/linux/compiler_types.h"; do \
		[ -f "$$hdr" ] && EXTRA_INC="$$EXTRA_INC -include $$hdr"; \
	done; \
	BTF_CFLAGS="-nostdinc -isystem $$($$CC -print-file-name=include) -D__KERNEL__ \
		-include $$KDIR/include/linux/kconfig.h $$EXTRA_INC \
		-I$$KDIR/arch/$(LINUX_KARCH)/include \
		-I$$KDIR/arch/$(LINUX_KARCH)/include/generated \
		-I$$KDIR/include \
		-I$$KDIR/include/generated \
		-I$$KDIR/arch/$(LINUX_KARCH)/include/uapi \
		-I$$KDIR/arch/$(LINUX_KARCH)/include/generated/uapi \
		-I$$KDIR/include/uapi \
		-I$$KDIR/include/generated/uapi \
		-I$$KDIR \
		-std=gnu11 -funsigned-char -fshort-wchar -fno-common -fno-PIE \
		-O2 -g -gdwarf-4 -fno-eliminate-unused-debug-types \
		-Wno-error -Wno-unused-function -Wno-unused-variable"; \
	$$CC $$BTF_CFLAGS -c "$(PKG_BUILD_DIR)/shadow_btf_core.c" -o "$(PKG_BUILD_DIR)/shadow_btf_core.o"; \
	OBJS="$(PKG_BUILD_DIR)/shadow_btf_core.o"; \
	for unit in modules private; do \
		if $$CC $$BTF_CFLAGS -c "$(PKG_BUILD_DIR)/shadow_btf_$$unit.c" -o "$(PKG_BUILD_DIR)/shadow_btf_$$unit.o" 2>"$(PKG_BUILD_DIR)/shadow_btf_$$unit.err"; then \
			OBJS="$$OBJS $(PKG_BUILD_DIR)/shadow_btf_$$unit.o"; \
		else \
			echo "vmlinux-btf: optional shadow_btf_$$unit.c skipped (non-fatal)"; \
			head -n 10 "$(PKG_BUILD_DIR)/shadow_btf_$$unit.err" || true; \
			rm -f "$(PKG_BUILD_DIR)/shadow_btf_$$unit.o"; \
		fi; \
	done; \
	$$LD -r -o "$(PKG_BUILD_DIR)/shadow_btf.o" $$OBJS; \
	$$READELF -S "$(PKG_BUILD_DIR)/shadow_btf.o" | grep -q '\.debug_info'; \
	if $$PAHOLE --help 2>&1 | grep -q -- '--btf_encode_detached'; then \
		$$PAHOLE --btf_encode_detached="$(PKG_BUILD_DIR)/vmlinux" "$(PKG_BUILD_DIR)/shadow_btf.o"; \
	else \
		$$PAHOLE -J "$(PKG_BUILD_DIR)/shadow_btf.o"; \
		$$OBJCOPY --dump-section .BTF="$(PKG_BUILD_DIR)/vmlinux" "$(PKG_BUILD_DIR)/shadow_btf.o"; \
	fi; \
	test -s "$(PKG_BUILD_DIR)/vmlinux"; \
	MAGIC="$$(od -An -tx1 -N2 "$(PKG_BUILD_DIR)/vmlinux" | tr -d ' \n')"; \
	[ "$$MAGIC" = "9feb" ] || { echo "vmlinux-btf: bad BTF magic '$$MAGIC'" >&2; exit 1; }
endef

define Package/vmlinux-btf/install
	$(INSTALL_DIR) $(1)/usr/lib/debug/boot
	$(INSTALL_DATA) $(PKG_BUILD_DIR)/vmlinux $(1)/usr/lib/debug/boot/vmlinux
	KREL="$$(cat $(LINUX_DIR)/include/config/kernel.release 2>/dev/null || echo $(LINUX_VERSION))"; \
	$(LN) vmlinux "$(1)/usr/lib/debug/boot/vmlinux-$$KREL"
	$(INSTALL_DIR) $(1)/usr/share/vmlinux-btf
	printf '%s\n' "$(PKG_VERSION)" > $(1)/usr/share/vmlinux-btf/version
endef

$(eval $(call BuildPackage,vmlinux-btf))
