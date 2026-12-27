#!/usr/bin/env bash
set -euo pipefail

BASE="$(cd "$(dirname "$0")/.." && pwd)"
REPOS="$BASE/repos"
NSP_WORK="$BASE/nsp_work"
OUT="$BASE/output"
KEYS="$BASE/prod.keys"
TITLE_ID="01005A5331424F00"
VERSION="1.2.3"

export DEVKITPRO="${DEVKITPRO:-/opt/devkitpro}"
export PATH="$DEVKITPRO/devkitA64/bin:$DEVKITPRO/tools/bin:$PATH"

if [ ! -f "$KEYS" ]; then
    echo "ERROR: prod.keys not found at: $KEYS"
    echo "Place your own Switch prod.keys in the repository root and re-run this script."
    exit 1
fi

echo "=== [1/4] Preparing hacBrewPack ==="
mkdir -p "$REPOS" "$NSP_WORK/exefs" "$NSP_WORK/control" "$OUT"
if [ ! -f "$REPOS/hacBrewPack/hacbrewpack.exe" ] && [ ! -f "$REPOS/hacBrewPack/hacbrewpack" ]; then
    if [ ! -d "$REPOS/hacBrewPack" ]; then
        git clone --depth 1 https://github.com/rlaphoenix/hacBrewPack.git "$REPOS/hacBrewPack"
    fi
    if [ ! -f "$REPOS/hacBrewPack/config.mk" ]; then
        cp "$REPOS/hacBrewPack/config.mk.template" "$REPOS/hacBrewPack/config.mk"
    fi
    make -C "$REPOS/hacBrewPack"
fi
HBP="$REPOS/hacBrewPack/hacbrewpack.exe"
[ -f "$HBP" ] || HBP="$REPOS/hacBrewPack/hacbrewpack"

echo "=== [2/4] Building exefs/main, main.npdm, and control.nacp ==="
elf2nso "$BASE/build-zombieshooter-switch/ZombieShooter.elf" "$NSP_WORK/exefs/main"
npdmtool "$BASE/switch/application.npdm.json" "$NSP_WORK/exefs/main.npdm"
nacptool --create "僵尸射手" "Bonano 一个没有人看的UP主" "$VERSION" "$NSP_WORK/control/control.nacp" --titleid="$TITLE_ID"

echo "=== [3/4] Preparing 256x256 icon ==="
if [ ! -f "$NSP_WORK/control/icon_AmericanEnglish.dat" ]; then
    ICON_SRC="$BASE/resources/ZombieShooter_icon.jpg"
    [ -f "$ICON_SRC" ] || ICON_SRC="$BASE/build-zombieshooter-switch/icon.jpg"
    python3 - "$ICON_SRC" "$NSP_WORK/control/icon_AmericanEnglish.dat" << 'PYEOF'
import sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w, h = im.size
if w > h:
    im = im.crop((w - h, 0, w, h))
im = im.resize((256, 256), Image.LANCZOS)
im.save(dst, "JPEG", quality=92, progressive=False, optimize=False)
PYEOF
fi
ls -lh "$NSP_WORK/control/icon_AmericanEnglish.dat"

echo "=== [4/4] Packaging ZombieShooter_Switch_v${VERSION}.nsp ==="
rm -rf "$NSP_WORK/hacbrewpack_nca" "$NSP_WORK/hacbrewpack_temp" "$NSP_WORK/hacbrewpack_nsp"
mkdir -p "$NSP_WORK/hacbrewpack_nca" "$NSP_WORK/hacbrewpack_temp" "$NSP_WORK/hacbrewpack_nsp"

"$HBP" \
    -k "$KEYS" \
    --nologo \
    --noromfs \
    --exefsdir "$NSP_WORK/exefs" \
    --controldir "$NSP_WORK/control" \
    --ncadir "$NSP_WORK/hacbrewpack_nca" \
    --tempdir "$NSP_WORK/hacbrewpack_temp" \
    --nspdir "$NSP_WORK/hacbrewpack_nsp"

BUILT_NSP=$(ls "$NSP_WORK/hacbrewpack_nsp"/*.nsp | head -n 1)
cp -f "$BUILT_NSP" "$OUT/ZombieShooter_Switch_v${VERSION}.nsp"
echo "=== DONE! NSP saved to: $OUT/ZombieShooter_Switch_v${VERSION}.nsp ==="
ls -lh "$OUT/ZombieShooter_Switch_v${VERSION}.nsp"
