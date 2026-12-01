"""Figuras del Tema 7 (SVG). python3 t7_figs.py -> web/img/t7_*.svg"""
from math import exp, sqrt, pi
OUT = '/home/claude/web/img/'
C1, C2, HL, OK, BAD = '#2F5FD0', '#C2185B', '#F4B400', '#0F8A68', '#C62828'
INK, GRID = '#1F2A30', '#7A878E'
FONT = 'font-family="Lexend,DejaVu Sans,sans-serif"'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" rx="10" fill="#fff"/>{body}</svg>'


def txt(x, y, t, size=15, anchor='middle', color=INK, bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" text-anchor="{anchor}" fill="{color}"{" font-weight=\"700\"" if bold else ""}>{t}</text>'


def save(name, w, h, body):
    open(OUT + name + '.svg', 'w').write(svg(w, h, body))


# ---------- 1. Veinte intervalos de veinte muestras ----------
def intervalos():
    # centros y semiamplitudes fijos (simulación de 20 muestras de una N(50, 10) con n = 25, IC 95 %)
    cs = [51.2, 47.9, 49.6, 53.1, 50.4, 46.8, 52.6, 49.1, 55.3, 50.9, 48.2, 51.7, 47.3, 50.1, 52.2, 49.8, 46.5, 51.0, 48.7, 50.6]
    hw = 3.92
    w, h, x0, x1 = 480, 430, 40, 440
    lo, hi = 38, 62
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = f'<line x1="{X(50):.1f}" y1="30" x2="{X(50):.1f}" y2="{h-58}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
    b += txt(X(50), 22, 'μ (el valor real, que no conocemos)', 14, bold=True)
    for i, c in enumerate(cs):
        y = 44 + i * 16.5
        ok = c - hw <= 50 <= c + hw
        col = OK if ok else BAD
        b += f'<line x1="{X(c-hw):.1f}" y1="{y:.1f}" x2="{X(c+hw):.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
        b += f'<circle cx="{X(c):.1f}" cy="{y:.1f}" r="4" fill="{INK}"/>'
        if not ok:
            b += txt(x0 + 4, y + 5, 'no lo atrapa →', 13, 'start', BAD, True)
    y = h - 50
    b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GRID}" stroke-width="1.5"/>'
    for v in range(40, 61, 5):
        b += f'<line x1="{X(v):.1f}" y1="{y}" x2="{X(v):.1f}" y2="{y+6}" stroke="{GRID}"/>' + txt(X(v), y + 22, str(v), 13, color=GRID)
    b += txt(w / 2, h - 8, 'Una línea por muestra: 19 de 20 atrapan a μ (el 95 %)', 13, color=GRID)
    save('t7_intervalos', w, h, b)


# ---------- 2. 1 − α en el centro y α/2 en cada cola ----------
def dens(z):
    return exp(-z * z / 2) / sqrt(2 * pi)


def alfa():
    w, h, x0, x1, y0, H, zr = 500, 250, 30, 470, 180, 135, 3.4
    X = lambda z: x0 + (z + zr) / (2 * zr) * (x1 - x0)
    Y = lambda z: y0 - dens(z) / dens(0) * H
    zc = 1.96
    b = ''
    for a, bb, col, op in ((-zr, -zc, C2, .45), (zc, zr, C2, .45), (-zc, zc, HL, .55)):
        ps = [a + (bb - a) * i / 80 for i in range(81)]
        b += f'<path d="M{X(a):.1f},{y0} ' + ' '.join(f'L{X(z):.1f},{Y(z):.1f}' for z in ps) + f' L{X(bb):.1f},{y0} Z" fill="{col}" fill-opacity="{op}"/>'
    pts = [-zr + 2 * zr * i / 200 for i in range(201)]
    b += f'<line x1="{x0-10}" y1="{y0}" x2="{x1+10}" y2="{y0}" stroke="{GRID}" stroke-width="1.5"/>'
    b += '<path d="M' + ' L'.join(f'{X(z):.1f},{Y(z):.1f}' for z in pts) + f'" fill="none" stroke="{C1}" stroke-width="3"/>'
    b += txt(X(0), Y(0) + 70, '1 − α', 18, bold=True) + txt(X(0), Y(0) + 92, '(la confianza: 0,95)', 13)
    b += txt(X(-2.6), y0 - 30, 'α/2', 16, color=C2, bold=True) + txt(X(-2.6), y0 - 12, '0,025', 13, color=C2)
    b += txt(X(2.6), y0 - 30, 'α/2', 16, color=C2, bold=True) + txt(X(2.6), y0 - 12, '0,025', 13, color=C2)
    for z, t in ((-zc, '−1,96'), (0, '0'), (zc, '1,96')):
        b += f'<line x1="{X(z):.1f}" y1="{y0}" x2="{X(z):.1f}" y2="{y0+6}" stroke="{INK}" stroke-width="1.5"/>' + txt(X(z), y0 + 24, t, 15, bold=True)
    b += txt(w / 2, h - 12, 'z que deja a su izquierda 1 − α/2 = 0,975 → 1,96', 13, color=GRID)
    save('t7_alfa', w, h, b)


# ---------- 3. Los tres intervalos del ejemplo 3 ----------
def tres_ic():
    w, h, x0, x1 = 500, 210, 70, 470
    lo, hi = 7.0, 9.8
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    rows = [('90 %', 7.7021, 9.0979, C1), ('95 %', 7.5684, 9.2316, OK), ('99 %', 7.3075, 9.4925, C2)]
    b = f'<line x1="{X(8.4):.1f}" y1="18" x2="{X(8.4):.1f}" y2="150" stroke="{INK}" stroke-dasharray="5 4"/>' + txt(X(8.4), 14, 'x̄ = 8,4', 13, bold=True)
    for i, (lab, a, c, col) in enumerate(rows):
        y = 44 + i * 36
        b += txt(x0 - 12, y + 5, lab, 15, 'end', col, True)
        b += f'<line x1="{X(a):.1f}" y1="{y}" x2="{X(c):.1f}" y2="{y}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
        b += txt(X(a), y - 9, f'{a:.2f}'.replace('.', ','), 12, color=col) + txt(X(c), y - 9, f'{c:.2f}'.replace('.', ','), 12, color=col)
    y = 160
    b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GRID}" stroke-width="1.5"/>'
    for v in (7, 7.5, 8, 8.5, 9, 9.5):
        b += f'<line x1="{X(v):.1f}" y1="{y}" x2="{X(v):.1f}" y2="{y+6}" stroke="{GRID}"/>' + txt(X(v), y + 22, f'{v:g}'.replace('.', ','), 13, color=GRID)
    b += txt(w / 2, h - 6, 'Más confianza = intervalo más ancho', 13, color=GRID)
    save('t7_tres_ic', w, h, b)


# ---------- 4. Contraste con el intervalo: dentro o fuera ----------
def ic_contraste():
    w, h, x0, x1 = 500, 230, 30, 470
    lo, hi = -2, 8
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = ''
    for i, (a, c, col, lab) in enumerate(((-1.2, 4.1, GRID, 'El 0 está dentro → no se rechaza H₀'), (2.3, 5.8, C2, 'El 0 está fuera → se rechaza H₀'))):
        y = 72 + i * 100
        b += txt(w / 2, y - 42, lab, 14, color=INK, bold=True)
        b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#D5DCE0" stroke-width="1.5"/>'
        b += f'<line x1="{X(a):.1f}" y1="{y}" x2="{X(c):.1f}" y2="{y}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
        b += txt(X(a), y + 22, f'{a:g}'.replace('.', ',').replace('-', '−'), 12, color=col) + txt(X(c), y + 22, f'{c:g}'.replace('.', ','), 12, color=col)
        b += f'<line x1="{X(0):.1f}" y1="{y-12}" x2="{X(0):.1f}" y2="{y+12}" stroke="{BAD}" stroke-width="3"/>' + txt(X(0), y - 16, '0', 15, 'middle', BAD, True)
    save('t7_ic_contraste', w, h, b)


intervalos()
alfa()
tres_ic()
ic_contraste()
print('ok')
