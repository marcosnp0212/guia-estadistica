"""Comprobaciones y prácticas del Tema 7 -> checks_t7.json (se mezcla en GUIA_DATA.checks por id de apartado)"""
import json
from math import sqrt
from statistics import mean, stdev


def num(q, ans, dec=2, alts=(), explain='', tol=None):
    d = {'type': 'num', 'q': q, 'ans': ans, 'dec': dec, 'alts': [list(a) for a in alts], 'explain': explain, 'data': None}
    if tol is not None:
        d['tol'] = tol
    return d


def mc(q, opts, ok, explain, why=None):
    return {'type': 'mc', 'q': q, 'opts': opts, 'ok': ok, 'explain': explain, 'why': why or {}, 'data': None}


R = lambda v, d=2: round(v + 1e-12, d)
# ---- comprobación de las cuentas ----
assert R(85 - 1.96 * 2) == 81.08 and R(85 + 1.96 * 2) == 88.92 and R(85 + 2.575 * 2) == 90.15
h = [10, 14, 12, 9, 15, 13, 11, 12]
assert mean(h) == 12 and stdev(h) == 2
m = 2.365 * 2 / sqrt(8)
assert R(12 - m) == 10.33 and R(12 + m) == 13.67
se = sqrt(.3 * .7 / 400)
assert R(.3 - 1.96 * se, 4) == 0.2551 and R(.3 + 1.96 * se, 4) == 0.3449 and R(.3 + 1.645 * se, 4) == 0.3377
sp2 = (9 * 16 + 11 * 20) / 20
assert sp2 == 18.2
mg = 2.086 * sqrt(sp2) * sqrt(1 / 10 + 1 / 12)
assert R(5 - mg) == 1.19 and R(5 + mg) == 8.81
assert R(sqrt(.36 * .64 / 100), 3) == 0.048
assert R(6 + 1.96 * 1.5) == 8.94

C = {}
C['de-la-muestra-a-la-población'] = [
    mc('«La media de edad de todos los trabajadores del sector» es…', ['Un parámetro', 'Una estimación'], 0, 'Es de la población entera y no la conocemos: parámetro (μ).'),
    mc('«De 200 encuestados, el 35 % está satisfecho». Ese 35 % es…', ['Un parámetro', 'Una estimación'], 1, 'Sale de una muestra: es una estimación (p̂).'),
    mc('Dar un rango de valores con un nivel de confianza es…', ['Estimación puntual', 'Intervalo de confianza', 'Contraste de hipótesis'], 1, 'Un rango con su confianza es un intervalo de confianza.')]
C['estimadores-puntuales-media-varianza-y-proporción'] = [
    num('Datos 3, 5, 7. ¿Cuasivarianza?', 4, 2, [(2.67, 'Has dividido entre n = 3. La cuasivarianza divide entre n − 1 = 2.')], 'Media 5. Desviaciones al cuadrado: 4, 0, 4 → 8. 8 / 2 = 4.'),
    num('De 80 empleados, 28 tienen hijos. ¿Proporción muestral p̂?', 0.35, 2, [(28, 'Divide entre n: 28 / 80.')], '28 / 80 = 0,35.'),
    mc('En Excel, ¿qué función da la cuasidesviación típica?', ['DESVEST.P', 'DESVEST.M', 'VAR.P'], 1, 'DESVEST.M divide entre n − 1 (M de muestra).', {'0': 'DESVEST.P divide entre n.', '2': 'VAR.P es la varianza, y además divide entre n.'})]
C['qué-es-un-intervalo-de-confianza'] = [
    num('Para un intervalo al 90 %, ¿qué probabilidad buscas en la tabla (1 − α/2)?', 0.95, 2, [(0.9, 'Esa es la confianza. Lo que sobra (0,10) se reparte en dos colas: 1 − 0,05.'), (0.1, 'Eso es α.')], 'α = 0,10; α/2 = 0,05; 1 − α/2 = 0,95.'),
    num('¿Qué z corresponde a un 95 % de confianza?', 1.96, 2, [(1.645, 'Ese es el del 90 %.'), (2.575, 'Ese es el del 99 %.')], '1 − α/2 = 0,975 → z = 1,96.'),
    mc('Si pasamos de un 95 % a un 99 % de confianza, con la misma muestra, el intervalo…', ['Se estrecha', 'Se ensancha', 'No cambia'], 1, 'Más confianza = más margen = más ancho.'),
    mc('Si cuadruplicamos el tamaño de la muestra, el margen de error…', ['Se reduce a la mitad', 'Se reduce a la cuarta parte', 'No cambia'], 0, 'n está dentro de una raíz: √4 = 2, así que el margen se divide entre 2.',
       {'1': 'n va dentro de la raíz: el margen se divide entre √4 = 2, no entre 4.'}),
    mc('«IC al 95 % para la media = (7,2; 8,1)» quiere decir…', ['El 95 % de los empleados tiene un valor entre 7,2 y 8,1', 'Con un 95 % de confianza, la media de la población está entre 7,2 y 8,1', 'La media de la muestra está entre 7,2 y 8,1 con un 95 % de probabilidad'], 1,
       'El intervalo es para la media de la población, no para cada persona.', {'0': 'El intervalo habla de la media, no de los valores de cada persona.', '2': 'La media de la muestra la conocemos: es el centro del intervalo.'})]
C['la-tabla-de-la-t-de-student'] = [
    num('t con 12 grados de libertad que deja 0,975 a su izquierda.', 2.179, 3, [(2.16, 'Esa es la fila 13.'), (1.782, 'Esa es la columna 0,95.')], 'Fila 12, columna 0,975: 2,179.'),
    num('Muestra de 16 datos, IC al 99 %. ¿Qué t usas?', 2.947, 3, [(2.921, 'Esa es la fila 16. Los grados de libertad son n − 1 = 15.'), (2.602, 'Esa es la columna 0,99. Para el 99 % buscas 1 − α/2 = 0,995.')], 'Fila 15, columna 0,995: 2,947.'),
    mc('Con muchísimos datos (fila ∞), la t…', ['Es igual que la normal', 'Vale siempre 2', 'No se puede usar'], 0, 'La última fila coincide con los valores de la normal: 1,645; 1,96; 2,576.')]
C['intervalo-para-la-media-con-σ-conocida'] = [
    num('σ = 10, n = 25. ¿Error típico de la media?', 2, 2, [(0.4, 'Has dividido entre n. Es σ / √n = 10 / 5.')], '10 / √25 = 10 / 5 = 2.'),
    num('Con x̄ = 6, σ = 6 y n = 16, ¿límite superior del IC al 95 %?', 8.94, 2, [(7.5, 'Te falta multiplicar el error típico (1,5) por z = 1,96.'), (8.47, 'Has usado z = 1,645, que es del 90 %.')], 'Error típico 6 / 4 = 1,5. Margen 1,96 · 1,5 = 2,94. 6 + 2,94 = 8,94.'),
    num('σ = 4. ¿Cuántos datos hacen falta para un margen de 1 al 95 %?', 62, 0, [(61, 'Sale 61,47: hay que redondear siempre hacia arriba.')], '(1,96 · 4 / 1)² = 7,84² = 61,47 → 62.')]
C['intervalo-para-la-media-con-σ-desconocida'] = [
    mc('Te dan 12 datos de una muestra y nada más. Para el intervalo de la media usas…', ['z de la normal', 't con 11 grados de libertad', 't con 12 grados de libertad'], 1, 'No conoces σ: t con n − 1 = 11 g.l.', {'2': 'Los grados de libertad son n − 1.'}),
    num('n = 9, x̄ = 20, s = 3. ¿Límite inferior del IC al 95 %?', 17.69, 2, [(18.04, 'Has usado z = 1,96. Sin σ de la población es t con 8 g.l. = 2,306.'), (17.0, 'Te falta dividir s entre √n.')], 'Error típico 3 / 3 = 1. t(8; 0,975) = 2,306. 20 − 2,306 = 17,69.')]
C['intervalo-para-la-diferencia-de-dos-medias'] = [
    mc('IC al 95 % para μ₁ − μ₂ = (−2,1; 4,5). ¿Qué se concluye?', ['La media 1 es mayor', 'La media 2 es mayor', 'No hay pruebas de que sean distintas'], 2, 'El 0 está dentro del intervalo.'),
    mc('IC al 95 % para μ₁ − μ₂ = (−6,3; −1,2). ¿Qué se concluye?', ['La media 1 es mayor', 'La media 2 es mayor', 'No hay pruebas de que sean distintas'], 1, 'Todo el intervalo es negativo: μ₁ − μ₂ menor que 0, así que μ₂ es mayor.'),
    num('n₁ = 6, s₁² = 10; n₂ = 6, s₂² = 14 (cuasivarianzas). ¿Varianza combinada S_p²?', 12, 2, [(148, 'No eleves las cuasivarianzas al cuadrado.')], '(5 · 10 + 5 · 14) / 10 = 120 / 10 = 12.'),
    num('Con n₁ = 6 y n₂ = 6, ¿cuántos grados de libertad tiene la t?', 10, 0, [(11, 'Son n₁ + n₂ − 2.'), (12, 'Son n₁ + n₂ − 2.')], '6 + 6 − 2 = 10.')]
C['intervalo-para-una-proporción'] = [
    num('p̂ = 0,36 con n = 100. ¿Error típico? (3 decimales)', 0.048, 3, [(0.0023, 'Te falta la raíz: √(0,36 · 0,64 / 100).')], '√(0,36 · 0,64 / 100) = √0,002304 = 0,048.'),
    num('Con eso, ¿límite superior del IC al 95 %? (4 decimales)', 0.4541, 4, [(0.4390, 'Has usado 1,645 (90 %).')], '0,36 + 1,96 · 0,048 = 0,36 + 0,0941 = 0,4541.', tol=0.0002)]
C['qué-es-un-contraste-de-hipótesis'] = [
    mc('«¿Hay evidencia de que el absentismo medio es superior a 5 días?» H₁ es…', ['μ ≠ 5', 'μ > 5 (mayor que 5)', 'μ < 5 (menor que 5)'], 1, '«Superior» corresponde a «mayor que»: contraste unilateral.'),
    mc('«¿Difiere la satisfacción entre hombres y mujeres?» El contraste es…', ['Bilateral', 'Unilateral'], 0, '«Difiere» corresponde a «distinto de»: contraste bilateral.'),
    mc('¿Dónde va el signo igual?', ['En H₀', 'En H₁', 'En las dos'], 0, 'H₀ es la posición de partida y siempre lleva el igual.')]
C['los-dos-errores-α-y-el-p-valor'] = [
    mc('p-valor = 0,02 y α = 0,05. Decisión:', ['Se rechaza H₀', 'No se rechaza H₀'], 0, '0,02 es menor que 0,05: si el p es bajo, H₀ abajo.'),
    mc('p-valor = 0,12 y α = 0,05. Decisión:', ['Se rechaza H₀', 'No se rechaza H₀'], 1, '0,12 es mayor que 0,05: no hay pruebas suficientes.'),
    mc('Condenar a un inocente equivale a…', ['Error tipo I', 'Error tipo II', 'Una decisión correcta'], 0, 'Rechazar H₀ (inocente) cuando es verdad: tipo I.'),
    mc('α es…', ['La probabilidad de Error tipo I que aceptamos', 'La probabilidad de que H₀ sea verdad', 'El p-valor'], 0, 'α = P(Error tipo I), y se fija antes de ver los datos.'),
    mc('Si no se rechaza H₀…', ['Queda demostrado que H₀ es verdad', 'No hay pruebas suficientes contra H₀', 'Se demuestra H₁'], 1, 'No rechazar no es demostrar: como un «no culpable».')]
C['contrastar-con-un-intervalo-de-confianza'] = [
    mc('H₀: μ = 50 frente a H₁: μ ≠ 50. IC al 95 % = (46,2; 49,1). Con α = 0,05…', ['Se rechaza H₀', 'No se rechaza H₀'], 0, 'El 50 queda fuera del intervalo.'),
    mc('¿Se puede usar el IC bilateral para decidir H₁: μ > 50 (mayor que 50)?', ['Sí', 'No'], 1, 'Solo sirve para contrastes bilaterales. Para «mayor que» hace falta el p-valor.')]
C['los-contrastes-de-clase-uno-a-uno'] = [
    mc('p-valor = 0,045. ¿Con qué α se rechaza H₀?', ['Con 0,05 pero no con 0,01', 'Con 0,01 pero no con 0,05', 'Con los dos'], 0, '0,045 es menor que 0,05 pero mayor que 0,01.'),
    mc('Para comparar dos varianzas, el estadístico sigue una…', ['Normal', 't de Student', 'F de Fisher-Snedecor'], 2, 'Igualdad de varianzas → F, con n₁ − 1 y n₂ − 1 grados de libertad.')]
C['qué-intervalo-uso'] = [
    mc('Media, y te dicen «la desviación típica histórica es 4». Usas…', ['z', 't'], 0, 'σ de la población conocida → z.'),
    mc('Diferencia de medias con «varianzas desconocidas pero iguales». Usas…', ['z', 't con n₁ + n₂ − 2 g.l.', 't con n − 1 g.l.'], 1, 'Varianza combinada y t con n₁ + n₂ − 2.'),
    mc('Proporción de empleados que fuma. Usas…', ['z', 't'], 0, 'Las proporciones van siempre con z.')]
C['comprueba-que-sabes-hacer-tema-7'] = [
    num('IC al 99 %: ¿qué z?', 2.575, 3, [(1.96, 'Ese es el del 95 %.')], '1 − α/2 = 0,995 → 2,575 (2,576 con Excel).', tol=0.0011),
    mc('p-valor = 0,003, α = 0,01. Decisión:', ['Se rechaza H₀', 'No se rechaza H₀'], 0, '0,003 es menor que 0,01.')]

# ---- Prácticas ----
C['práctica-15.-intervalos-para-una-media'] = [
    num('Primera parte. Error típico de la media.', 2, 2, [(0.33, 'Has dividido entre n = 36. Es σ / √n = 12 / 6.')], '12 / √36 = 12 / 6 = 2.'),
    num('Primera parte. Límite inferior del IC al 95 %.', 81.08, 2, [(81.71, 'Has usado 1,645 (90 %).')], '85 − 1,96 · 2 = 85 − 3,92 = 81,08.'),
    num('Primera parte. Límite superior del IC al 95 %.', 88.92, 2, [], '85 + 3,92 = 88,92.'),
    num('Primera parte. Límite superior del IC al 99 %.', 90.15, 2, [(88.92, 'Ese es el del 95 %. Al 99 %, z = 2,575.')], '85 + 2,575 · 2 = 90,15.', tol=0.01),
    num('Primera parte. ¿Cuántos empleados harían falta para un margen de 2 minutos al 95 %?', 139, 0, [(138, 'Sale 138,3: hay que redondear hacia arriba.')], '(1,96 · 12 / 2)² = 11,76² = 138,3 → 139.'),
    num('Segunda parte. Media de la muestra.', 12, 2, [], '96 / 8 = 12.'),
    num('Segunda parte. Cuasidesviación típica s.', 2, 2, [(1.87, 'Has dividido entre n. La cuasi divide entre n − 1 = 7.'), (4, 'Eso es la cuasivarianza. s es su raíz.')], 'Desviaciones al cuadrado suman 28. 28 / 7 = 4. s = √4 = 2.'),
    num('Segunda parte. Valor de t para el IC al 95 %.', 2.365, 3, [(2.306, 'Esa es la fila 8. Los grados de libertad son n − 1 = 7.'), (1.96, 'Sin σ de la población se usa la t, no la z.')], 't con 7 g.l. y 0,975: 2,365.'),
    num('Segunda parte. Límite inferior del IC al 95 %.', 10.33, 2, [(10.61, 'Has usado z = 1,96. Va con t = 2,365.')], 'Error típico 2 / √8 = 0,7071. Margen 2,365 · 0,7071 = 1,672. 12 − 1,672 = 10,33.'),
    num('Segunda parte. Límite superior del IC al 95 %.', 13.67, 2, [], '12 + 1,672 = 13,67.')]
C['práctica-16.-una-proporción-y-una-diferencia-de-medias'] = [
    num('Primera parte. Proporción muestral.', 0.3, 2, [], '120 / 400 = 0,3.'),
    num('Primera parte. Límite inferior del IC al 95 % (4 decimales).', 0.2551, 4, [(0.2623, 'Has usado 1,645 (90 %).')], 'Error típico √(0,3 · 0,7 / 400) = 0,0229. Margen 1,96 · 0,0229 = 0,0449. 0,3 − 0,0449 = 0,2551.', tol=0.0002),
    num('Primera parte. Límite superior del IC al 95 % (4 decimales).', 0.3449, 4, [], '0,3 + 0,0449 = 0,3449.', tol=0.0002),
    num('Primera parte. Límite superior del IC al 90 % (4 decimales).', 0.3377, 4, [(0.3449, 'Ese es el del 95 %.')], '0,3 + 1,645 · 0,0229 = 0,3377.', tol=0.0002),
    num('Segunda parte. Varianza combinada S_p².', 18.2, 2, [(18, 'Es una media ponderada con n − 1: (9 · 16 + 11 · 20) / 20.'), (335.2, 'Las cuasivarianzas no se elevan al cuadrado.')], '(9 · 16 + 11 · 20) / (10 + 12 − 2) = 364 / 20 = 18,2.'),
    num('Segunda parte. Grados de libertad de la t.', 20, 0, [(22, 'Son n₁ + n₂ − 2.'), (21, 'Son n₁ + n₂ − 2.')], '10 + 12 − 2 = 20.'),
    num('Segunda parte. Límite inferior del IC al 95 % para μ_mañana − μ_tarde.', 1.19, 2, [], 'Error típico √18,2 · √(1/10 + 1/12) = 4,266 · 0,4282 = 1,827. Margen 2,086 · 1,827 = 3,81. 5 − 3,81 = 1,19.', tol=0.01),
    num('Segunda parte. Límite superior.', 8.81, 2, [], '5 + 3,81 = 8,81.', tol=0.01),
    mc('Segunda parte. ¿Hay diferencia de productividad entre turnos?', ['Sí: el de mañana tiene más productividad media', 'No hay pruebas de diferencia', 'Sí: el de tarde tiene más'], 0, 'El intervalo es todo positivo: el 0 no está dentro y μ_mañana − μ_tarde es mayor que 0.')]
C['práctica-17.-contrastes-de-hipótesis'] = [
    mc('Una consultora quiere probar que el salario medio del sector es superior a 1800 €. H₁ es…', ['μ ≠ 1800', 'μ > 1800 (mayor que)', 'μ < 1800 (menor que)'], 1, '«Superior» corresponde a «mayor que»: contraste unilateral.'),
    mc('Para ese contraste sale un p-valor de 0,03. Con α = 0,05…', ['Se rechaza H₀: hay evidencia de que el salario medio es mayor que 1800 €', 'No se rechaza H₀', 'Se demuestra que el salario medio es 1800 €'], 0, '0,03 es menor que 0,05.'),
    mc('Con el mismo p-valor (0,03) pero α = 0,01…', ['Se rechaza H₀', 'No se rechaza H₀'], 1, '0,03 es mayor que 0,01: con un α más exigente no hay pruebas suficientes.'),
    mc('Se quiere saber si el porcentaje de bajas difiere entre dos fábricas. H₁ es…', ['p₁ − p₂ ≠ 0', 'p₁ − p₂ > 0', 'p₁ − p₂ = 0'], 0, '«Difiere» corresponde a «distinto de»: contraste bilateral.', {'2': 'El igual va siempre en H₀.'}),
    mc('Para comparar el salario medio de dos departamentos sale un IC al 95 % para la diferencia de (−1,4; 3,2). Con α = 0,05…', ['Se rechaza H₀: los salarios medios son distintos', 'No se rechaza H₀: no hay pruebas de diferencia'], 1, 'El 0 está dentro del intervalo.'),
    mc('H₀: «el curso no mejora la productividad». Concluir que la mejora cuando en realidad no lo hace es…', ['Error tipo I', 'Error tipo II'], 0, 'Se rechaza H₀ siendo verdad: tipo I (condenar a un inocente).'),
    mc('¿Qué se puede hacer para que bajen a la vez la probabilidad de Error tipo I y la de tipo II?', ['Bajar α', 'Tomar una muestra más grande', 'Usar un contraste unilateral'], 1, 'Con la muestra fija, si baja uno sube el otro. Solo una muestra más grande baja los dos.',
       {'0': 'Si bajas α, baja el tipo I pero sube el tipo II.'})]

json.dump(C, open('/home/claude/xl3/checks_t7.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sum(len(v) for v in C.values()), 'preguntas en', len(C), 'apartados')
