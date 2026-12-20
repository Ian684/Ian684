"""Generate a sleek 1280x320 header banner for the Ian684 GitHub profile README."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(r"E:\codex\gemini\Ian684\assets\banner.png")
W, H = 1280, 320


def load_font(size: int, bold: bool = False, mono: bool = False):
    cands = (
        [r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\cour.ttf"]
        if mono
        else ([r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"] if bold else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"])
    )
    for p in cands:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


img = Image.new("RGB", (W, H), "#0d1117")
d = ImageDraw.Draw(img)

# Subtle top accent bar
d.rectangle([0, 0, W, 6], fill="#38bdf8")

# Subtle circuit-style grid on right
for x in range(780, W, 36):
    d.line([(x, 0), (x, H)], fill="#161b22", width=1)
for y in range(0, H, 36):
    d.line([(780, y), (W, y)], fill="#161b22", width=1)

# Right visual card showing key domains
f_mono = load_font(19, mono=True)
d.rounded_rectangle([830, 56, 1216, 264], radius=16, fill="#161b22", outline="#30363d", width=2)
for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
    cx = 860 + i * 24
    d.ellipse([cx - 6, 76, cx + 6, 88], fill=col)

lines = [
    ("$ fpga-flow run --profile full", "#4ade80"),
    ("  31 standalone tools ready", "#38bdf8"),
    ("  Target: xc7z020 / PYNQ-Z2", "#c9d1d9"),
    ("  ASIC:   SKY130 (Fault-V)", "#c9d1d9"),
    ("  Stack:  Verilog · Python · Rust", "#fbbf24"),
]
yy = 112
for txt, col in lines:
    d.text((854, yy), txt, fill=col, font=f_mono)
    yy += 29

# Left text
f_hi = load_font(26)
f_name = load_font(74, bold=True)
f_sub = load_font(25)
d.text((70, 58), "github.com /", fill="#8b949e", font=f_hi)
d.text((70, 94), "Ian684", fill="#e6edf3", font=f_name)
d.text((70, 198), "RISC-V · FPGA Acceleration · Zero-Dep EDA Toolchains", fill="#38bdf8", font=f_sub)
d.text((70, 236), "Local-first, offline-verifiable hardware & developer systems.", fill="#c9d1d9", font=load_font(22))

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"Saved {OUT} ({OUT.stat().st_size} bytes)")
