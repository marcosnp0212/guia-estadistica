"""Construye la plataforma «Aprobar el lunes» (Temas 5, 6 y 7): un único HTML autocontenido.
Fuentes: build/aprobar57/*.md (resúmenes, examen de práctica, plan) y xl3/bat57.json (baterías).
Salida: web/aprobar57.html"""
import json, re, subprocess

SRC = '/home/claude/build/aprobar57/'
def md2html(md, math=False):
    return subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html', '--wrap=none'] + (['--mathml'] if math else []), input=md, capture_output=True, text=True, check=True).stdout

def sections(md, level):
    """Trocea por títulos de un nivel: [(título, cuerpo)]"""
    pat = re.compile(r'^' + '#' * level + r' (.+)$', re.M)
    ms = list(pat.finditer(md)); out = []
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(md)
        out.append((m.group(1).strip(), md[m.end():end].strip()))
    return out

# ---------- resúmenes ----------
ini = open(SRC + '00_inicio.md').read().split('# El examen del lunes', 1)[1]
imp = open(SRC + '01_imprescindible.md').read().split('# Lo imprescindible', 1)[1]
plan = open(SRC + '03_plan.md').read().split('# Plan hasta el lunes', 1)[1]
RES = []
for t, b in sections(ini, 2):
    if t == 'Qué hay en esta guía': continue
    RES.append({'id': 'examen' if t == 'Cómo es' else 'responder', 'title': 'Cómo es el examen' if t == 'Cómo es' else 'Cómo responder', 'html': md2html(b)})
ids = {'Tema 5. Probabilidad': ('t5', 'Tema 5'), 'Tema 6. Variables aleatorias': ('t6', 'Tema 6'), 'Tema 7. Inferencia': ('t7', 'Tema 7'),
       'Las trampas más habituales': ('trampas', 'Las trampas'), 'Excel: las fórmulas que pueden caer': ('excel', 'Excel')}
intro_imp = imp.split('\n## ', 1)[0].strip()
for t, b in sections(imp, 2):
    i, short = ids[t]
    RES.append({'id': i, 'title': short, 'full': t, 'html': md2html(b)})
form = open(SRC + '04_formulas.md').read().split('# Hoja de fórmulas', 1)[1]
RES.append({'id': 'formulas', 'title': 'Hoja de fórmulas', 'html': md2html(form, math=True)})
RES.append({'id': 'simbolos', 'title': 'Leer los símbolos', 'html': md2html(
"""| Se escribe | Se lee | Ejemplo con X discreta |
|:---|:---|:---|
| X ≥ 3 | X es **mayor o igual que** 3 («al menos 3», «3 o más») | 3, 4, 5… |
| X > 3 | X es **mayor que** 3 («más de 3») | 4, 5, 6… |
| X ≤ 3 | X es **menor o igual que** 3 («como mucho 3», «hasta 3») | 0, 1, 2, 3 |
| X < 3 | X es **menor que** 3 («menos de 3») | 0, 1, 2 |
| μ ≠ 7 | μ es **distinta de** 7 | contraste bilateral |

El símbolo con una raya debajo (≥, ≤) **incluye** el número. Sin raya (>, <), lo deja fuera. En el examen aparecen así, con símbolos.""")})
RES.append({'id': 'plan', 'title': 'Plan hasta el lunes', 'html': md2html(plan)})

# ---------- examen de práctica ----------
mod = open(SRC + '02_modelo.md').read()
PR = {'tests': [], 'cortas': []}
for t, b in sections(mod, 3):
    det = re.search(r'<details><summary>Ver la solución</summary>\s*(.*?)\s*</details>', b, re.S).group(1)
    stem = b[:b.index('<details>')].strip()
    if t.startswith('Pregunta'):
        n = int(re.match(r'Pregunta (\d+)', t).group(1))
        lines = stem.split('\n'); oi = [k for k, l in enumerate(lines) if re.match(r'^[A-D]\) ', l)]
        q = '\n'.join(lines[:oi[0]]).strip(); opts = [lines[k][3:].strip() for k in oi]
        okl = re.search(r'\*\*Correcta: ([A-D])\.\*\*', det).group(1)
        exp_ = re.sub(r'\*\*Correcta: [A-D]\.\*\*\s*', '', det, count=1)
        tema = 5 if n <= 10 else 6 if n <= 20 else 7
        PR['tests'].append({'n': n, 'tema': tema, 'excel': '(Excel)' in t, 'q': md2html(q), 'opts': [md2html(o).strip()[3:-4] for o in opts], 'ok': 'ABCD'.index(okl), 'exp': md2html(exp_)})
    else:
        n = int(re.match(r'P(\d+)', t).group(1))
        tema = 5 if n <= 3 else 6 if n <= 7 else 7
        PR['cortas'].append({'n': n, 'tema': tema, 'title': t, 'q': md2html(stem), 'ans': md2html(det)})
assert len(PR['tests']) == 30 and len(PR['cortas']) == 10

BAT = json.load(open('/home/claude/xl3/bat57.json'))
DATA = {'res': RES, 'bat': BAT, 'pr': PR}
import base64
FONT = base64.b64encode(open('/home/claude/web/fonts/outfit.woff2','rb').read()).decode()
html = open('/home/claude/web/aprobar_template.html').read().replace('/*__FONT__*/', FONT).replace('/*__DATA__*/null', json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/'))
open('/home/claude/web/aprobar57.html', 'w').write(html)
print('ok', len(html) // 1024, 'KB')
