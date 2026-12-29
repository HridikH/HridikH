"""Static profile assets: avatar, banner, project cards, tech-stack row (light + dark).

    python scripts/build.py
"""
import json
import textwrap

from PIL import Image, ImageDraw

from banner import banner
from theme import ADAPTIVE, ROOT, THEMES, adapt, esc, font_css, icon_path, write

GRID = json.loads((ROOT / "scripts" / "avatar-grid.json").read_text())

# ---------------------------------------------------------------- avatar
def avatar_cells(px=1.0):
    """Pixel rects, merged into horizontal runs per palette color."""
    out = []
    for j, row in enumerate(GRID["rows"]):
        i = 0
        while i < len(row):
            ch = row[i]
            if ch == ".":
                i += 1
                continue
            k = i
            while k < len(row) and row[k] == ch:
                k += 1
            col = GRID["palette"][int(ch, 16)]
            out.append(f'<rect x="{i*px:g}" y="{j*px:g}" width="{(k-i)*px+0.04:g}" height="{px+0.04:g}" fill="{col}"/>')
            i = k
    return "".join(out)


def avatar_lids(px=1.0):
    return "".join(
        f'<rect x="{(int(x)-1)*px:g}" y="{(int(y)-1)*px:g}" width="{3*px:g}" height="{2*px:g}" fill="{GRID["skin"]}"/>'
        for x, y in GRID["eyes"])


AVATAR_CSS = (".lid{opacity:0;animation:blink 5.5s infinite}"
              "@keyframes blink{0%,91%,100%{opacity:0}92.5%,95.5%{opacity:1}}")
FLOAT = '<animateTransform attributeName="transform" type="translate" values="0 0;0 -{a};0 0" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>'


def avatar_svg(t):
    n = GRID["size"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {n+12} {n+12}" width="{(n+12)*8}" height="{(n+12)*8}" shape-rendering="crispEdges">'
            f'<title>Hridik Hingorani, pixel portrait</title><style>{AVATAR_CSS}</style>'
            f'<rect x="-6" y="-6" width="{n+12}" height="{n+12}" rx="8" fill="{t["surface"]}"/>'
            f'<g>{FLOAT.format(a=0.8)}{avatar_cells()}<g class="lid">{avatar_lids()}</g></g></svg>')


def avatar_png(path, size=520):
    """Square PNG for the GitHub profile picture (shown as a circle, so the face sits centred)."""
    n = GRID["size"]
    px = size * 0.72 / n
    img = Image.new("RGB", (size, size), THEMES["dark"]["surface"])
    d = ImageDraw.Draw(img)
    ox = (size - n * px) / 2
    oy = size * 0.13
    for j, row in enumerate(GRID["rows"]):
        for i, ch in enumerate(row):
            if ch != ".":
                x, y = ox + i * px, oy + j * px
                d.rectangle([x, y, x + px, y + px], fill=GRID["palette"][int(ch, 16)])
    img.save(path)


# ---------------------------------------------------------------- cards
PROJECTS = [
    dict(slug="k1", label="01 · HUMANOID RL", title="Humanoid push recovery",
         desc="PPO walking policy for a Booster K1 that takes a shove to the torso and keeps walking. Survival-gated push curriculum plus domain randomization, 4,096 robots in mjlab.",
         metric="falls 39% → 13%", tags="Python · PPO · MuJoCo", motif="humanoid"),
    dict(slug="gem", label="02 · AUTONOMY", title="GEM ev4 autonomy stack",
         desc="ROS 2 stack driving a full-size Polaris GEM: lane following, stops for signs, pedestrians and obstacles. I own the controls: Pure Pursuit, speed planning, PID, drive-by-wire limits.",
         metric="holds lane on the car", tags="ROS 2 · Python · LiDAR", motif="car"),
    dict(slug="flex", label="03 · TELEOP", title="Flex-sensor teleop hand",
         desc="Glove-to-hand teleoperation over ESP-NOW. Five-channel flex-sensor board routed in KiCad, ADC1-only pins to dodge WiFi contention, PCA9685 servo drive.",
         metric="5 ch · ESP-NOW", tags="ESP32 · C++ · KiCad", motif="hand"),
    dict(slug="jupiter", label="04 · VOICE", title="Jupiter AI",
         desc="A fully local voice assistant for Apple Silicon. Whisper in, Qwen3 on MLX with speculative decoding, Kokoro TTS out. Start talking and it stops mid-sentence.",
         metric="0.3–0.6 s first token", tags="Python · MLX · Whisper", motif="wave"),
]
CW, CH = 420, 206


def motif(kind, t, x, y):
    s = f'stroke="{t["trace"]}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    a = f'stroke="{t["accent"]}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "humanoid":
        return (f'<g transform="translate({x} {y})"><circle cx="20" cy="6" r="5" {s}/><path d="M20 11 V28 M20 15 L11 23 M20 15 L29 22 M20 28 L14 42 M20 28 L27 41" {s}/>'
                f'<path d="M-2 18 H8 M4 14 L8 18 L4 22" {a}/></g>')
    if kind == "car":
        return (f'<g transform="translate({x} {y})"><rect x="8" y="4" width="24" height="38" rx="6" {s}/>'
                f'<path d="M5 11 V17 M35 11 V17 M5 29 V35 M35 29 V35" {s}/><circle cx="20" cy="15" r="3" {a}/>'
                f'<path d="M12 4 A12 12 0 0 1 28 4 M8 -1 A17 17 0 0 1 32 -1" {a}/></g>')
    if kind == "hand":
        return (f'<g transform="translate({x} {y})"><path d="M10 42 V24 M10 24 V10 M17 24 V4 M24 24 V6 M31 24 V12 M10 24 Q4 26 3 18" {s}/>'
                f'<path d="M8 42 H34 L33 24 H8" {s}/><circle cx="17" cy="12" r="1.8" fill="{t["accent"]}"/><circle cx="24" cy="14" r="1.8" fill="{t["accent"]}"/><circle cx="10" cy="16" r="1.8" fill="{t["accent"]}"/></g>')
    bars = [8, 18, 30, 14, 36, 22, 10, 26, 16, 6]
    return f'<g transform="translate({x} {y})">' + "".join(
        f'<path d="M{2+i*4.2:.1f} {22-h/2:.1f} V{22+h/2:.1f}" {a if 3 <= i <= 5 else s}/>' for i, h in enumerate(bars)) + '</g>'


def card(t, p):
    lines = textwrap.wrap(p["desc"], 49)
    body = "".join(f'<text x="24" y="{96+k*19}" font-size="12.5" fill="{t["muted"]}">{esc(l)}</text>' for k, l in enumerate(lines))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}">'
            f'<title>{esc(p["title"])}</title><style>{font_css()}</style>'
            f'<rect x=".75" y=".75" width="{CW-1.5}" height="{CH-1.5}" rx="12" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<path d="M{CW-1} 150 H{CW-22} L{CW-34} 162 V{CH-1}" fill="none" stroke="{t["grid"]}" stroke-width="2"/>'
            f'<text x="24" y="34" font-size="10.5" fill="{t["muted"]}" letter-spacing="1.5">{esc(p["label"])}</text>'
            f'<text x="24" y="64" font-size="19" font-weight="700" fill="{t["text"]}">{esc(p["title"])}</text>'
            + body + motif(p["motif"], t, CW - 66, 18) +
            f'<path d="M24 {CH-44} H{CW-24}" stroke="{t["grid"]}" stroke-width="1"/>'
            f'<text x="24" y="{CH-20}" font-size="13" font-weight="700" fill="{t["accent"]}">{esc(p["metric"])}</text>'
            f'<text x="{CW-24}" y="{CH-20}" font-size="11.5" fill="{t["muted"]}" text-anchor="end">{esc(p["tags"])}</text></svg>')


# ---------------------------------------------------------------- tech stack
STACK = [
    ("ROBOTICS · CONTROLS", [("ros", "ROS 2"), ("python", "Python"), ("chip:MAT", "MATLAB"), ("chip:MJ", "MuJoCo"),
                             ("chip:GZ", "Gazebo"), ("opencv", "OpenCV")]),
    ("EMBEDDED · FPGA", [("c", "C"), ("cplusplus", "C++"), ("rust", "Rust"), ("espressif", "ESP32"),
                         ("raspberrypi", "RPi"), ("kicad", "KiCad"), ("chip:SV", "SysVerilog"), ("linux", "Linux")]),
    ("ML", [("pytorch", "PyTorch"), ("numpy", "NumPy"), ("chip:MLX", "MLX"), ("weightsandbiases", "W&B")]),
]
SW, ROW_H = 830, 70


def stack(t):
    out = []
    for r, (label, items) in enumerate(STACK):
        y = 22 + r * ROW_H
        out.append(f'<text x="0" y="{y+18}" font-size="11" fill="{t["muted"]}" letter-spacing="1.5">{label}</text>')
        out.append(f'<path d="M0 {y+28} H150" stroke="{t["grid"]}" stroke-width="1"/>')
        for k, (ic, name) in enumerate(items):
            cx = 214 + k * 78
            if ic.startswith("chip:"):
                code = ic[5:]
                pins = "".join(f'<path d="M{cx-17} {y+o} h4 M{cx+13} {y+o} h4" stroke="{t["muted"]}" stroke-width="1.5"/>' for o in (6, 13, 20))
                out.append(f'<rect x="{cx-13}" y="{y}" width="26" height="26" rx="3" fill="none" stroke="{t["text"]}" stroke-width="1.6"/>{pins}'
                           f'<text x="{cx}" y="{y+16.5}" font-size="{9 if len(code) > 2 else 10}" font-weight="700" fill="{t["text"]}" text-anchor="middle">{code}</text>')
            else:
                out.append(f'<path transform="translate({cx-12} {y+1}) scale(1)" d="{icon_path(ic)}" fill="{t["text"]}"/>')
            out.append(f'<text x="{cx}" y="{y+44}" font-size="10" fill="{t["muted"]}" text-anchor="middle">{esc(name)}</text>')
    h = 22 + len(STACK) * ROW_H - 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {h}" width="{SW}" height="{h}">'
            f'<title>Tech stack</title><style>{font_css(bold=True)}</style>{"".join(out)}</svg>')


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    write("assets/avatar.svg", avatar_svg(THEMES["dark"]))
    avatar_png(ROOT / "assets" / "avatar.png")
    t = ADAPTIVE
    write("assets/hh-2027.svg", banner())
    write("assets/stack.svg", adapt(stack(t)))
    for p in PROJECTS:
        write(f"assets/card-{p['slug']}.svg", adapt(card(t, p)))
    print("built static assets")
