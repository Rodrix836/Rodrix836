"""Genera la línea de tiempo del README (versión oscura y clara) como SVG animado."""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

EVENTOS = [
    ("2022", None),
    ("Ago.", ("Ingeniería de Sistemas e Informática", "Ingreso a la UTP")),
    ("2025", None),
    ("Ene.", ("Secretario de Rentas e Impuestos", "Municipalidad de Talara")),
    ("Nov.", ("Redes neuronales con P4H Bionics", "Inicio del programa · redes desde cero con NumPy")),
    ("Nov.", ("Python y Cursor con IA", "Santander Open Academy")),
    ("2026", None),
    ("Abr.", ("Cierre del programa P4H Bionics", "Examen final: clasificador binario de imágenes")),
    ("Abr. – jul.", ("Ciberseguridad", "Cisco Networking Academy")),
    ("Oct.", ("AWS AI Practitioner", "Plan de 8 cursos · preparación para el AIF-C01")),
    ("Nov.", ("NASA Space Apps Challenge", "AgroOrbit Perú · Galactic Problem Solver")),
]

TEMAS = {
    "dark": dict(text="#e6edf3", muted="#8b949e", green="#4ade80", line0="#14532d", line1="#22c55e",
                 card="#0f1b14", stroke="#1f3d2a", hi_card="#11271a", hi_stroke="#22c55e", dot_bg="#0d1117"),
    "light": dict(text="#1f2328", muted="#59636e", green="#15803d", line0="#bbf7d0", line1="#16a34a",
                  card="#f6fef9", stroke="#d1f2dc", hi_card="#ecfdf3", hi_stroke="#16a34a", dot_bg="#ffffff"),
}

W, LX, CX, CW = 640, 120, 146, 478
YEAR_H, EV_H, CARD_H, TOP = 54, 84, 68, 24
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def svg(t):
    y = TOP
    parts, i = [], 0
    first_y = last_y = None
    for label, ev in EVENTOS:
        delay = f"{0.25 + i * 0.12:.2f}s"
        if ev is None:
            cy = y + 26
            parts.append(
                f'<g class="ev" style="animation-delay:{delay}">'
                f'<circle cx="{LX}" cy="{cy}" r="9" fill="{t["dot_bg"]}" stroke="{t["green"]}" stroke-width="3"/>'
                f'<text x="{LX - 24}" y="{cy + 8}" text-anchor="end" font-size="24" font-weight="700" fill="{t["green"]}">{label}</text>'
                f"</g>")
            first_y = cy if first_y is None else first_y
            y += YEAR_H
        else:
            title, sub = ev
            hi = i == len(EVENTOS) - 1
            cy = y + CARD_H / 2
            last_y = cy
            parts.append(
                f'<g class="ev" style="animation-delay:{delay}">'
                f'<text x="{LX - 24}" y="{cy + 5}" text-anchor="end" font-size="14" font-weight="600" fill="{t["muted"]}">{escape(label)}</text>'
                f'<circle cx="{LX}" cy="{cy}" r="{6 if hi else 5}" fill="{t["green"]}"/>'
                + (f'<circle class="pulse" cx="{LX}" cy="{cy}" r="6" fill="none" stroke="{t["green"]}" stroke-width="2"/>' if hi else "")
                + f'<line x1="{LX + 8}" y1="{cy}" x2="{CX}" y2="{cy}" stroke="{t["hi_stroke"] if hi else t["stroke"]}" stroke-width="2"/>'
                f'<rect x="{CX}" y="{y}" width="{CW}" height="{CARD_H}" rx="10" fill="{t["hi_card"] if hi else t["card"]}" stroke="{t["hi_stroke"] if hi else t["stroke"]}" stroke-width="{1.5 if hi else 1}"/>'
                f'<text x="{CX + 18}" y="{y + 29}" font-size="17" font-weight="700" fill="{t["text"]}">{escape(title)}</text>'
                f'<text x="{CX + 18}" y="{y + 51}" font-size="14" fill="{t["muted"]}">{escape(sub)}</text>'
                f"</g>")
            y += EV_H
        i += 1
    h = y + TOP - (EV_H - CARD_H)
    length = last_y - first_y
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" font-family="{FONT}">
<style>
  .ev {{ opacity: 0; animation: up .6s ease-out forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  .rail {{ stroke-dasharray: {length:.0f}; stroke-dashoffset: {length:.0f}; animation: draw 1.6s ease-out .1s forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2s ease-out 1.8s infinite; }}
  @keyframes pulse {{ from {{ transform: scale(1); opacity: .9; }} to {{ transform: scale(2.6); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .ev, .rail, .pulse {{ animation: none; opacity: 1; stroke-dashoffset: 0; }} }}
</style>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="{first_y}" x2="0" y2="{last_y:.0f}"><stop offset="0" stop-color="{t["line0"]}"/><stop offset="1" stop-color="{t["line1"]}"/></linearGradient></defs>
<line class="rail" x1="{LX}" y1="{first_y}" x2="{LX}" y2="{last_y:.0f}" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/>
{chr(10).join(parts)}
</svg>
'''


out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for name, t in TEMAS.items():
    (out / f"timeline-{name}.svg").write_text(svg(t), encoding="utf-8")
print("ok")
