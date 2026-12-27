import os
import sys
import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

REPO = Path(__file__).resolve().parent.parent
BASE = Path(os.environ.get("ZS_PORT_BASE", str(REPO)))
SRC_DIR = REPO / "src"
DEPS = Path(os.environ.get("SWITCH_DEPS_DIR", str(BASE / "deps-switch")))
BUILD = BASE / "build-zombieshooter-switch"
OBJ_DIR = BUILD / "obj"
OUT_DIR = BASE / "output"

VERSION = "1.2.3"
IS_WIN = sys.platform.startswith("win")
EXE = ".exe" if IS_WIN else ""

default_dkp = r"C:\devkitPro" if IS_WIN else "/opt/devkitpro"
DKP = Path(os.environ.get("DEVKITPRO", default_dkp))
os.environ["DEVKITPRO"] = str(DKP).replace("\\", "/")

CC = str(DKP / "devkitA64" / "bin" / f"aarch64-none-elf-gcc{EXE}")
CXX = str(DKP / "devkitA64" / "bin" / f"aarch64-none-elf-g++{EXE}")
NACPTOOL = str(DKP / "tools" / "bin" / f"nacptool{EXE}")
ELF2NRO = str(DKP / "tools" / "bin" / f"elf2nro{EXE}")
SPECS = str(DKP / "libnx" / "switch.specs")

COMMON_FLAGS = [
    "-march=armv8-a+crc+crypto",
    "-mtune=cortex-a57",
    "-mtp=soft",
    "-fPIE",
    "-fsigned-char",
    "-O2",
    "-fno-strict-aliasing",
    "-D__SWITCH__",
    "-DOPENGROMADA_HAVE_SDL3_IMAGE=1",
    f'-DOPENGROMADA_VERSION="{VERSION}"',
    f"-I{SRC_DIR}",
    f"-I{DEPS / 'include'}",
    f"-I{DKP / 'libnx' / 'include'}",
    f"-I{DKP / 'portlibs' / 'switch' / 'include'}",
    "-Wall",
    "-Wextra",
    "-Wno-unused-parameter",
    "-Wno-missing-field-initializers",
]

# Hot software-rasterizer, sprite, and renderer units compiled with -O3 + loop unrolling for ARM64 NEON
HOT_O3_FILES = {
    "gfx/graph.cpp",
    "gfx/graph_core.cpp",
    "gfx/graph_draw.cpp",
    "gfx/graph_light.cpp",
    "gfx/vid_hardware.cpp",
    "gfx/vid_hardware_z.cpp",
    "gfx/vid_hardware_scale.cpp",
    "gfx/vid_soft.cpp",
    "platform/render.cpp",
    "sprite/sprite.cpp",
    "sprite/sprite_tick.cpp",
    "sprite/sprite_action.cpp",
    "sprite/sprite_movement.cpp",
    "game/map.cpp",
    "game/map_draw.cpp",
}

CXX_FLAGS = COMMON_FLAGS + [
    "-std=gnu++20",
    "-include",
    "util/compat.h",
]

C_FLAGS = COMMON_FLAGS + ["-std=gnu11", "-include", "alloca.h"]


def compile_one(src: Path):
    rel = src.relative_to(SRC_DIR)
    rel_posix = rel.as_posix()
    obj = OBJ_DIR / rel.with_suffix(rel.suffix + ".o")
    obj.parent.mkdir(parents=True, exist_ok=True)
    if obj.exists() and obj.stat().st_mtime >= src.stat().st_mtime:
        return (True, rel_posix, str(obj), "")
    is_cpp = src.suffix.lower() == ".cpp"
    flags = list(CXX_FLAGS if is_cpp else C_FLAGS)
    if rel_posix in HOT_O3_FILES:
        flags = [("-O3" if f == "-O2" else f) for f in flags] + ["-funroll-loops"]
    cmd = [CXX if is_cpp else CC] + flags + ["-c", str(src), "-o", str(obj)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return (False, rel_posix, str(obj), res.stderr or res.stdout)
    return (True, rel_posix, str(obj), res.stderr)


def main():
    OBJ_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    sources = sorted(list(SRC_DIR.rglob("*.cpp")) + list(SRC_DIR.rglob("*.c")))
    print(f"Found {len(sources)} source files (building ZombieShooter-NX v{VERSION}).")

    objs = []
    errors = []
    workers = max(4, (os.cpu_count() or 8))
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(compile_one, s): s for s in sources}
        done = 0
        for fut in as_completed(futs):
            ok, rel, obj, err = fut.result()
            done += 1
            if ok:
                objs.append(obj)
            else:
                errors.append((rel, err))
                print(f"[FAIL] {rel}\n{err}", flush=True)
            if done % 25 == 0 or done == len(sources):
                print(f"Progress: {done}/{len(sources)}", flush=True)

    if errors:
        print(f"\nCompilation failed on {len(errors)} file(s).")
        sys.exit(1)

    objs.sort()
    elf_path = BUILD / "ZombieShooter.elf"
    rsp_path = BUILD / "objs.rsp"
    rsp_path.write_text("\n".join(f'"{o.replace(os.sep, "/")}"' for o in objs), encoding="utf-8")

    link_cmd = [
        CXX,
        f"-specs={SPECS}",
        "-g",
        "-march=armv8-a+crc+crypto",
        "-mtune=cortex-a57",
        "-mtp=soft",
        "-fPIE",
        f"@{rsp_path}",
        f"-L{DEPS / 'lib'}",
        f"-L{DKP / 'portlibs' / 'switch' / 'lib'}",
        f"-L{DKP / 'libnx' / 'lib'}",
        "-Wl,--start-group",
        "-lSDL3_image",
        "-lpng",
        "-lz",
        "-lSDL3_mixer",
        "-lSDL3",
        "-lEGL",
        "-lGLESv2",
        "-lglapi",
        "-ldrm_nouveau",
        "-Wl,--end-group",
        "-lstdc++",
        "-lnx",
        "-lm",
        "-o", str(elf_path),
    ]
    print("Linking ZombieShooter.elf...", flush=True)
    res = subprocess.run(link_cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("LINK FAILED:\n" + res.stderr + "\n" + res.stdout)
        sys.exit(1)
    print(f"Linked OK: {elf_path} ({elf_path.stat().st_size:,} bytes)")

    # Build NACP
    nacp_path = BUILD / "ZombieShooter.nacp"
    subprocess.run([
        NACPTOOL, "--create",
        "僵尸射手",
        "Bonano 一个没有人看的UP主",
        VERSION,
        str(nacp_path),
    ], check=True)

    # Convert icon to 256x256 baseline JPEG (non-progressive) for elf2nro
    icon_jpg = BUILD / "icon.jpg"
    icon_src = REPO / "resources" / "ZombieShooter_icon.jpg"
    try:
        from PIL import Image
        im = Image.open(icon_src).convert("RGB").resize((256, 256), Image.LANCZOS)
        im.save(icon_jpg, "JPEG", quality=92, progressive=False, optimize=False)
    except Exception:
        subprocess.run([
            "magick", str(icon_src), "-resize", "256x256!",
            "-interlace", "none", "-colorspace", "sRGB", str(icon_jpg),
        ], check=True)

    # Build NRO
    nro_path = OUT_DIR / "ZombieShooter.nro"
    subprocess.run([
        ELF2NRO, str(elf_path), str(nro_path),
        f"--icon={icon_jpg}",
        f"--nacp={nacp_path}",
    ], check=True)
    print(f"SUCCESS! Built NRO: {nro_path} ({nro_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
