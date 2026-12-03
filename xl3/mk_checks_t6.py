"""Comprobaciones y prácticas del Tema 6 -> checks_t6.json (se mezcla en GUIA_DATA.checks por id de apartado)"""
import json
from math import comb, exp, sqrt, erf


def num(q, ans, dec=4, alts=(), explain='', data=None, tol=None):
    d = {'type': 'num', 'q': q, 'ans': ans, 'dec': dec, 'alts': [list(a) for a in alts], 'explain': explain, 'data': data}
    if tol is not None:
        d['tol'] = tol
    return d


def mc(q, opts, ok, explain, why=None, data=None):
    return {'type': 'mc', 'q': q, 'opts': opts, 'ok': ok, 'explain': explain, 'why': why or {}, 'data': data}


# Comprobación de las cuentas (si algo no cuadra, el script se para)
def tabla(z): return round(0.5 * (1 + erf(round(z, 2) / sqrt(2))), 4)
def bi(n, p, x): return comb(n, x) * p ** x * (1 - p) ** (n - x)
def po(l, x): return exp(-l) * l ** x / [1, 1, 2, 6, 24, 120][x]


assert round(bi(8, .2, 2), 4) == 0.2936 and round(.8 ** 8, 4) == 0.1678
assert round(comb(5, 2) * comb(7, 2) / comb(12, 4), 4) == 0.4242
assert round(po(4, 0), 4) == 0.0183 and round(po(4, 3), 4) == 0.1954 and round(1 - po(4, 0) - po(4, 1), 4) == 0.9084 and round(po(2, 2), 4) == 0.2707
assert tabla(1.5) == 0.9332 and round(tabla(1) - (1 - tabla(0.5)), 4) == 0.5328
assert round(bi(6, .5, 3), 4) == 0.3125 and round(po(5, 1), 4) == 0.0337 and round(bi(4, .3, 0), 4) == 0.2401

C = {}
C['qué-es-una-variable-aleatoria'] = [
    mc('«Número de reclamaciones que recibe una empresa en un mes» es una variable…', ['Discreta', 'Continua'], 0, 'Se cuenta (0, 1, 2…): discreta.'),
    mc('«Tiempo que tarda un empleado en completar una tarea» es una variable…', ['Discreta', 'Continua'], 1, 'Se mide (puede valer 12,4 minutos): continua.'),
    mc('X = número de despidos en un año. «Más de 3 despidos» se escribe…', ['P(X ≥ 3)', 'P(X > 3), que es lo mismo que P(X ≥ 4)', 'P(X ≤ 3)'], 1,
       '«Más de 3» deja fuera el 3: 4, 5, 6… En una discreta, P(X > 3) = P(X ≥ 4).', {'0': 'El símbolo con raya incluye el 3, y «más de 3» no lo incluye.', '2': 'Ese símbolo corresponde a «como mucho 3».'}),
    mc('«Como mucho 2» quiere decir…', ['0, 1 o 2', '2, 3, 4…', '0 o 1'], 0, '«Como mucho», «como máximo», «a lo sumo» y «hasta» incluyen el número y todos los valores inferiores: P(X ≤ 2).',
       {'1': 'Eso es «al menos 2».', '2': 'Eso es «menos de 2»: el 2 no entra.'})]
C['variables-discretas-tabla-media-y-varianza'] = [
    num('X = días de baja de un empleado al mes: P(X = 0) = 0,6; P(X = 1) = 0,3; P(X = 2) = 0,1. ¿Media?', 0.5, 2, [(1.0, 'Has hecho la media de 0, 1 y 2 sin pesos. Multiplica cada valor por su probabilidad.')],
        '0 · 0,6 + 1 · 0,3 + 2 · 0,1 = 0,5 días.'),
    num('Con esa misma tabla, ¿varianza?', 0.45, 2, [(0.7, 'Eso es la media de los cuadrados. Réstale la media al cuadrado: 0,7 − 0,25.'), (0.2, 'Has restado la media sin elevar al cuadrado.')],
        'Media de los cuadrados: 0 + 1 · 0,3 + 4 · 0,1 = 0,7. Varianza: 0,7 − 0,5² = 0,45.'),
    num('Con esa misma tabla, F(1), la probabilidad acumulada hasta 1.', 0.9, 2, [(0.3, 'Eso es P(X = 1). F(1) acumula P(0) + P(1).')], '0,6 + 0,3 = 0,9.')]
C['variables-continuas-la-probabilidad-es-un-área'] = [
    num('Un autobús pasa en un momento al azar entre 0 y 10 minutos (uniforme). ¿Probabilidad de esperar más de 7 minutos?', 0.3, 2, [(0.7, 'Eso es esperar 7 minutos o menos. «Más de 7» es el trozo de 7 a 10.')],
        'Altura 1/10 = 0,1. Trozo de 7 a 10: 3 · 0,1 = 0,3.'),
    mc('En una variable continua, la probabilidad de «menos de 5» y la de «5 o menos»…', ['Son iguales', 'Se diferencian en P(X = 5)', 'No se pueden comparar'], 0,
       'Un punto no tiene área: P(X = 5) = 0. En las continuas, la rayita no cambia nada.', {'1': 'Es verdad, pero P(X = 5) vale 0 en una continua, así que son iguales.'})]
C['contar-grupos-factorial-y-número-combinatorio'] = [
    num('¿Cuántos comités de 3 personas se pueden formar con 8 personas?', 56, 0, [(336, 'Eso es 8 · 7 · 6: cuenta el orden. Divide entre 3! = 6.')], '8 · 7 · 6 / (3 · 2 · 1) = 336 / 6 = 56.'),
    num('¿De cuántas formas se pueden ordenar 5 candidatos en una lista?', 120, 0, [], '5! = 5 · 4 · 3 · 2 · 1 = 120.')]
C['bernoulli-y-binomial'] = [
    num('Se lanzan 6 monedas. Probabilidad de exactamente 3 caras.', 0.3125, 4, [(0.5, 'Has puesto p. Usa la fórmula: C(6,3) · 0,5³ · 0,5³ = 20/64.'), (0.0156, 'Te falta el combinatorio C(6,3) = 20.')],
        'Bi(6; 0,5): 20 · 0,5⁶ = 20/64 = 0,3125.'),
    num('X ~ Bi(20; 0,3). ¿Cuál es su media?', 6, 1, [(4.2, 'Eso es la varianza, n · p · q.')], 'n · p = 20 · 0,3 = 6.'),
    num('Cada nómina tiene un error con probabilidad 0,3. Con 4 nóminas, ¿probabilidad de que ninguna tenga error?', 0.2401, 4, [(0.0081, 'Eso es 0,3⁴: que todas tengan error.'), (0.7599, 'Eso es «al menos una con error».')],
        'Ninguna = todas bien: 0,7⁴ = 0,2401.')]
C['hipergeométrica-elegir-sin-devolver'] = [
    mc('De 10 candidatos, 4 tienen experiencia. Se eligen 3 sin repetir. El número con experiencia sigue…', ['Una binomial Bi(3; 0,4)', 'Una hipergeométrica con N = 10, n = 3 y D = 4', 'Una Poisson'], 1,
       'Grupo pequeño y sin devolver: hipergeométrica.', {'0': 'N = 10 es menor que 50: no se puede aproximar por la binomial.'}),
    num('Con esos datos, probabilidad de que exactamente 1 tenga experiencia.', 0.5, 2, [(0.432, 'Eso sale con la binomial. Sin devolver: C(4,1) · C(6,2) / C(10,3).')],
        'C(4,1) · C(6,2) / C(10,3) = 4 · 15 / 120 = 0,5.')]
C['geométrica-fracasos-hasta-el-primer-éxito'] = [
    num('La probabilidad de cerrar una venta en cada llamada es 0,2. ¿Probabilidad de cerrar la primera venta en la tercera llamada?', 0.128, 3, [(0.1024, 'Has puesto 3 fracasos. Tercera llamada = 2 fracasos y luego éxito.'), (0.008, 'Te falta multiplicar por los fracasos (0,8²).')],
        '2 fracasos y un éxito: 0,8² · 0,2 = 0,128.'),
    num('Con p = 0,2, ¿número medio de fracasos antes del primer éxito?', 4, 1, [(5, 'Eso es el número medio de intentos (incluye el éxito). La geométrica cuenta fracasos: q/p.')], 'q / p = 0,8 / 0,2 = 4.')]
C['poisson-sucesos-en-un-intervalo-de-tiempo'] = [
    num('Llegan de media 5 currículos al día. ¿Probabilidad de que llegue exactamente 1 en un día?', 0.0337, 4, [(0.2, 'Eso es 1/5. Usa la fórmula: e⁻⁵ · 5¹ / 1!.')], 'e⁻⁵ · 5 = 0,0067 · 5 = 0,0337.'),
    num('Llegan de media 2 currículos por hora. En 3 horas, ¿qué λ usas?', 6, 0, [(2, 'Esa es la media en una hora. En 3 horas: 2 · 3.')], '2 por hora · 3 horas = 6.'),
    mc('En una Poisson(4), la varianza vale…', ['2', '4', '16'], 1, 'En la Poisson, la media y la varianza son las dos λ.', {'0': '2 es la desviación típica (raíz de 4).'})]
C['qué-modelo-uso-la-pregunta-clave'] = [
    mc('«De media hay 1,5 bajas por semana. ¿Probabilidad de 3 bajas en una semana?»', ['Binomial', 'Poisson', 'Normal'], 1, 'Media de sucesos por unidad de tiempo: Poisson(1,5).'),
    mc('«El 30 % de los empleados usa el comedor. Se eligen 15 al azar. ¿Probabilidad de que lo usen 5?»', ['Binomial', 'Hipergeométrica', 'Geométrica'], 0, 'Solo dan un porcentaje y un número de pruebas fijo: Bi(15; 0,3).',
       {'1': 'No te dicen cuántos hay en la población: solo un porcentaje.'}),
    mc('«Un comercial cierra el 10 % de las visitas. ¿Probabilidad de que la primera venta sea en la quinta visita?»', ['Binomial', 'Geométrica', 'Poisson'], 1, '«Hasta el primer éxito»: geométrica, con 4 fracasos antes.'),
    mc('«La edad de la plantilla tiene media 42 y desviación típica 9. ¿Qué porcentaje tiene más de 50?»', ['Poisson', 'Normal', 'Uniforme'], 1, 'Algo que se mide, con media y desviación típica: normal.')]
C['la-distribución-normal'] = [
    num('X ~ N(50, 10). Tipifica el valor 65: ¿cuánto vale z?', 1.5, 2, [(6.5, 'Te has olvidado de restar la media: (65 − 50) / 10.'), (15, 'Te falta dividir entre σ = 10.')], '(65 − 50) / 10 = 1,5.'),
    mc('Dos normales tienen media 100. Una tiene σ = 5 y la otra σ = 15. La de σ = 15…', ['Es más alta y estrecha', 'Es más baja y ancha', 'Está desplazada a la derecha'], 1,
       'Más desviación = datos más repartidos = campana más baja y más ancha. El centro no se mueve.')]
C['la-tabla-de-la-normal-paso-a-paso'] = [
    num('Normal estándar: área a la izquierda de 1,23.', 0.8907, 4, [], 'Fila 1,2, columna 0,03: 0,8907.'),
    num('Normal estándar: área a la derecha de 0,5.', 0.3085, 4, [(0.6915, 'Eso es el área a la izquierda. A la derecha: 1 − 0,6915.')], '1 − 0,6915 = 0,3085.'),
    num('Normal estándar: área a la izquierda de −2.', 0.0228, 4, [(0.9772, 'Eso es el área a la izquierda de 2. Con el negativo: 1 − 0,9772.')], 'Por simetría, el área a la izquierda de −2 es igual que la de la derecha de 2: 1 − 0,9772 = 0,0228.'),
    num('Normal estándar: área entre −1 y 1.', 0.6826, 4, [(0.8413, 'Eso es solo el área a la izquierda de 1. Falta restar la de −1, 0,1587.')], '0,8413 − 0,1587 = 0,6826.'),
    num('¿Qué z deja a su izquierda el 90 %? (dos decimales)', 1.28, 2, [(-1.28, 'Ese deja el 10 % a la izquierda.')], 'Lo más cercano a 0,90 en la tabla es 0,8997: fila 1,2, columna 0,08 → 1,28.', tol=0.01),
    num('X ~ N(100, 20). Probabilidad de que X sea 130 o menos.', 0.9332, 4, [(0.0668, 'Eso es la cola de la derecha.')], 'z = (130 − 100) / 20 = 1,5 → 0,9332.')]
C['otras-distribuciones-que-verás-en-el-tema-7'] = [
    mc('¿Cuál se parece a la normal estándar pero con colas más gruesas?', ['t de Student', 'Chi-cuadrado', 'F de Fisher-Snedecor'], 0, 'La t de Student es simétrica como la normal, con más probabilidad en los extremos.',
       {'1': 'La chi-cuadrado es asimétrica y solo toma valores positivos.', '2': 'La F es asimétrica y depende de dos grados de libertad.'})]
C['teorema-central-del-límite-y-aproximaciones-a-la-normal'] = [
    num('X ~ Bi(100; 0,5). Para aproximarla por la normal, ¿qué desviación típica usas?', 5, 1, [(25, 'Esa es la varianza. La desviación típica es su raíz.'), (50, 'Esa es la media.')], '√(100 · 0,5 · 0,5) = √25 = 5.'),
    num('Con esa aproximación, N(50, 5), probabilidad de más de 60.', 0.0228, 4, [(0.9772, 'Eso es «60 o menos». «Más de 60» es la cola de la derecha.')], 'z = (60 − 50) / 5 = 2 → 1 − 0,9772 = 0,0228.', tol=0.0005),
    mc('Una Poisson(25) se puede aproximar por…', ['N(25, 25)', 'N(25, 5)', 'No se puede: λ debe ser mayor que 30'], 1, 'λ = 25 es mayor que 10: N(λ, √λ) = N(25, 5).',
       {'0': 'El segundo número es la desviación típica: √25 = 5.', '2': 'La condición para la Poisson es λ mayor que 10 (la de n mayor que 30 es para la binomial).'})]
C['comprueba-que-sabes-hacer-tema-6'] = [
    mc('«Al menos 3» en una discreta incluye…', ['4, 5, 6…', '3, 4, 5…', '0, 1 y 2'], 1, 'El 3 se incluye: 3, 4, 5…'),
    num('X ~ Bi(5; 0,4). Probabilidad de al menos un éxito.', 0.9222, 4, [(0.0778, 'Eso es P(X = 0) = 0,6⁵. «Al menos uno» es su complementario.')], '1 − 0,6⁵ = 1 − 0,0778 = 0,9222.'),
    num('X ~ N(20, 4). Probabilidad de 26 o más.', 0.0668, 4, [(0.9332, 'Eso es «26 o menos».')], 'z = 6/4 = 1,5 → 1 − 0,9332 = 0,0668.')]

# ---- Prácticas ----
C['práctica-12.-binomial-e-hipergeométrica'] = [
    num('Primera parte. Probabilidad de que exactamente 2 de los 8 tengan plan de pensiones.', 0.2936, 4, [(0.0105, 'Te falta el combinatorio C(8,2) = 28.'), (0.2, 'Esa es p, la de una sola persona.')],
        'C(8,2) · 0,2² · 0,8⁶ = 28 · 0,04 · 0,2621 = 0,2936.'),
    num('Primera parte. Probabilidad de que ninguno lo tenga.', 0.1678, 4, [], '0,8⁸ = 0,1678.'),
    num('Primera parte. Probabilidad de que al menos uno lo tenga.', 0.8322, 4, [(0.1678, 'Eso es «ninguno». «Al menos uno» es 1 menos eso.')], '1 − 0,1678 = 0,8322.'),
    num('Primera parte. Número medio de trabajadores con plan, de los 8.', 1.6, 1, [], '8 · 0,2 = 1,6.'),
    num('Primera parte. Varianza.', 1.28, 2, [(1.6, 'Esa es la media. La varianza es n · p · q.')], '8 · 0,2 · 0,8 = 1,28.'),
    num('Segunda parte. Probabilidad de que en el comité haya exactamente 2 mujeres.', 0.4242, 4, [(0.3545, 'Has usado la binomial. Sin devolver y de un grupo de 12: hipergeométrica.')],
        'C(5,2) · C(7,2) / C(12,4) = 10 · 21 / 495 = 210/495 = 0,4242.'),
    num('Segunda parte. Probabilidad de que no haya ninguna mujer.', 0.0707, 4, [], 'C(5,0) · C(7,4) / C(12,4) = 1 · 35 / 495 = 0,0707.'),
    mc('Segunda parte. ¿Se podría aproximar por una binomial?', ['Sí', 'No'], 1, 'Haría falta que N fuera al menos 50 y al menos 10 · n = 40. Con N = 12 no se cumple.')]
C['práctica-13.-poisson-y-geométrica'] = [
    num('Primera parte. Probabilidad de que no llegue ninguna queja en una hora.', 0.0183, 4, [], 'e⁻⁴ = 0,0183.'),
    num('Primera parte. Probabilidad de exactamente 3 quejas en una hora.', 0.1954, 4, [(0.0183, 'Eso es P(0). Para 3: e⁻⁴ · 4³ / 3!.')], 'e⁻⁴ · 64 / 6 = 0,1954.'),
    num('Primera parte. Probabilidad de al menos 2 quejas en una hora.', 0.9084, 4, [(0.9817, 'Has restado solo P(0). «Al menos 2» = 1 − P(0) − P(1).')], '1 − e⁻⁴ − 4e⁻⁴ = 1 − 0,0183 − 0,0733 = 0,9084.'),
    num('Primera parte. Probabilidad de exactamente 2 quejas en media hora.', 0.2707, 4, [(0.1465, 'Has usado λ = 4. En media hora, λ = 2.')], 'λ = 2: e⁻² · 2² / 2! = 0,2707.'),
    num('Segunda parte. Probabilidad de que el primer candidato que acepta sea el tercero al que llaman.', 0.1406, 4, [(0.1055, 'Has puesto 3 rechazos. Tercer candidato = 2 rechazos y un sí.')],
        '0,75² · 0,25 = 0,1406.'),
    num('Segunda parte. Probabilidad de tener que llamar a más de 4 candidatos.', 0.3164, 4, [(0.6836, 'Eso es «4 o menos».')], 'Los 4 primeros rechazan: 0,75⁴ = 0,3164.'),
    num('Segunda parte. Número medio de rechazos antes del primer sí.', 3, 1, [(4, 'Eso es el número medio de llamadas (cuenta también el sí). Los rechazos: q/p.')], '0,75 / 0,25 = 3.')]
C['práctica-14.-la-normal-con-la-tabla'] = [
    num('Probabilidad de que un trabajador cobre menos de 1500 €.', 0.0668, 4, [(0.9332, 'Has olvidado el signo: z = −1,5, cola de la izquierda.')], 'z = (1500 − 1800) / 200 = −1,5 → 1 − 0,9332 = 0,0668.'),
    num('Probabilidad de que cobre más de 2100 €.', 0.0668, 4, [(0.9332, 'Eso es «menos de 2100».')], 'z = 1,5 → 1 − 0,9332 = 0,0668. Igual que el anterior, por simetría.'),
    num('Probabilidad de que cobre entre 1700 y 2000 €.', 0.5328, 4, [(0.1498, 'Has restado 0,8413 − 0,6915: el 1700 da z negativo (−0,5).')], 'z de −0,5 a 1: 0,8413 − (1 − 0,6915) = 0,8413 − 0,3085 = 0,5328.'),
    num('Salario a partir del cual está el 10 % mejor pagado (en €).', 2056, 0, [(1544, 'Ese es el 10 % peor pagado: el z es positivo, +1,28.')], 'z = 1,28 → 1800 + 1,28 · 200 = 2056 €.', tol=1),
    num('Según la regla del 95,45 %, ¿hasta qué salario llega ese 95,45 % central? (el límite de arriba, en €)', 2200, 0, [(2000, 'Eso es μ + σ. El 95,45 % llega a μ + 2σ.')], '1800 + 2 · 200 = 2200 €. El de abajo es 1400 €.')]

json.dump(C, open('/home/claude/xl3/checks_t6.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sum(len(v) for v in C.values()), 'preguntas en', len(C), 'apartados')
