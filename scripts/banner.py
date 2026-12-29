"""HH-2027 board artwork. Coordinates are in a 1200 × 440 board space."""
from theme import esc, font_css


def banner():
    ink = "#eee9da"
    out = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440">
<title>Hridik Hingorani · HH-2027 · UIUC ECE</title>
<style>{font_css()}
@keyframes transmit {{to {{stroke-dashoffset:-115}}}}
.signal {{stroke:#ffc47c;stroke-width:3;stroke-dasharray:9 120;stroke-dashoffset:12;animation:transmit 4.6s linear infinite}}
@media(prefers-reduced-motion:reduce) {{.signal {{display:none}}}}
</style>
<defs>
<linearGradient id="resin" x2=".65" y2="1">
<stop stop-color="#343638"/><stop offset="1" stop-color="#181a1c"/></linearGradient>
<linearGradient id="tin">
<stop stop-color="#706762"/><stop offset=".3" stop-color="#d3c9b6"/><stop offset=".55" stop-color="#827a70"/><stop offset=".85" stop-color="#b3a995"/><stop offset="1" stop-color="#544f49"/></linearGradient>
<pattern id="grain" width="7" height="5" patternUnits="userSpaceOnUse">
<path d="M1 1h1m2 2h1" stroke="#fff" opacity=".045"/></pattern>
<g id="via"><circle r="4" fill="#aa774e"/><circle r="2.3" fill="#090d10"/></g>
<g id="cap"><rect width="24" height="12" rx="2" fill="#afa99d"/><rect x="5" width="14" height="12" fill="#916a48"/><path d="M6 2h12" stroke="#cc9f71"/></g>
</defs>
<rect width="1200" height="440" rx="16" fill="#14191c"/>
<rect width="1200" height="440" rx="16" fill="url(#grain)"/>"""]
    add = out.append

    def label(x, y, value, size=13, color="#b2b2a6", weight=400):
        add(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" font-size="{size}" font-weight="{weight}">{esc(value)}</text>')

    def part(name, x, y):
        add(f'<use href="#{name}" x="{x}" y="{y}"/>')

    def route(d, delay=None, color="#996340"):
        add(f'<path d="{d}" stroke="{color}" stroke-width="2.6"/>')
        if delay is not None:
            add(f'<path d="{d}" pathLength="100" class="signal" style="animation-delay:-{delay}s"/>')

    # Mirror the routing, keeping all lettering in board coordinates.
    systems = ["Robotics & Controls", "Embedded Systems", "Physical AI", "Computer Systems"]
    for i, system in enumerate(systems):
        right, bottom = i % 2, i // 2
        add(f'<g transform="translate({1200*right} {440*bottom}) scale({1-2*right} {1-2*bottom})" fill="none" stroke-linejoin="round" stroke-linecap="round">')
        add('<circle cx="31" cy="31" r="13" stroke="#a88a65" stroke-width="6" fill="#090d10"/><circle cx="31" cy="31" r="21" stroke="#858678"/>')
        for j in range(6):
            y = 100 + j*12
            bend = 352 + j*5
            route(f'M448 {y}H{bend}l-30 30H263', i*1.1 if j == 2 else None)
            route(f'M199 {130+j*12}H{102-j*7}l-15 -15H26', color="#694932")
            part("via", 26, 115+j*12)
        for j in range(3):
            route(f'M448 {172+j*12}H{381+j*12}l-16 16H{350+j*12}')
            part("via", 350+j*12, 188+j*12)
        for j in range(8):
            x = 480+j*12
            route(f'M{x} 68V{39-j*3}l-16 -16V0', color="#765034")
        for j in range(3):
            route(f"M125 {88+j*14}h13m20 0h12", color="#785537")
            part("via", 170, 88+j*14)
            part("cap", 136, 82+j*14)
            part("via", 125, 88+j*14)
        for j in range(6):
            add(f'<rect x="190" y="{126+j*12}" width="82" height="8" rx="2" fill="url(#tin)"/>')
        add('''<path d="M198 120v-7h66v7M198 200v7h66v-7" stroke="#aba998" stroke-width="2"/>
<rect x="201" y="118" width="60" height="84" rx="4" fill="url(#resin)" stroke="#07090a" stroke-width="3"/>
<circle cx="211" cy="129" r="3" fill="#b4b1a6"/>''')
        add('</g>')
        label(981 if right else 219, 389 if bottom else 73, system, 29, ink, 700)
        label(969 if right else 231, 285 if bottom else 165, ["PWM","MCU","NPU","DDR"][i], 16)
        label(1105 if right else 95, 340 if bottom else 100, f"C{12+i}")
        label(916 if right else 284, 325 if bottom else 118, f"U{i+2}")

    for angle in range(0, 360, 90):
        add(f'<g transform="rotate({angle} 600 220)">')
        for j in range(21):
            x = 480+j*12
            add(f'<rect x="{x-4}" y="43" width="8" height="29" rx="2" fill="#a47b54"/><rect x="{x-3}" y="47" width="6" height="25" fill="url(#tin)"/>')
        add('<path d="M427 92V47H465" stroke="#c6c1b1" stroke-width="2" fill="none"/></g>')
    add('''<rect x="439" y="59" width="322" height="322" rx="13" fill="#090b0c"/>
<rect x="443" y="63" width="314" height="314" rx="10" fill="url(#resin)" stroke="#515253" stroke-width="2"/>
<rect x="445" y="65" width="310" height="310" rx="9" fill="url(#grain)"/>
<circle cx="469" cy="89" r="8" fill="#151719" stroke="#525354"/>
<path d="M474 206H726" stroke="#77604c" stroke-width="2"/>''')
    label(600, 119, "UIUC · ECE", 20, "#c5bfb2")
    label(600, 184, "HH-2027", 58, "#e9ad75", 700)
    label(600, 251, "Hridik", 40, ink, 700)
    label(600, 298, "Hingorani", 40, ink, 700)
    label(600, 349, "REV. 2027", 17)
    label(600, 432, "U1")
    add('</svg>')
    return '\n'.join(out)
