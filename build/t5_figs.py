"""Figuras del Tema 5 (SVG): diagramas de Venn y árboles. python3 t5_figs.py -> web/img/t5_*.svg"""
import os
OUT='/home/claude/web/img/'
CA,CB,CC='#2F5FD0','#C2185B','#0F8A68'
HL='#F4B400'
FONT='font-family="Lexend,DejaVu Sans,sans-serif"'
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
def venn2(name,fill,label='',vals=None,names=('A','B')):
    # fill: subconjunto de {'A','B','AB','out'}
    w,h=360,230; ax,bx,cy,r=140,220,118,78
    d=f'<defs><clipPath id="ca{name}"><circle cx="{ax}" cy="{cy}" r="{r}"/></clipPath><clipPath id="cb{name}"><circle cx="{bx}" cy="{cy}" r="{r}"/></clipPath>'
    d+=f'<mask id="ma{name}"><rect width="{w}" height="{h}" fill="#fff"/><circle cx="{ax}" cy="{cy}" r="{r}" fill="#000"/></mask><mask id="mb{name}"><rect width="{w}" height="{h}" fill="#fff"/><circle cx="{bx}" cy="{cy}" r="{r}" fill="#000"/></mask></defs>'
    b=f'<rect x="6" y="6" width="{w-12}" height="{h-12}" rx="10" fill="#fff" stroke="#7A878E" stroke-width="1.5"/>'
    b+=f'<text x="{w-22}" y="30" {FONT} font-size="18" font-style="italic" fill="#7A878E">Ω</text>'
    if 'out' in fill: b+=f'<g mask="url(#ma{name})"><rect x="6" y="6" width="{w-12}" height="{h-12}" rx="10" fill="{HL}" fill-opacity=".55" mask="url(#mb{name})"/></g>'
    if 'A' in fill: b+=f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="{HL}" fill-opacity=".55" mask="url(#mb{name})"/>'
    if 'B' in fill: b+=f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="{HL}" fill-opacity=".55" mask="url(#ma{name})"/>'
    if 'AB' in fill: b+=f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="{HL}" fill-opacity=".55" clip-path="url(#ca{name})"/>'
    b+=f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="none" stroke="{CA}" stroke-width="3"/><circle cx="{bx}" cy="{cy}" r="{r}" fill="none" stroke="{CB}" stroke-width="3"/>'
    fs=22 if len(names[0])<3 else 15
    b+=(f'<text x="{ax-r+4}" y="{cy-r+14}" {FONT} font-size="{fs}" font-weight="700" fill="{CA}">{names[0]}</text><text x="{bx+r-18}" y="{cy-r+14}" {FONT} font-size="{fs}" font-weight="700" fill="{CB}">{names[1]}</text>' if fs==22 else
          f'<text x="18" y="30" {FONT} font-size="{fs}" font-weight="700" fill="{CA}">{names[0]}</text><text x="{w-40}" y="30" {FONT} font-size="{fs}" font-weight="700" text-anchor="end" fill="{CB}">{names[1]}</text>')
    if vals:
        for (x,y),t in zip([(ax-36,cy+6),((ax+bx)/2,cy+6),(bx+36,cy+6),(40,h-22)],vals):
            b+=f'<text x="{x}" y="{y}" {FONT} font-size="17" font-weight="700" text-anchor="middle" fill="#1F2A30">{t}</text>'
    if label: b+=f'<text x="{w/2}" y="{h-14}" {FONT} font-size="16" font-weight="700" text-anchor="middle" fill="#1F2A30">{label}</text>'
    open(OUT+f't5_venn_{name}.svg','w').write(svg(w,h,d+b))
def venn3(name,vals,title='',names=('A','B','C')):
    # vals: dict con claves A,B,C,AB,AC,BC,ABC,out
    w,h=420,360; P={'A':(160,140),'B':(260,140),'C':(210,225)}; r=92
    b=f'<rect x="6" y="6" width="{w-12}" height="{h-12}" rx="10" fill="#fff" stroke="#7A878E" stroke-width="1.5"/>'
    b+=f'<text x="{w-24}" y="32" {FONT} font-size="18" font-style="italic" fill="#7A878E">Ω</text>'
    for k,c in zip('ABC',[CA,CB,CC]):
        x,y=P[k];b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-width="3"/>'
    fs=22 if len(names[0])<3 else 14
    b+=f'<text x="14" y="34" {FONT} font-size="{fs}" font-weight="700" fill="{CA}">{names[0]}</text><text x="{w-40}" y="56" {FONT} font-size="{fs}" font-weight="700" text-anchor="end" fill="{CB}">{names[1]}</text><text x="14" y="{h-40}" {FONT} font-size="{fs}" font-weight="700" fill="{CC}">{names[2]}</text>'
    pos={'A':(120,120),'B':(300,120),'C':(210,280),'AB':(210,100),'AC':(150,205),'BC':(270,205),'ABC':(210,170),'out':(370,320)}
    for k,(x,y) in pos.items():
        if k in vals: b+=f'<text x="{x}" y="{y}" {FONT} font-size="18" font-weight="700" text-anchor="middle" fill="#1F2A30">{vals[k]}</text>'
    if title: b+=f'<text x="{w/2}" y="{h-12}" {FONT} font-size="14" text-anchor="middle" fill="#4F5D65">{title}</text>'
    open(OUT+f't5_venn3_{name}.svg','w').write(svg(w,h,b))
def tree(name,root,branches,leaf_label):
    # branches: [(nombre, p, [(hoja, p_cond)]...)]
    n=sum(len(x[2]) for x in branches); w,h=640,max(200,74*n+40)
    b=f'<rect width="{w}" height="{h}" fill="#fff"/>'
    ys=[];y0=40
    for br in branches:
        ys.append([y0+74*i for i in range(len(br[2]))]);y0+=74*len(br[2])
    rx,ry=40,h/2
    b+=f'<circle cx="{rx}" cy="{ry}" r="6" fill="#1F2A30"/><text x="{rx}" y="{ry-14}" {FONT} font-size="14" text-anchor="middle" fill="#4F5D65">{root}</text>'
    for (nm,p,leaves),ly in zip(branches,ys):
        my=sum(ly)/len(ly);mx=230
        b+=f'<line x1="{rx}" y1="{ry}" x2="{mx}" y2="{my}" stroke="{CA}" stroke-width="2.5"/>'
        b+=f'<text x="{(rx+mx)/2}" y="{(ry+my)/2-8}" {FONT} font-size="17" font-weight="700" text-anchor="middle" fill="{CA}">{p}</text>'
        b+=f'<rect x="{mx-4}" y="{my-15}" width="{12+9*len(nm)}" height="30" rx="8" fill="#E6EDFC"/><text x="{mx+4}" y="{my+6}" {FONT} font-size="16" font-weight="700" fill="#1F2A30">{nm}</text>'
        for (lf,pc,res),yy in zip(leaves,ly):
            sx=mx+20+9*len(nm);ex=450
            b+=f'<line x1="{sx}" y1="{my}" x2="{ex}" y2="{yy}" stroke="{CB}" stroke-width="2"/>'
            b+=f'<text x="{(sx+ex)/2}" y="{(my+yy)/2-7}" {FONT} font-size="16" font-weight="700" text-anchor="middle" fill="{CB}">{pc}</text>'
            b+=f'<text x="{ex+8}" y="{yy+5}" {FONT} font-size="17" font-weight="700" fill="#1F2A30">{lf}</text>'
            if res: b+=f'<text x="{ex+8}" y="{yy+23}" {FONT} font-size="15" fill="#4F5D65">{res}</text>'
    open(OUT+f't5_arbol_{name}.svg','w').write(svg(w,h,b))
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    venn2('union',{'A','B','AB'},'A ∪ B: A, B o los dos')
    venn2('inter',{'AB'},'A ∩ B: A y B a la vez')
    venn2('comp',{'B','out'},'Ā: todo lo que no es A')
    venn2('dif',{'A'},'A \\ B: A pero no B')
    venn2('form',set(),'',['5','3','3','9'],('Liderazgo (A)','Negociación (B)'))
    venn3('ej8',{'A':'2','B':'27','C':'0','AB':'54','AC':'0','BC':'5','ABC':'6','out':'6'},'Ejercicio 8 (en %)',('Universitarios (A)','Fijos (B)','40-50 años (C)'))
    venn3('ej9',{'A':'1','B':'1','C':'8','AB':'7','AC':'4','BC':'6','ABC':'3','out':'970'},'Ejercicio 9 (de cada 1000 unidades)')
    tree('entrevista','Candidato',[('E (experiencia)','0,6',[('Supera','0,8','0,6 · 0,8 = 0,48'),('No supera','0,2','0,6 · 0,2 = 0,12')]),('Ē (sin experiencia)','0,4',[('Supera','0,3','0,4 · 0,3 = 0,12'),('No supera','0,7','0,4 · 0,7 = 0,28')])],'')
    print('ok')
