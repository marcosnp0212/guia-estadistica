"""Figuras del Tema 6 (SVG): barras, uniforme y curvas normales. python3 t6_figs.py -> web/img/t6_*.svg"""
from math import exp, sqrt, pi
OUT = '/home/claude/web/img/'
C1, C2, HL = '#2F5FD0', '#C2185B', '#F4B400'
INK, GRID = '#1F2A30', '#7A878E'
FONT = 'font-family="Lexend,DejaVu Sans,sans-serif"'


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" rx="10" fill="#fff"/>{body}</svg>'


def txt(x, y, t, size=15, anchor='middle', color=INK, bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" text-anchor="{anchor}" fill="{color}"{" font-weight=\"700\"" if bold else ""}>{t}</text>'


def c(v):  # coma decimal
    s = f'{v:g}'
    return s.replace('.', ',').replace('-', '−')


def save(name, w, h, body):
    open(OUT + name + '.svg', 'w').write(svg(w, h, body))


# ---------- 1. Barras del ejemplo 5 ----------
def barras():
    w, h, x0, y0, bw = 420, 270, 60, 220, 60
    ps = [0.2, 0.4, 0.3, 0.1]
    sc = 400  # px por unidad de probabilidad
    b = f'<line x1="{x0}" y1="{y0}" x2="{w-20}" y2="{y0}" stroke="{GRID}" stroke-width="1.5"/>'
    for t in (0.1, 0.2, 0.3, 0.4):
        y = y0 - t * sc
        b += f'<line x1="{x0}" y1="{y:.0f}" x2="{w-20}" y2="{y:.0f}" stroke="#E3E8EB"/>' + txt(x0 - 8, y + 5, c(t), 13, 'end', GRID)
    for i, p in enumerate(ps):
        x = x0 + 30 + i * 85
        b += f'<rect x="{x}" y="{y0-p*sc:.0f}" width="{bw}" height="{p*sc:.0f}" rx="4" fill="{C1}" fill-opacity=".85"/>'
        b += txt(x + bw / 2, y0 - p * sc - 8, c(p), 15, bold=True) + txt(x + bw / 2, y0 + 22, str(i), 16, bold=True)
    b += txt((x0 + w) / 2, y0 + 44, 'x = número de personas que aprueban', 14, color=GRID)
    save('t6_barras_ej5', w, h + 10, b)


# ---------- 2. Uniforme (0, 5) ----------
def uniforme():
    w, h, x0, y0, u = 440, 230, 50, 170, 66  # u px por minuto
    hy = 110
    b = f'<line x1="{x0-20}" y1="{y0}" x2="{w-20}" y2="{y0}" stroke="{GRID}" stroke-width="1.5"/>'
    b += f'<rect x="{x0}" y="{y0-hy}" width="{5*u}" height="{hy}" fill="{C1}" fill-opacity=".10" stroke="{C1}" stroke-width="2.5"/>'
    b += f'<rect x="{x0}" y="{y0-hy}" width="{2*u}" height="{hy}" fill="{HL}" fill-opacity=".6"/>'
    for k in range(6):
        b += f'<line x1="{x0+k*u}" y1="{y0}" x2="{x0+k*u}" y2="{y0+6}" stroke="{GRID}"/>' + txt(x0 + k * u, y0 + 24, str(k), 15)
    b += txt(x0 - 8, y0 - hy + 5, '0,2', 14, 'end', C1, True)
    b += txt(x0 + u, y0 - hy / 2 + 6, '2 × 0,2', 16, bold=True) + txt(x0 + u, y0 - hy / 2 + 28, '= 0,4', 16, bold=True)
    b += txt(x0 + 3.5 * u, y0 - hy - 14, 'área total = 5 × 0,2 = 1', 14, color=C1)
    b += txt((x0 + w) / 2 - 10, y0 + 50, 'minutos de retraso', 14, color=GRID)
    save('t6_uniforme', w, h + 20, b)


# ---------- 3. Curvas normales ----------
def dens(z):
    return exp(-z * z / 2) / sqrt(2 * pi)


def normal(name, shade, marks, label='', w=460, h=240, zr=3.4, xlab=None, sub=None, extra=''):
    """shade: lista de (a, b) en unidades z (None = infinito). marks: valores z con etiqueta."""
    x0, x1, y0, H = 30, w - 30, h - 58, h - 100
    X = lambda z: x0 + (z + zr) / (2 * zr) * (x1 - x0)
    Y = lambda z: y0 - dens(z) / dens(0) * H
    n = 200
    pts = [(-zr + 2 * zr * i / n) for i in range(n + 1)]
    b = ''
    for a, bb in shade:
        a = -zr if a is None else a
        bb = zr if bb is None else bb
        ps = [a + (bb - a) * i / 80 for i in range(81)]
        d = f'M{X(a):.1f},{y0} ' + ' '.join(f'L{X(z):.1f},{Y(z):.1f}' for z in ps) + f' L{X(bb):.1f},{y0} Z'
        b += f'<path d="{d}" fill="{HL}" fill-opacity=".6"/>'
    b += f'<line x1="{x0-10}" y1="{y0}" x2="{x1+10}" y2="{y0}" stroke="{GRID}" stroke-width="1.5"/>'
    b += '<path d="' + 'M' + ' L'.join(f'{X(z):.1f},{Y(z):.1f}' for z in pts) + f'" fill="none" stroke="{C1}" stroke-width="3"/>'
    for z, t in marks:
        b += f'<line x1="{X(z):.1f}" y1="{y0}" x2="{X(z):.1f}" y2="{y0+6}" stroke="{INK}" stroke-width="1.5"/>' + txt(X(z), y0 + 24, t, 15, bold=True)
    if xlab:
        for z, t in xlab:
            b += txt(X(z), y0 + 46, t, 14, color=C2, bold=True)
    if xlab:
        b += txt(x0 + 4, y0 + 24, 'Z', 15, 'start', INK, True) + txt(x0 + 4, y0 + 46, 'X', 15, 'start', C2, True)
    if label:
        b += txt(w / 2, 26, label.replace('<', '&lt;'), 16, bold=True)
    if sub:
        b += txt(w / 2, h - 8, sub, 13, color=GRID)
    save(name, w, h, b + extra)


barras()
uniforme()
normal('t6_z_izq', [(None, 1.5)], [(0, '0'), (1.5, '1,5')], 'P(Z ≤ 1,5) = 0,9332: el área a la izquierda')
normal('t6_z_der', [(1.5, None)], [(0, '0'), (1.5, '1,5')], 'P(Z ≥ 1,5) = 1 − 0,9332 = 0,0668')
normal('t6_z_neg', [(None, -1.6), (1.6, None)], [(-1.6, '−1,6'), (0, '0'), (1.6, '1,6')], 'Colas iguales: P(Z ≤ −1,6) = P(Z ≥ 1,6)')
normal('t6_z_entre', [(-1.3, 0.2)], [(-1.3, '−1,3'), (0.2, '0,2')], 'P(−1,3 < Z ≤ 0,2) = 0,5793 − 0,0968 = 0,4825')
normal('t6_tipificar', [(-10 / 12, 10 / 12)], [(-10 / 12, '−0,83'), (0, '0'), (10 / 12, '0,83')], 'La misma área en las dos escalas',
       h=250, xlab=[(-10 / 12, '150'), (0, '160'), (10 / 12, '170')])
normal('t6_regla', [(-2, 2)], [(-3, 'μ − 3σ'), (-2, 'μ − 2σ'), (0, 'μ'), (2, 'μ + 2σ'), (3, 'μ + 3σ')],
       'Lo sombreado (μ ± 2σ) es el 95,45 %', w=520)


# ---------- 4. Misma media, distinta desviación ----------
def tres_sigmas():
    w, h, x0, x1, y0 = 460, 240, 30, 430, 190
    lo, hi = 110, 210
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f = lambda v, s: exp(-((v - 160) / s) ** 2 / 2) / (s * sqrt(2 * pi))
    top = f(160, 8)
    b = f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{GRID}" stroke-width="1.5"/>'
    for s, col, lab in ((8, C1, 'σ = 8'), (12, '#0F8A68', 'σ = 12'), (18, C2, 'σ = 18')):
        pts = [lo + (hi - lo) * i / 200 for i in range(201)]
        b += '<path d="M' + ' L'.join(f'{X(v):.1f},{y0 - f(v, s) / top * 150:.1f}' for v in pts) + f'" fill="none" stroke="{col}" stroke-width="3"/>'
        b += txt(X(160 + 1.25 * s) + 22, y0 - f(160 + 1.25 * s, s) / top * 150 - 6, lab, 14, 'start', col, True)
    for v in (130, 145, 160, 175, 190):
        b += txt(X(v), y0 + 22, str(v), 14)
    b += txt(w / 2, h - 8, 'Las tres tienen media 160. Más σ = curva más baja y más ancha', 13, color=GRID)
    save('t6_tres_sigmas', w, h, b)


tres_sigmas()
print('ok')
