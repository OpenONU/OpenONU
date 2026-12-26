#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Idempotent post-feeds patcher for XG-040G-MD / XG-040G-MF OpenWrt builds.

Applies community and interoperability fixes to feeds after
`./scripts/feeds update -a && ./scripts/feeds install -a`:
  1. luci-base: expose `fullcone` feature flag when nft_fullcone is loaded/installed.
  2. luci-app-firewall: add FullCone NAT (IPv4) & FullCone NAT6 toggles + zh_Hans PO.
  3. luci-app-upnp: fix nftables counter regex in luci.upnp rule listing.
  4. luci-mod-system: wait for uhttpd offline before sysupgrade reconnect (plus ACL).
  5. packages/utils/ttyd: fix immediate exit under libwebsockets 5.1.0 (openwrt/packages#31418).
  6. packages/lang/rust: build only AArch64;X86 LLVM targets on aarch64 builds (cuts host rustc time ~75%).
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def patch_file(
    path: Path,
    marker: str,
    old: str,
    new: str,
    desc: str,
    strict: bool,
) -> bool:
    if not path.is_file():
        msg = f"[WARN] missing feed file for {desc}: {path}"
        if strict:
            raise FileNotFoundError(msg)
        print(msg)
        return False

    text = path.read_text(encoding="utf-8")
    if marker in text:
        print(f"[SKIP] already patched: {desc} ({path})")
        return False

    count = text.count(old)
    if count != 1:
        msg = f"[FAIL] {desc}: expected 1 anchor match in {path}, found {count}"
        if strict:
            raise RuntimeError(msg)
        print(msg, file=sys.stderr)
        return False

    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"[OK]   patched: {desc} ({path})")
    return True


def append_po_entries(path: Path, entries: list[tuple[str, str]], desc: str) -> bool:
    if not path.is_file():
        print(f"[WARN] missing PO file for {desc}: {path}")
        return False
    text = path.read_text(encoding="utf-8")
    added = []
    for msgid, msgstr in entries:
        needle = f'msgid "{msgid}"'
        if needle not in text:
            added.append(f'\nmsgid "{msgid}"\nmsgstr "{msgstr}"\n')
    if not added:
        print(f"[SKIP] already patched: {desc} ({path})")
        return False
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text + "".join(added), encoding="utf-8")
    print(f"[OK]   appended {len(added)} entries: {desc} ({path})")
    return True


def write_file_idempotent(path: Path, content: str, desc: str, strict: bool) -> bool:
    if not path.parent.parent.is_dir():
        msg = f"[WARN] missing package directory for {desc}: {path.parent.parent}"
        if strict:
            raise FileNotFoundError(msg)
        print(msg)
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        print(f"[SKIP] already present: {desc} ({path})")
        return False
    path.write_text(content, encoding="utf-8")
    print(f"[OK]   wrote: {desc} ({path})")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="OpenWrt source tree root (default: current directory)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail immediately if any expected feed file or anchor is missing",
    )
    args = parser.parse_args()
    root = Path(args.root).resolve()

    # 1. luci-base: expose fullcone feature flag
    patch_file(
        root / "feeds/luci/modules/luci-base/root/usr/share/rpcd/ucode/luci",
        marker="fullcone:",
        old="offloading: access('/sys/module/xt_FLOWOFFLOAD/refcnt') == true || access('/sys/module/nft_flow_offload/refcnt') == true,",
        new=(
            "offloading: access('/sys/module/xt_FLOWOFFLOAD/refcnt') == true || access('/sys/module/nft_flow_offload/refcnt') == true,\n"
            "\t\t\t\tfullcone:   access('/sys/module/nft_fullcone/refcnt') == true || access('/sys/module/xt_FULLCONENAT/refcnt') == true,"
        ),
        desc="luci-base fullcone feature flag",
        strict=args.strict,
    )

    # 2. luci-app-firewall: FullCone NAT & FullCone NAT6 toggles in zones.js
    zones_js = root / "feeds/luci/applications/luci-app-firewall/htdocs/luci-static/resources/view/firewall/zones.js"
    patch_file(
        zones_js,
        marker="option(form.Flag, 'fullcone'",
        old=(
            "\t\t\to.write = function(section_id, value) {\n"
            "\t\t\t\tuci.set('firewall', section_id, 'flow_offloading', value === '0' ? null : '1');\n"
            "\t\t\t\tuci.set('firewall', section_id, 'flow_offloading_hw', value === '2' ? '1' : null);\n"
            "\t\t\t};\n"
            "\t\t}"
        ),
        new=(
            "\t\t\to.write = function(section_id, value) {\n"
            "\t\t\t\tuci.set('firewall', section_id, 'flow_offloading', value === '0' ? null : '1');\n"
            "\t\t\t\tuci.set('firewall', section_id, 'flow_offloading_hw', value === '2' ? '1' : null);\n"
            "\t\t\t};\n"
            "\t\t}\n"
            "\n"
            "\t\tif (L.hasSystemFeature('fullcone')) {\n"
            "\t\t\tif (!s || s.sectiontype !== 'defaults') {\n"
            "\t\t\t\ts = m.section(form.TypedSection, 'defaults', _('Routing/NAT Offloading'));\n"
            "\t\t\t\ts.anonymous = true;\n"
            "\t\t\t\ts.addremove = false;\n"
            "\t\t\t}\n"
            "\t\t\to = s.option(form.Flag, 'fullcone', _('FullCone NAT'),\n"
            "\t\t\t\t_('Enable RFC 3489 full cone IPv4 NAT on masqueraded zones (UDP P2P / gaming).'));\n"
            "\t\t\to.default = o.disabled;\n"
            "\n"
            "\t\t\to = s.option(form.Flag, 'fullcone6', _('FullCone NAT6'),\n"
            "\t\t\t\t_('Enable full cone IPv6 NAT on NAT6-masqueraded zones (usually unnecessary for native IPv6).'));\n"
            "\t\t\to.default = o.disabled;\n"
            "\t\t}"
        ),
        desc="luci-app-firewall FullCone NAT UI",
        strict=args.strict,
    )

    append_po_entries(
        root / "feeds/luci/applications/luci-app-firewall/po/zh_Hans/firewall.po",
        [
            ("FullCone NAT", "FullCone NAT（全锥形 NAT）"),
            (
                "Enable RFC 3489 full cone IPv4 NAT on masqueraded zones (UDP P2P / gaming).",
                "在启用 IP 动态伪装的区域开启 RFC 3489 全锥形 IPv4 NAT（提升 UDP P2P / 联机游戏连通性）。",
            ),
            ("FullCone NAT6", "FullCone NAT6（IPv6 全锥形 NAT）"),
            (
                "Enable full cone IPv6 NAT on NAT6-masqueraded zones (usually unnecessary for native IPv6).",
                "在启用 NAT6 伪装的区域开启全锥形 IPv6 NAT（原生公网 IPv6 通常无需开启）。",
            ),
        ],
        desc="luci-app-firewall zh_Hans FullCone translations",
    )

    # 3. luci-app-upnp: handle nftables inline counters before `dnat ip to`
    upnp_file = root / "feeds/luci/applications/luci-app-upnp/root/usr/share/rpcd/ucode/luci.upnp"
    if upnp_file.exists() and "counter packets [0-9]+ bytes [0-9]+" in upnp_file.read_text(encoding="utf-8"):
        print(f"[SKIP] upstream already handles nftables counters: {upnp_file}")
    else:
        patch_file(
            upnp_file,
            marker="th dport ([0-9]+).* dnat ip to",
            old="th dport ([0-9]+) dnat ip to ([0-9.]+):([0-9]+)",
            new="th dport ([0-9]+).* dnat ip to ([0-9.]+):([0-9]+)",
            desc="luci-app-upnp nftables counter regex",
            strict=args.strict,
        )

    # 4. luci-mod-system: wait until uhttpd goes down before polling reconnect during sysupgrade
    patch_file(
        root / "feeds/luci/modules/luci-mod-system/htdocs/luci-static/resources/view/system/flash.js",
        marker="waitOfflineThenReconnect",
        old=(
            "\t\t/* Currently the sysupgrade rpc call will not return, hence no promise handling */\n"
            "\t\tfs.exec('/sbin/sysupgrade', args);\n"
            "\n"
            "\t\tif (opts['keep'][0].checked)\n"
            "\t\t\tui.awaitReconnect(window.location.host);\n"
            "\t\telse\n"
            "\t\t\tui.awaitReconnect(window.location.host, '192.168.1.1', 'openwrt.lan');"
        ),
        new=(
            "\t\tconst targets = opts['keep'][0].checked\n"
            "\t\t\t? [ window.location.host ]\n"
            "\t\t\t: [ window.location.host, '192.168.1.1', 'openwrt.lan' ];\n"
            "\t\tconst proto = window.location.protocol.replace(/:$/, '') || 'http';\n"
            "\n"
            "\t\t/* Wait until stage2 stops uhttpd before polling for reboot recovery */\n"
            "\t\tconst waitOfflineThenReconnect = function() {\n"
            "\t\t\tconst checkDown = function() {\n"
            "\t\t\t\treturn ui.pingDevice(proto, window.location.host).then(function() {\n"
            "\t\t\t\t\treturn L.resolveDefault(fs.read('/tmp/sysupgrade.err'), '').then(function(err) {\n"
            "\t\t\t\t\t\tif (err && err.trim()) {\n"
            "\t\t\t\t\t\t\tui.hideModal();\n"
            "\t\t\t\t\t\t\tui.addNotification(null, [\n"
            "\t\t\t\t\t\t\t\tE('p', _('The sysupgrade command failed')),\n"
            "\t\t\t\t\t\t\t\tE('pre', {}, [ err ])\n"
            "\t\t\t\t\t\t\t]);\n"
            "\t\t\t\t\t\t\tbtn.firstChild.data = _('Flash image...');\n"
            "\t\t\t\t\t\t\treturn;\n"
            "\t\t\t\t\t\t}\n"
            "\t\t\t\t\t\twindow.setTimeout(checkDown, 1500);\n"
            "\t\t\t\t\t});\n"
            "\t\t\t\t}, function() {\n"
            "\t\t\t\t\tui.awaitReconnect.apply(ui, targets);\n"
            "\t\t\t\t});\n"
            "\t\t\t};\n"
            "\t\t\twindow.setTimeout(checkDown, 1500);\n"
            "\t\t};\n"
            "\n"
            "\t\tfs.exec('/sbin/sysupgrade', args).then(function(res) {\n"
            "\t\t\tif (res && res.code != 0) {\n"
            "\t\t\t\tui.hideModal();\n"
            "\t\t\t\tui.addNotification(null, [\n"
            "\t\t\t\t\tE('p', _('The sysupgrade command failed with code %d').format(res.code)),\n"
            "\t\t\t\t\tres.stderr ? E('pre', {}, [ res.stderr ]) : ''\n"
            "\t\t\t\t]);\n"
            "\t\t\t\tbtn.firstChild.data = _('Flash image...');\n"
            "\t\t\t\treturn;\n"
            "\t\t\t}\n"
            "\t\t\twaitOfflineThenReconnect();\n"
            "\t\t}, function() {\n"
            "\t\t\tui.awaitReconnect.apply(ui, targets);\n"
            "\t\t});"
        ),
        desc="luci-mod-system flash.js wait-offline-before-reconnect",
        strict=args.strict,
    )

    patch_file(
        root / "feeds/luci/modules/luci-mod-system/root/usr/share/rpcd/acl.d/luci-mod-system.json",
        marker='"/tmp/sysupgrade.err"',
        old='"/sbin/sysupgrade --list-backup": [ "exec" ]',
        new=(
            '"/sbin/sysupgrade --list-backup": [ "exec" ],\n'
            '\t\t\t\t"/tmp/sysupgrade.err": [ "read" ]'
        ),
        desc="luci-mod-system ACL for /tmp/sysupgrade.err",
        strict=args.strict,
    )

    # 5. packages/utils/ttyd: fix exit code 0 right after startup with libwebsockets 5.1.0
    #    (openwrt/packages#31418, tsl0922/ttyd#1589, FreeBSD ports dbd34951bdc1)
    lws_mk = root / "feeds/packages/libs/libwebsockets/Makefile"
    ttyd_mk = root / "feeds/packages/utils/ttyd/Makefile"
    if lws_mk.is_file() and ttyd_mk.is_file():
        lws_text = lws_mk.read_text(encoding="utf-8")
        ttyd_text = ttyd_mk.read_text(encoding="utf-8")
        if "PKG_VERSION:=5." in lws_text and "PKG_VERSION:=1.7.7" in ttyd_text:
            ttyd_patch_dir = root / "feeds/packages/utils/ttyd/patches"
            already_fixed = any(
                "uv_run" in p.read_text(encoding="utf-8", errors="ignore")
                for p in ttyd_patch_dir.glob("*.patch")
            ) if ttyd_patch_dir.is_dir() else False
            if already_fixed:
                print("[SKIP] ttyd already contains libuv loop patch for libwebsockets 5.1")
            else:
                ttyd_patch = (
                    "From: FreeBSD Ports <ports@freebsd.org>\n"
                    "Subject: [PATCH] ttyd: run libuv loop directly for libwebsockets 5.1+\n\n"
                    "libwebsockets 5.1 executes only a single loop turn in lws_service()\n"
                    "when driving a foreign libuv loop, causing ttyd to exit immediately\n"
                    "after printing 'Listening on port' (openwrt/packages#31418, tsl0922/ttyd#1589).\n\n"
                    "--- a/src/server.c\n"
                    "+++ b/src/server.c\n"
                    "@@ -608,7 +608,7 @@ int main(int argc, char **argv) {\n"
                    "     uv_signal_start(&signals[i], signal_cb, sig_nums[i]);\n"
                    "   }\n"
                    " \n"
                    "-  lws_service(context, 0);\n"
                    "+  uv_run(server->loop, UV_RUN_DEFAULT);\n"
                    " \n"
                    "   for (int i = 0; i < sig_count; i++) {\n"
                    "     uv_signal_stop(&signals[i]);\n"
                )
                write_file_idempotent(
                    ttyd_patch_dir / "101-run-libuv-loop-directly-for-lws-5.1.patch",
                    ttyd_patch,
                    "ttyd libwebsockets 5.1 libuv loop fix",
                    strict=args.strict,
                )
        else:
            print("[SKIP] ttyd/libwebsockets version combination does not need lws 5.1 patch")
    elif args.strict:
        raise FileNotFoundError("Missing libwebsockets or ttyd Makefile in feeds/packages")

    # 6. packages/lang/rust: skip compiling 13+ unused LLVM backends (AMDGPU, NVPTX,
    #    RISCV, Mips, PowerPC, WebAssembly, etc.) when targeting aarch64.
    #    Upstream openwrt/packages has since dropped lang/rust in favour of the
    #    core toolchain (CONFIG_RUST_TOOLCHAIN_PREBUILT, used by all OpenONU
    #    configs), so only patch it when the feed still carries it.
    rust_mk = root / "feeds/packages/lang/rust/Makefile"
    if rust_mk.is_file():
        patch_file(
            rust_mk,
            marker="llvm.targets=AArch64;X86",
            old="\t--set=llvm.download-ci-llvm=false \\\n",
            new=(
                "\t--set=llvm.download-ci-llvm=false \\\n"
                "\t$(if $(CONFIG_aarch64),'--set=llvm.targets=AArch64;X86' '--set=llvm.experimental-targets=') \\\n"
            ),
            desc="rust/host restrict LLVM targets to AArch64;X86 on aarch64",
            strict=args.strict,
        )
    else:
        print("[SKIP] feeds/packages/lang/rust removed upstream; core Rust toolchain is used")

    # 7. rtl9617c feed out-of-tree kmods: Linux 7.4 API compatibility
    rtl_feed = root / "feeds/rtl9617c"
    if rtl_feed.is_dir():
        # 7a. rtl9617c-pe.c: hex2bin() and mac_pton() moved to <linux/hex.h> in Linux 7.3+
        patch_file(
            rtl_feed / "rtl9617c-pe-offload/kmod/rtl9617c-pe.c",
            marker="#include <linux/hex.h>",
            old="#include <linux/hrtimer.h>\n",
            new="#include <linux/hex.h>\n#include <linux/hrtimer.h>\n",
            desc="rtl9617c-pe-offload include <linux/hex.h> for Linux 7.4",
            strict=args.strict,
        )

        # 7b. rtl9617c-dpi (dpi_parse.c): Linux 7.4 aes_encrypt() takes struct aes_enckey
        patch_file(
            rtl_feed / "luci-app-rtl9617c-qos-v2/kmod/dpi_parse.c",
            marker="#include <linux/version.h>",
            old="#include <crypto/aes.h>\n",
            new="#include <linux/version.h>\n#include <crypto/aes.h>\n",
            desc="rtl9617c-dpi include <linux/version.h> for Linux 7.4 AES API",
            strict=args.strict,
        )
        patch_file(
            rtl_feed / "luci-app-rtl9617c-qos-v2/kmod/dpi_parse.c",
            marker="struct aes_enckey aes_ctx;",
            old="\tstruct crypto_aes_ctx aes_ctx;\n",
            new=(
                "#if LINUX_VERSION_CODE >= KERNEL_VERSION(7, 0, 0)\n"
                "\tstruct aes_enckey aes_ctx;\n"
                "#else\n"
                "\tstruct crypto_aes_ctx aes_ctx;\n"
                "#endif\n"
            ),
            desc="rtl9617c-dpi use struct aes_enckey on Linux 7.4",
            strict=args.strict,
        )
        patch_file(
            rtl_feed / "luci-app-rtl9617c-qos-v2/kmod/dpi_parse.c",
            marker="aes_prepareenckey(&aes_ctx, hp, 16)",
            old="\tif (aes_expandkey(&aes_ctx, hp, 16) != 0)\n",
            new=(
                "#if LINUX_VERSION_CODE >= KERNEL_VERSION(7, 0, 0)\n"
                "\tif (aes_prepareenckey(&aes_ctx, hp, 16) != 0)\n"
                "#else\n"
                "\tif (aes_expandkey(&aes_ctx, hp, 16) != 0)\n"
                "#endif\n"
            ),
            desc="rtl9617c-dpi use aes_prepareenckey for QUIC HP on Linux 7.4",
            strict=args.strict,
        )
        patch_file(
            rtl_feed / "luci-app-rtl9617c-qos-v2/kmod/dpi_parse.c",
            marker="aes_prepareenckey(&aes_ctx, key, 16)",
            old="\tif (aes_expandkey(&aes_ctx, key, 16) != 0)\n",
            new=(
                "#if LINUX_VERSION_CODE >= KERNEL_VERSION(7, 0, 0)\n"
                "\tif (aes_prepareenckey(&aes_ctx, key, 16) != 0)\n"
                "#else\n"
                "\tif (aes_expandkey(&aes_ctx, key, 16) != 0)\n"
                "#endif\n"
            ),
            desc="rtl9617c-dpi use aes_prepareenckey for QUIC payload on Linux 7.4",
            strict=args.strict,
        )
        patch_file(
            rtl_feed / "luci-app-rtl9617c-qos-v2/kmod/dpi_proc.c",
            marker="#include <linux/hex.h>",
            old="#include <linux/kernel.h>\n",
            new="#include <linux/kernel.h>\n#include <linux/hex.h>\n",
            desc="rtl9617c-dpi include <linux/hex.h> for mac_pton on Linux 7.4",
            strict=args.strict,
        )

        # 7c. openwrt-fttr: use OpenWrt native include/rust-package.mk so it works with
        #     CONFIG_RUST_TOOLCHAIN_PREBUILT=y (feeds/packages rust-values.mk sets @!USE_RUST_TOOLCHAIN)
        fttr_mk = rtl_feed / "openwrt-fttr/fttr/Makefile"
        patch_file(
            fttr_mk,
            marker="include $(INCLUDE_DIR)/rust-package.mk",
            old=(
                "PKG_BUILD_DEPENDS:=rust/host\n"
                "PKG_BUILD_PARALLEL:=1\n"
            ),
            new="PKG_BUILD_PARALLEL:=1\n",
            desc="openwrt-fttr drop legacy rust/host build dep",
            strict=args.strict,
        )
        patch_file(
            fttr_mk,
            marker="include $(INCLUDE_DIR)/rust-package.mk",
            old="include $(TOPDIR)/feeds/packages/lang/rust/rust-package.mk\n",
            new="include $(INCLUDE_DIR)/rust-package.mk\n",
            desc="openwrt-fttr use native include/rust-package.mk",
            strict=args.strict,
        )
        patch_file(
            fttr_mk,
            marker="DEPENDS:=$(RUST_PKG_DEPENDS)",
            old="  DEPENDS:=$(RUST_ARCH_DEPENDS)",
            new="  DEPENDS:=$(RUST_PKG_DEPENDS)",
            desc="openwrt-fttr use RUST_PKG_DEPENDS",
            strict=args.strict,
        )
        patch_file(
            fttr_mk,
            marker="$(CARGO) fetch --locked",
            old="\t$(CARGO_PKG_VARS) cargo fetch --locked \\\n",
            new="\t$(CARGO_PKG_VARS) $(CARGO) fetch --locked \\\n",
            desc="openwrt-fttr use OpenWrt $(CARGO) for cargo fetch",
            strict=args.strict,
        )

        # 7d. rtl9617c-pon-control: wire into OpenWrt native rust-values.mk so cargo uses
        #     the prebuilt toolchain + libstd-rust target sysroot reliably
        pon_mk = rtl_feed / "rtl9617c-pon-control/Makefile"
        patch_file(
            pon_mk,
            marker="include $(INCLUDE_DIR)/rust-values.mk",
            old="include $(INCLUDE_DIR)/package.mk\n",
            new=(
                "include $(INCLUDE_DIR)/package.mk\n"
                "include $(INCLUDE_DIR)/rust-values.mk\n"
                "PKG_BUILD_DEPENDS += $(RUST_PKG_BUILD_DEPENDS)\n"
            ),
            desc="rtl9617c-pon-control include rust-values.mk and RUST_PKG_BUILD_DEPENDS",
            strict=args.strict,
        )
        patch_file(
            pon_mk,
            marker="$(CARGO_PKG_CONFIG_VARS)",
            old=(
                "\t@test -x \"$(RTL9617C_CARGO)\" || { \\\n"
                "\t\techo \"ERROR: Rust cargo not found (checked staging_dir, ~/.cargo/bin, PATH); install rustup + $(RTL9617C_RUST_TARGET) or pass RTL9617C_CARGO=... / RTL9617C_USE_HOST_RUST=1\" >&2; \\\n"
                "\t\texit 1; \\\n"
                "\t}\n"
                "\t@if [ ! -d \"$$(\"$(dir $(RTL9617C_CARGO))rustc\" --print sysroot 2>/dev/null)/lib/rustlib/$(RTL9617C_RUST_TARGET)\" ]; then \\\n"
                "\t\tif [ -x \"$(RTL9617C_RUSTUP)\" ]; then \\\n"
                "\t\t\techo \"rtl9617c-pon-control: installing Rust target $(RTL9617C_RUST_TARGET) via rustup...\" >&2; \\\n"
                "\t\t\t\"$(RTL9617C_RUSTUP)\" target add \"$(RTL9617C_RUST_TARGET)\" || exit 1; \\\n"
                "\t\telse \\\n"
                "\t\t\techo \"ERROR: Rust stdlib for $(RTL9617C_RUST_TARGET) not found and rustup unavailable; install target or pass RTL9617C_USE_HOST_RUST=1\" >&2; \\\n"
                "\t\t\texit 1; \\\n"
                "\t\tfi; \\\n"
                "\tfi\n"
                "\tmkdir -p \"$(RTL9617C_CARGO_HOME)\"\n"
                "\tcd $(PKG_BUILD_DIR)/omci && CARGO_HOME=\"$(RTL9617C_CARGO_HOME)\" \\\n"
                "\t\tRUSTC=\"$(dir $(RTL9617C_CARGO))rustc\" \\\n"
                "\t\tRUSTFLAGS=\"-C target-cpu=$(RTL9617C_RUST_CPU)\" $(RTL9617C_CARGO) build --release --locked \\\n"
                "\t\t--target $(RTL9617C_RUST_TARGET)\n"
            ),
            new=(
                "\tcd $(PKG_BUILD_DIR)/omci && $(CARGO_PKG_CONFIG_VARS) \\\n"
                "\t\tRUSTFLAGS=\"$(CARGO_RUSTFLAGS) -C target-cpu=$(RTL9617C_RUST_CPU)\" \\\n"
                "\t\t$(CARGO) build --release --locked --target $(RTL9617C_RUST_TARGET)\n"
            ),
            desc="rtl9617c-pon-control build OMCI staticlib with OpenWrt Rust sysroot",
            strict=args.strict,
        )

        # 7e. luci-app-rtl9617c-iptv-v2: upstream rtl9617c-packages (>= 58855958) now
        #     bundles net/rtp2httpd and net/msd_lite natively and gates them via Kconfig.

    # 7f. rtl9617c_toys: restore missing BuildPackage signature on luci-app-rtl9617c-client-stats
    toys_cs_mk = root / "feeds/rtl9617c_toys/luci-app-rtl9617c-client-stats/Makefile"
    if toys_cs_mk.is_file():
        patch_file(
            toys_cs_mk,
            marker="# call BuildPackage",
            old="include $(TOPDIR)/feeds/luci/luci.mk\n",
            new="include $(TOPDIR)/feeds/luci/luci.mk\n\n# call BuildPackage - OpenWrt buildroot signature\n",
            desc="luci-app-rtl9617c-client-stats add OpenWrt BuildPackage signature",
            strict=args.strict,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
