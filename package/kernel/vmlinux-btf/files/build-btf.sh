#!/bin/sh
set -eu

KDIR="$1"
LINUX_KARCH="$2"
KERNEL_CROSS="$3"
BUILD_DIR="$4"

CC="${KERNEL_CROSS}gcc"
LD="${KERNEL_CROSS}ld"
OBJCOPY="${KERNEL_CROSS}objcopy"
READELF="${KERNEL_CROSS}readelf"
PAHOLE="$(command -v pahole || true)"

if [ -z "$PAHOLE" ]; then
	echo "vmlinux-btf: host pahole (dwarves) not found in PATH" >&2
	exit 1
fi

SYSINC="$("$CC" -print-file-name=include)"
EXTRA_INC=""
for hdr in "$KDIR/include/linux/compiler-version.h" "$KDIR/include/linux/compiler_types.h"; do
	if [ -f "$hdr" ]; then
		EXTRA_INC="$EXTRA_INC -include $hdr"
	fi
done

# shellcheck disable=SC2086
BTF_CFLAGS="-nostdinc -isystem $SYSINC -D__KERNEL__ \
	-include $KDIR/include/linux/kconfig.h $EXTRA_INC \
	-I$KDIR/arch/$LINUX_KARCH/include \
	-I$KDIR/arch/$LINUX_KARCH/include/generated \
	-I$KDIR/include \
	-I$KDIR/include/generated \
	-I$KDIR/arch/$LINUX_KARCH/include/uapi \
	-I$KDIR/arch/$LINUX_KARCH/include/generated/uapi \
	-I$KDIR/include/uapi \
	-I$KDIR/include/generated/uapi \
	-I$KDIR \
	-std=gnu11 -funsigned-char -fshort-wchar -fno-common -fno-PIE \
	-O2 -g -gdwarf-4 -fno-eliminate-unused-debug-types \
	-Wno-error -Wno-unused-function -Wno-unused-variable"

echo "vmlinux-btf: compiling shadow_btf_core.c with $CC"
# shellcheck disable=SC2086
"$CC" $BTF_CFLAGS -c "$BUILD_DIR/shadow_btf_core.c" -o "$BUILD_DIR/shadow_btf_core.o"
OBJS="$BUILD_DIR/shadow_btf_core.o"

for unit in modules private; do
	# shellcheck disable=SC2086
	if "$CC" $BTF_CFLAGS -c "$BUILD_DIR/shadow_btf_${unit}.c" -o "$BUILD_DIR/shadow_btf_${unit}.o" 2>"$BUILD_DIR/shadow_btf_${unit}.err"; then
		OBJS="$OBJS $BUILD_DIR/shadow_btf_${unit}.o"
	else
		echo "vmlinux-btf: optional shadow_btf_${unit}.c skipped (non-fatal)"
		head -n 10 "$BUILD_DIR/shadow_btf_${unit}.err" || true
		rm -f "$BUILD_DIR/shadow_btf_${unit}.o"
	fi
done

# shellcheck disable=SC2086
"$LD" -r -o "$BUILD_DIR/shadow_btf.o" $OBJS
"$READELF" -S "$BUILD_DIR/shadow_btf.o" | grep -q '\.debug_info'

if "$PAHOLE" --help 2>&1 | grep -q -- '--btf_encode_detached'; then
	"$PAHOLE" --btf_encode_detached="$BUILD_DIR/vmlinux" "$BUILD_DIR/shadow_btf.o"
else
	"$PAHOLE" -J "$BUILD_DIR/shadow_btf.o"
	"$OBJCOPY" --dump-section .BTF="$BUILD_DIR/vmlinux" "$BUILD_DIR/shadow_btf.o"
fi

test -s "$BUILD_DIR/vmlinux"
MAGIC="$(od -An -tx1 -N2 "$BUILD_DIR/vmlinux" | tr -d ' \n')"
if [ "$MAGIC" != "9feb" ]; then
	echo "vmlinux-btf: bad BTF magic '$MAGIC' (expected 9feb)" >&2
	exit 1
fi
echo "vmlinux-btf: generated detached BTF $(wc -c < "$BUILD_DIR/vmlinux") bytes (magic $MAGIC)"
