"""Comprobaciones y prácticas del Tema 5 -> checks_t5.json (se mezcla en GUIA_DATA.checks por id de apartado)"""
import json
def num(q,ans,dec=4,alts=(),explain='',data=None,tol=None):
    d={'type':'num','q':q,'ans':ans,'dec':dec,'alts':[list(a) for a in alts],'explain':explain,'data':data}
    if tol is not None:d['tol']=tol
    return d
def mc(q,opts,ok,explain,why=None,data=None): return {'type':'mc','q':q,'opts':opts,'ok':ok,'explain':explain,'why':why or {},'data':data}
C={}
C['experimentos-aleatorios-y-sucesos']=[
 mc('¿Cuál de estos es un experimento aleatorio?',['Soltar una piedra y ver si cae','Elegir un empleado al azar y mirar su contrato','Sumar 2 + 2'],1,'No sabemos el resultado antes de hacerlo: es aleatorio.',{'0':'Siempre cae: es determinista.','2':'Siempre da 4: es determinista.'}),
 mc('Al lanzar un dado, el suceso «sale un 7» es…',['Elemental','Seguro','Imposible'],2,'No puede pasar nunca: es el suceso imposible, ∅.')]
C['operaciones-con-sucesos-y-diagramas-de-venn']=[
 mc('«Ha recibido formación en liderazgo o en negociación» es…',['A ∪ B','A ∩ B','Ā'],0,'«O» (una, otra o las dos) es la unión.',{'1':'La intersección es «las dos a la vez».','2':'Eso sería «no tiene liderazgo».'}),
 mc('Según De Morgan, «no tiene ninguna de las dos formaciones» es lo mismo que…',['El complementario de A ∩ B','El complementario de A ∪ B','A ∩ B'],1,'Ninguna = lo contrario de «alguna» (de la unión): Ā ∩ B̄ = complementario de A ∪ B.')]
C['la-probabilidad-y-sus-reglas-básicas']=[
 num('P(A) = 0,5, P(B) = 0,4 y P(A ∩ B) = 0,1. ¿Cuánto vale P(A ∪ B)?',0.8,2,[(0.9,'Te falta restar la intersección: se ha contado dos veces.')],'0,5 + 0,4 − 0,1 = 0,8.'),
 num('Con esos mismos datos, ¿probabilidad de que no pase ninguno de los dos?',0.2,2,[(0.8,'Eso es «alguno». «Ninguno» es 1 − «alguno».')],'1 − 0,8 = 0,2 (De Morgan).')]
C['probabilidad-condicionada']=[
 num('De 40 personas, 10 hablan alemán (B) y 4 de ellas también francés (A). ¿P(A | B)?',0.4,2,[(0.1,'Eso es P(A ∩ B) = 4/40. Al condicionar a B, divides solo entre los 10 de B.')],'Zoom en los 10 que hablan alemán: 4 de 10 = 0,4.'),
 mc('P(A | B) se lee…',['La probabilidad de A sabiendo que ha pasado B','La probabilidad de B sabiendo que ha pasado A','La probabilidad de A y B a la vez'],0,'Lo que va detrás de la barra (B) es lo que ya sabemos: el grupo.')]
C['sucesos-independientes']=[
 mc('P(A) = 0,5, P(B) = 0,4 y P(A ∩ B) = 0,2. ¿Son independientes?',['Sí, porque 0,5 · 0,4 = 0,2','No, porque P(A ∩ B) no es 0','No se puede saber'],0,'P(A) · P(B) = 0,2 = P(A ∩ B): independientes.',{'1':'Eso confunde independientes con incompatibles.'}),
 mc('Si A y B son incompatibles (y con probabilidad positiva), entonces…',['Son independientes','No son independientes','P(A ∩ B) = P(A) · P(B)'],1,'Si son incompatibles, saber que pasó A te dice que B no pasó: sí se influyen. P(A ∩ B) = 0, que no es P(A) · P(B).')]
C['teorema-de-la-probabilidad-total']=[
 num('El 70 % de los empleados es de oficina y el 30 % de planta. Se forman el 20 % de los de oficina y el 50 % de los de planta. ¿Probabilidad de que un empleado al azar se forme?',0.29,2,[(0.35,'Has hecho la media simple (0,2 + 0,5)/2. Cada grupo pesa según su tamaño: 0,7 · 0,2 + 0,3 · 0,5.'),(0.7,'Has sumado los porcentajes de formación. Hay que multiplicar cada uno por el tamaño de su grupo.')],'0,7 · 0,2 + 0,3 · 0,5 = 0,14 + 0,15 = 0,29.')]
C['teorema-de-bayes']=[
 num('Con los datos anteriores (0,29 se forma), si un empleado se ha formado, ¿probabilidad de que sea de planta?',0.5172,4,[(0.15,'Eso es el camino (planta y se forma). Falta dividir entre la total, 0,29.'),(0.5,'Esa es P(se forma | planta). Bayes pide al revés: P(planta | se forma).')],'0,15 / 0,29 = 0,5172.'),
 mc('En el teorema de Bayes, el denominador es…',['Siempre 1','La probabilidad total del resultado','La probabilidad del grupo'],1,'Se divide entre la suma de todos los caminos que acaban en ese resultado: la probabilidad total.')]
C['problemas-con-tres-sucesos-el-venn-paso-a-paso']=[
 num('P(A ∩ B) = 0,20 y P(A ∩ B ∩ C) = 0,05. ¿Probabilidad de A y B pero no C?',0.15,2,[(0.25,'Hay que restar el centro, no sumarlo.')],'Zona de dos = intersección de dos − centro = 0,20 − 0,05 = 0,15.'),
 mc('¿Por dónde se empieza a rellenar un Venn de tres sucesos?',['Por fuera','Por las zonas de un solo suceso','Por el centro (A ∩ B ∩ C)'],2,'Siempre de dentro afuera: centro, zonas de dos, zonas de uno y fuera.')]
C['comprueba-que-sabes-hacer-tema-5']=[
 num('P(A) = 0,6. ¿P(Ā)?',0.4,2,[],'1 − 0,6 = 0,4.'),
 num('P(A ∩ B) = 0,12 y P(B) = 0,3. ¿P(A | B)?',0.4,2,[(0.036,'Has multiplicado. La condicionada divide: 0,12 / 0,3.')],'0,12 / 0,3 = 0,4.'),
 num('Dos grupos: 40 % y 60 %. Probabilidad de éxito: 0,5 en el primero y 0,2 en el segundo. ¿Probabilidad total de éxito?',0.32,2,[(0.35,'Media simple. Pondera: 0,4 · 0,5 + 0,6 · 0,2.')],'0,20 + 0,12 = 0,32.'),
 num('Con los datos anteriores, si hubo éxito, ¿probabilidad de que sea del primer grupo?',0.625,3,[(0.2,'Ese es el camino. Divide entre la total, 0,32.')],'0,20 / 0,32 = 0,625.')]
# ---- Prácticas (datos en el enunciado del apartado)
C['práctica-9.-reglas-básicas-y-probabilidad-condicionada']=[
 num('P(T): probabilidad de que teletrabaje.',0.6,2,[(120,'Escribe la probabilidad, no el número de personas: 120 de 200.')],'120 / 200 = 0,6.'),
 num('P(T ∪ H): que teletrabaje o tenga hijos.',0.75,2,[(1.0,'Te falta restar los 50 que tienen las dos cosas.')],'(120 + 80 − 50) / 200 = 150/200 = 0,75.'),
 num('Que no cumpla ninguna de las dos.',0.25,2,[],'1 − 0,75 = 0,25 (50 personas fuera de los círculos).'),
 num('Que solo teletrabaje (sin hijos menores de 12).',0.35,2,[(0.6,'Eso es todo T. «Solo T» resta los 50 del centro.')],'(120 − 50)/200 = 70/200 = 0,35.'),
 num('P(H | T): de los que teletrabajan, ¿qué parte tiene hijos?',0.4167,4,[(0.25,'Eso es P(T ∩ H) = 50/200. Al condicionar a T se divide entre los 120 de T.'),(0.625,'Eso es P(T | H) = 50/80. El grupo es T (detrás de la barra).')],'50 / 120 = 0,4167.'),
 mc('¿Son independientes teletrabajar y tener hijos?',['Sí','No'],1,'P(T) · P(H) = 0,6 · 0,4 = 0,24, y P(T ∩ H) = 50/200 = 0,25. No coinciden: no son independientes (aunque por muy poco).')]
C['práctica-10.-probabilidad-total-y-bayes']=[
 num('Probabilidad de que una pieza salga defectuosa.',0.035,3,[(0.0433,'Media simple de 0,02, 0,03 y 0,08. Cada turno pesa según su % de piezas.')],'0,5 · 0,02 + 0,3 · 0,03 + 0,2 · 0,08 = 0,010 + 0,009 + 0,016 = 0,035.'),
 num('Si una pieza es defectuosa, ¿probabilidad de que sea del turno de noche?',0.4571,4,[(0.016,'Ese es el camino (noche y defectuosa). Divide entre la total, 0,035.'),(0.08,'Esa es P(defectuosa | noche). Bayes pide al revés.')],'0,016 / 0,035 = 0,4571.'),
 num('Si una pieza es defectuosa, ¿probabilidad de que sea del turno de mañana?',0.2857,4,[],'0,010 / 0,035 = 0,2857.'),
 num('Si una pieza NO es defectuosa, ¿probabilidad de que sea del turno de mañana?',0.5078,4,[(0.5,'Esa es la proporción del turno de mañana antes de saber nada. Con «no defectuosa»: 0,5 · 0,98 / 0,965.')],'P(no defectuosa) = 1 − 0,035 = 0,965. Camino: 0,5 · 0,98 = 0,49. Bayes: 0,49 / 0,965 = 0,5078.')]
C['práctica-11.-tres-sucesos-con-diagrama-de-venn']=[
 num('Probabilidad de que hable inglés y francés, pero no alemán.',0.12,2,[(0.15,'Eso es I ∩ F entero. Resta el centro (3 %).')],'15 − 3 = 12 % → 0,12.'),
 num('Probabilidad de que solo hable inglés.',0.38,2,[(0.45,'Resta también la zona inglés-alemán (7 %).')],'60 − 12 − 7 − 3 = 38 % → 0,38.'),
 num('Probabilidad de que hable algún idioma de los tres.',0.73,2,[],'Suma de los 7 trozos de dentro: 3 + 12 + 7 + 2 + 38 + 8 + 3 = 73 %. Con la fórmula: 60 + 25 + 15 − 15 − 10 − 5 + 3 = 73.'),
 num('Probabilidad de que no hable ninguno.',0.27,2,[],'100 − 73 = 27 % → 0,27.'),
 num('Probabilidad de que hable exactamente dos idiomas.',0.21,2,[(0.24,'Has sumado también el centro: eso son tres idiomas.')],'12 + 7 + 2 = 21 % → 0,21.')]
json.dump(C,open('/home/claude/xl3/checks_t5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in C.values()),'preguntas en',len(C),'apartados')
