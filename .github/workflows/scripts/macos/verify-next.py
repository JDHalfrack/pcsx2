import configparser
from pathlib import Path
import subprocess

app = Path("ARMSX2.app/Contents/MacOS/ARMSX2").resolve()
subprocess.run([str(app), "-testconfig"], check=True, timeout=90)
ini = Path.home() / "Library/Application Support/ARMSX2-NCAA-NEXT/inis/PCSX2.ini"
settings = configparser.ConfigParser(interpolation=None)
assert settings.read(ini), f"NEXT profile missing: {ini}"
assert settings.getboolean("EmuCore/CPU", "ExtraMemory"), "128 MB mode not enabled"
print("PASS: native application initializes; isolated NEXT profile has extended RAM enabled")

for path in Path("ARMSX2.app").rglob("*"):
    if path.is_file() and not path.is_symlink():
        with path.open("rb") as f:
            magic = f.read(4)
        if magic in (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\xca\xfe\xba\xbf"):
            subprocess.run(["lipo", "-verify_arch", "arm64", str(path)], check=True)
print("PASS: every Mach-O executable/library contains ARM64")
