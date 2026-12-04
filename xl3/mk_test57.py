"""Tests tipo test de los Temas 5, 6 y 7 (T5, T6, T7: 30 preguntas cada uno) y simulacro S5 (30 + 10).
Cada cifra se calcula aquí y se comprueba con assert. Salida: sim_test57.json (se fusiona en build_web.py)."""
import json, math
from math import comb, exp, sqrt

def f(x, d=4):
    s = f'{x:.{d}f}'.replace('.', ',')
    return s
PHI = {0.5: 0.6915, 0.8: 0.7881, 1.0: 0.8413, 1.2: 0.8849, 1.3: 0.9032, 1.5: 0.9332, 2.0: 0.9772}
def phi(z):
    return PHI[abs(z)] if z >= 0 else 1 - PHI[abs(z)]

OUT = {}
def mk(sid, intro, minutes):
    L = []; OUT[sid] = {'tests': L, 'cortas': [], 'intro': intro, 'min': minutes}
    def Q(tema, q, right, wrong, exp_, where):
        assert len(wrong) == 3 and right not in wrong, q
        k = len(L) % 4  # la correcta va rotando de posición
        opts = wrong[:k] + [right] + wrong[k:]
        L.append({'tema': tema, 'q': q, 'opts': opts, 'ok': k, 'exp': exp_, 'where': where})
    return Q

# ---------------- Tema 5 ----------------
Q = mk('T5', 'Test del Tema 5: 30 preguntas tipo test (A, B, C o D), unos 45 minutos. Papel, boli y calculadora. Al entregar ves la nota y la explicación de cada pregunta.', 45)
Q(5, 'Se lanza un dado. ¿Probabilidad de sacar un número mayor que 4?', '0,3333', ['0,5', '0,6667', '0,1667'], 'Mayor que 4 son el 5 y el 6: 2 casos de 6 → 2/6 = 0,3333.', '5.3')
Q(5, 'P(A) = 0,35. ¿Cuánto vale la probabilidad de que no ocurra A?', '0,65', ['0,35', '1,35', '0,1225'], 'Complementario: 1 − 0,35 = 0,65.', '5.3')
Q(5, '«No ocurre ninguno de los dos sucesos» corresponde a:', 'El complementario de A ∪ B', ['A ∩ B', 'El complementario de A ∩ B', 'A ∪ B'], '«Ninguno» es lo contrario de «alguno», y «alguno» es la unión.', '5.2')
Q(5, '«Ocurre al menos uno de los dos sucesos» corresponde a:', 'A ∪ B', ['A ∩ B', 'El complementario de A ∪ B', 'A − B'], '«Al menos uno» incluye que ocurra A, B o los dos: es la unión.', '5.2')
Q(5, 'A y B son incompatibles, con P(A) = 0,2 y P(B) = 0,45. P(A ∪ B) vale:', '0,65', ['0,09', '0,56', '0,25'], 'Incompatibles: la intersección vale 0 y las probabilidades se suman: 0,2 + 0,45 = 0,65.', '5.3')
a, b, ab = 0.5, 0.3, 0.1
Q(5, 'P(A) = 0,5, P(B) = 0,3 y P(A ∩ B) = 0,1. P(A ∪ B) vale:', f(a+b-ab, 1), ['0,8', '0,15', '0,9'], 'Regla de la adición: 0,5 + 0,3 − 0,1 = 0,7. Sin restar la intersección saldría 0,8.', '5.3')
Q(5, 'Con los mismos datos (P(A) = 0,5, P(B) = 0,3, P(A ∩ B) = 0,1), la probabilidad de que no ocurra ninguno es:', f(1-(a+b-ab), 1), ['0,7', '0,9', '0,2'], 'Ninguno = 1 − alguno = 1 − 0,7 = 0,3.', '5.3')
Q(5, 'Con los mismos datos, P(A | B) vale:', f(ab/b), ['0,2', '0,1', '0,5'], 'P(A | B) = P(A ∩ B)/P(B) = 0,1/0,3 = 0,3333. La condición, B, va en el denominador.', '5.4')
Q(5, 'Con los mismos datos, P(B | A) vale:', f(ab/a, 1), ['0,3333', '0,1', '0,05'], 'P(B | A) = 0,1/0,5 = 0,2. Ahora la condición es A.', '5.4')
assert abs(a*b-0.15) < 1e-9
Q(5, 'Con los mismos datos, ¿son A y B independientes?', 'No, porque P(A) · P(B) = 0,15 y P(A ∩ B) = 0,1', ['Sí, porque P(A ∩ B) no vale 0', 'Sí, porque P(A) · P(B) = 0,15', 'No, porque son incompatibles'], 'Independientes exige P(A ∩ B) = P(A) · P(B). 0,15 es distinto de 0,1. No son incompatibles: la intersección no es 0.', '5.5')
Q(5, 'Dos sucesos con probabilidad mayor que 0 son incompatibles. Entonces:', 'No pueden ser independientes', ['Son siempre independientes', 'Su intersección vale 1', 'Su unión vale 0'], 'Si son incompatibles, P(A ∩ B) = 0, pero P(A) · P(B) es mayor que 0: no se cumple la independencia.', '5.5')
Q(5, 'P(A) = 0,4 y P(B | A) = 0,25. P(A ∩ B) vale:', f(0.4*0.25, 1), ['0,65', '0,625', '0,15'], 'Regla del producto: P(A ∩ B) = P(A) · P(B | A) = 0,4 · 0,25 = 0,1.', '5.4')
Q(5, 'A y B son independientes, con P(A) = 0,3 y P(B) = 0,6. P(A ∩ B) vale:', f(0.3*0.6, 2), ['0,9', '0,5', '0,3'], 'Independientes: se multiplican. 0,3 · 0,6 = 0,18.', '5.5')
Q(5, 'A y B son independientes, con P(A) = 0,3 y P(B) = 0,6. P(A | B) vale:', '0,3', ['0,18', '0,6', '0,5'], 'Si son independientes, saber B no cambia la probabilidad de A: P(A | B) = P(A) = 0,3.', '5.5')
# tabla 150 empleados
M, Mp, H, Hp = 90, 36, 60, 12; N = M+H; P_ = Mp+Hp
assert N == 150 and P_ == 48
CT = '150 empleados: 90 mujeres (36 con jornada parcial) y 60 hombres (12 con jornada parcial).'
Q(5, CT+' Probabilidad de que un empleado tenga jornada parcial:', f(P_/N, 2), ['0,24', '0,40', '0,20'], '48 de 150 tienen jornada parcial: 48/150 = 0,32.', '5.3')
Q(5, CT+' De las mujeres, ¿qué probabilidad hay de que tengan jornada parcial?', f(Mp/M, 1), ['0,24', '0,75', '0,6'], 'La condición es «mujer»: 36/90 = 0,4.', '5.4')
Q(5, CT+' Un empleado tiene jornada parcial. ¿Probabilidad de que sea mujer?', f(Mp/P_, 2), ['0,40', '0,60', '0,24'], 'La condición es «jornada parcial»: 36/48 = 0,75.', '5.4')
Q(5, CT+' Probabilidad de ser mujer y tener jornada parcial:', f(Mp/N, 2), ['0,40', '0,75', '0,60'], 'Intersección: 36 de los 150 → 36/150 = 0,24. No hay condición: se divide entre el total.', '5.4')
pt = 0.55*0.06 + 0.45*0.01
assert abs(pt-0.0375) < 1e-9
Q(5, 'El 55 % de la plantilla está en producción y el 45 % en oficinas. Tiene un accidente al año el 6 % de producción y el 1 % de oficinas. Probabilidad de que un trabajador tenga un accidente:', f(pt), ['0,035', '0,07', '0,033'], 'Probabilidad total: 0,55 · 0,06 + 0,45 · 0,01 = 0,033 + 0,0045 = 0,0375. 0,035 es la media simple, que no tiene en cuenta el tamaño de cada grupo.', '5.6')
Q(5, 'Con los datos anteriores, un trabajador ha tenido un accidente. Probabilidad de que sea de producción:', f(0.033/pt, 2), ['0,55', '0,06', '0,12'], 'Bayes: rama de producción entre la total: 0,033/0,0375 = 0,88.', '5.7')
Q(5, 'En un diagrama de árbol:', 'A lo largo de cada rama se multiplica y se suman las ramas que terminan igual', ['A lo largo de cada rama se suma y se multiplican las ramas que terminan igual', 'Se suman todas las probabilidades del árbol', 'Se multiplican todas las probabilidades del árbol'], 'Las dos reglas del árbol: multiplicar a lo largo de la rama; sumar las ramas que acaban en el mismo resultado.', '5.6')
p3 = 0.5*0.02 + 0.3*0.03 + 0.2*0.05
assert abs(p3-0.029) < 1e-9
PR = 'Tres proveedores: A suministra el 50 % de las piezas, B el 30 % y C el 20 %. Son defectuosas el 2 % de A, el 3 % de B y el 5 % de C.'
Q(5, PR+' Probabilidad de que una pieza sea defectuosa:', f(p3, 3), ['0,033', '0,1', '0,01'], '0,5 · 0,02 + 0,3 · 0,03 + 0,2 · 0,05 = 0,01 + 0,009 + 0,01 = 0,029. 0,033 es la media simple de los tres porcentajes.', '5.6')
Q(5, PR+' Una pieza es defectuosa. Probabilidad de que sea de C:', f(0.01/p3), ['0,2', '0,05', '0,01'], 'Bayes: 0,01/0,029 = 0,3448. Es mayor que el 20 % inicial porque C tiene más defectos.', '5.7')
Q(5, PR+' La probabilidad a priori de que una pieza sea de C es:', '0,2', ['0,3448', '0,05', '0,01'], 'A priori es antes de saber nada del resultado: el 20 % de las piezas viene de C.', '5.7')
Q(5, 'En Excel, la formación A está en B2:B51 y la B en C2:C51, con «SI» o «NO», para 50 empleados. ¿Qué fórmula da P(A ∩ B)?', '=CONTAR.SI.CONJUNTO(B2:B51;"SI";C2:C51;"SI")/50', ['=CONTAR.SI(B2:B51;"SI")/50', '=CONTAR.SI(B2:C51;"SI")/50', '=CONTAR.SI.CONJUNTO(B2:B51;"SI";C2:C51;"SI")'], 'CONTAR.SI.CONJUNTO cuenta los que cumplen las dos condiciones; luego se divide entre el total. Sin dividir sale un número de personas, no una probabilidad.', '5.3')
Q(5, 'En Excel, P(grupo) está en B2:B3 y P(resultado | grupo) en C2:C3. ¿Qué fórmula da la probabilidad total?', '=SUMAPRODUCTO(B2:B3;C2:C3)', ['=SUMA(B2:C3)', '=PROMEDIO(C2:C3)', '=PRODUCTO(B2:C3)'], 'SUMAPRODUCTO multiplica cada P(grupo) por su P(resultado | grupo) y suma: es la probabilidad total.', '5.6')
Q(5, 'P(A) = 0,6 y P(A ∩ B) = 0,25. La probabilidad de «A pero no B» es:', f(0.6-0.25, 2), ['0,85', '0,25', '0,15'], 'Solo A = P(A) − P(A ∩ B) = 0,6 − 0,25 = 0,35.', '5.2')
Q(5, 'El suceso «A − B» (diferencia) significa:', 'Ocurre A pero no B', ['Ocurre B pero no A', 'No ocurre ninguno', 'Ocurren los dos'], 'La diferencia A − B son los casos de A que no están en B.', '5.2')
Q(5, 'En un Venn de tres sucesos, P(A ∩ B) = 0,12 y P(A ∩ B ∩ C) = 0,04. La zona «A y B, pero no C» vale:', f(0.12-0.04, 2), ['0,16', '0,12', '0,04'], 'Zona de dos = pareja − centro = 0,12 − 0,04 = 0,08.', '5.8')
Q(5, '¿Cuándo coincide la probabilidad total con la media simple de los porcentajes de cada grupo?', 'Cuando todos los grupos tienen el mismo tamaño', ['Siempre', 'Nunca', 'Cuando los porcentajes son pequeños'], 'La probabilidad total es una media ponderada por el tamaño de cada grupo. Solo coincide con la media simple si los grupos pesan lo mismo.', '5.6')

# ---------------- Tema 6 ----------------
Q = mk('T6', 'Test del Tema 6: 30 preguntas tipo test (A, B, C o D), unos 45 minutos. Papel, boli, calculadora y la tabla de la normal (6.11). Al entregar ves la nota y la explicación de cada pregunta.', 45)
Q(6, '¿Cuál de estas variables es continua?', 'El salario mensual de un trabajador', ['El número de hijos', 'El número de bajas en un año', 'El número de candidatos que aprueban'], 'El salario se mide; las demás se cuentan.', '6.1')
Q(6, 'Una Bi(100; 0,2) se puede aproximar por una normal. ¿Cuál?', 'N(20, 4)', ['N(20, 16)', 'N(100, 0,2)', 'N(20, 0,2)'], 'Media n · p = 20. Desviación típica √(n · p · (1 − p)) = √16 = 4. En N(μ, σ) va la desviación típica, no la varianza.', '6.13')
Q(6, 'X es discreta y toma valores 0, 1, 2… «Más de 4» incluye:', '5, 6, 7…', ['4, 5, 6…', '0, 1, 2, 3, 4', '0, 1, 2, 3'], '«Más de 4» no incluye el 4: empieza en el 5.', '6.1')
Q(6, '«X toma como mucho el valor 2» se escribe:', 'P(X ≤ 2)', ['P(X < 2)', 'P(X ≥ 2)', 'P(X > 2)'], '«Como mucho 2» incluye el 2: menor o igual que 2.', '6.1')
tab = {0: 0.3, 1: 0.4, 2: 0.2, 3: 0.1}
TB = 'X toma los valores 0, 1, 2 y 3 con probabilidades 0,3; 0,4; 0,2 y 0,1.'
Q(6, TB+' P(X ≥ 1) vale:', f(1-tab[0], 1), ['0,4', '0,3', '0,1'], 'Al menos 1 = todo menos el 0: 1 − 0,3 = 0,7.', '6.2')
mu = sum(k*v for k, v in tab.items()); assert abs(mu-1.1) < 1e-9
Q(6, TB+' Su media es:', '1,1', ['1,5', '1', '0,25'], '0 · 0,3 + 1 · 0,4 + 2 · 0,2 + 3 · 0,1 = 1,1. 1,5 es la media de los valores sin ponderar.', '6.2')
Q(6, TB+' P(X > 1) vale:', f(tab[2]+tab[3], 1), ['0,7', '0,6', '0,2'], 'Más de 1 = 2 y 3: 0,2 + 0,1 = 0,3.', '6.2')
Q(6, 'X toma los valores 0, 1 y 2 con probabilidades 0,25, 0,5 y p. ¿Cuánto vale p?', '0,25', ['0,5', '0,75', '1'], 'Las probabilidades suman 1: p = 1 − 0,25 − 0,5 = 0,25.', '6.2')
Q(6, 'En una variable continua, P(X = 3) vale:', '0', ['1', '0,5', 'Depende de la media'], 'Un punto no tiene área: la probabilidad de un valor exacto es 0.', '6.3')
Q(6, 'El retraso de un tren es uniforme entre 0 y 20 minutos. Probabilidad de que esté entre 5 y 9 minutos:', f(4/20, 1), ['0,45', '0,25', '0,05'], 'Longitud del tramo entre longitud total: (9 − 5)/20 = 0,2.', '6.3')
assert comb(8, 3) == 56
Q(6, 'C(8, 3) vale:', '56', ['24', '336', '512'], '8 · 7 · 6/(3 · 2 · 1) = 336/6 = 56. 336 es sin dividir entre 3!.', '6.4')
Q(6, 'El 12 % de los trabajadores de un sector está afiliado a un sindicato. Se eligen 25 al azar; X = número de afiliados. X sigue una:', 'Bi(25; 0,12)', ['Poisson con λ = 12', 'Hipergeométrica', 'Normal N(25; 0,12)'], 'Número fijo de personas y un porcentaje: binomial con n = 25 y p = 0,12.', '6.9')
Q(6, 'X sigue una Bi(5; 0,4). P(X = 0) vale:', f(0.6**5), ['0,0102', '0', '0,4'], 'Ninguno: (1 − 0,4)⁵ = 0,6⁵ = 0,0778. 0,0102 es 0,4⁵ (todos éxitos).', '6.5')
v = comb(5, 2)*0.4**2*0.6**3; assert abs(v-0.3456) < 1e-9
Q(6, 'X sigue una Bi(5; 0,4). P(X = 2) vale:', f(v), ['0,0346', '0,16', '0,4'], 'C(5, 2) · 0,4² · 0,6³ = 10 · 0,16 · 0,216 = 0,3456. 0,0346 es sin el combinatorio.', '6.5')
Q(6, 'X sigue una Bi(5; 0,4). Su media es:', '2', ['0,4', '1,2', '5'], 'Media n · p = 5 · 0,4 = 2. 1,2 es la varianza (n · p · (1 − p)).', '6.5')
Q(6, 'X sigue una Bi(20; 0,1). Su varianza es:', f(20*0.1*0.9, 1), ['2', '0,9', '0,09'], 'n · p · (1 − p) = 20 · 0,1 · 0,9 = 1,8. 2 es la media.', '6.5')
Q(6, 'Cada nómina tiene error con probabilidad 0,2. Se revisan 6. Probabilidad de que al menos una tenga error:', f(1-0.8**6), ['0,2621', '0,000064', '1,2'], 'Al menos una = 1 − ninguna = 1 − 0,8⁶ = 1 − 0,2621 = 0,7379.', '6.5')
Q(6, 'De un equipo de 12 personas, 5 son mujeres. Se eligen 3 sin reemplazamiento. El número de mujeres elegidas sigue una:', 'Hipergeométrica', ['Binomial', 'Geométrica', 'Poisson'], 'Grupo pequeño, sin devolver, y se sabe cuántas mujeres hay: hipergeométrica.', '6.6')
Q(6, 'La probabilidad de que un candidato acepte una oferta es 0,3. Probabilidad de que el primero que acepta sea el tercero al que se llama:', f(0.7**2*0.3, 3), ['0,027', '0,1029', '0,9'], 'Geométrica: dos rechazos y una aceptación: 0,7² · 0,3 = 0,147. 0,1029 serían tres rechazos (cuarto candidato).', '6.7')
Q(6, 'Llegan de media 12 correos por hora (Poisson). Para calcular probabilidades en 10 minutos se usa:', 'λ = 2', ['λ = 12', 'λ = 10', 'λ = 120'], '10 minutos son 1/6 de hora: 12/6 = 2.', '6.8')
Q(6, 'X sigue una Poisson con λ = 2. P(X = 0) vale:', f(exp(-2)), ['0,2707', '0,8647', '0'], 'P(0) = e elevado a −2 = 0,1353.', '6.8')
v = 1.5*exp(-1.5)
Q(6, 'X sigue una Poisson con λ = 1,5. P(X = 1) vale:', f(v), ['0,2231', '1,5', '0,5578'], 'e elevado a −1,5 · 1,5¹/1! = 0,2231 · 1,5 = 0,3347.', '6.8')
Q(6, 'X sigue una Poisson con λ = 3. Su varianza es:', '3', ['9', '1,73', '0,33'], 'En la Poisson, media y varianza valen λ.', '6.8')
Q(6, 'X sigue una N(60, 8). El valor tipificado de x = 72 es:', '1,5', ['12', '0,67', '−1,5'], 'z = (72 − 60)/8 = 1,5.', '6.10')
Q(6, 'X sigue una N(60, 8). P(X < 72) vale:', f(phi(1.5)), ['0,0668', '0,5', '0,4332'], 'z = 1,5. Área a la izquierda: lectura directa, 0,9332.', '6.11')
Q(6, 'X sigue una N(60, 8). P(X > 52) vale:', f(1-phi(-1.0)), ['0,1587', '0,5', '0,3413'], 'z = −1. El área a la derecha de −1 es igual al área a la izquierda de 1: 0,8413.', '6.11')
v = phi(2.0)-phi(-1.0); assert abs(v-0.8185) < 1e-9
Q(6, 'X sigue una N(60, 8). P(52 < X < 76) vale:', f(v), ['0,9772', '0,6826', '0,1587'], 'z de 52: −1; z de 76: 2. Tabla del mayor menos tabla del menor: 0,9772 − 0,1587 = 0,8185.', '6.11')
Q(6, 'Las puntuaciones siguen una N(500, 100). ¿Qué puntuación deja el 90 % por debajo?', f(500+1.28*100, 0), ['372', '590', '501,28'], 'El 90 % a la izquierda corresponde a z = 1,28: 500 + 1,28 · 100 = 628. 372 sería con z negativo.', '6.11')
Q(6, 'X sigue una N(50, 5). ¿Entre qué valores está el 99,73 % central de los datos?', '35 y 65', ['45 y 55', '40 y 60', '47,5 y 52,5'], 'Media más y menos tres desviaciones típicas: 50 ± 15.', '6.10')
Q(6, 'En Excel, ¿qué fórmula da P(X ≤ 2) en una Bi(10; 0,3)?', '=DISTR.BINOM.N(2;10;0,3;VERDADERO)', ['=DISTR.BINOM.N(2;10;0,3;FALSO)', '=DISTR.BINOM.N(10;2;0,3;VERDADERO)', '=1-DISTR.BINOM.N(2;10;0,3;VERDADERO)'], '«Como mucho 2» es la acumulada: VERDADERO. Con FALSO sería solo el 2; la última es «más de 2».', '6.5')

# ---------------- Tema 7 ----------------
Q = mk('T7', 'Test del Tema 7: 30 preguntas tipo test (A, B, C o D), unos 45 minutos. Papel, boli, calculadora y las tablas de la normal (6.11) y de la t (7.4). El intervalo para la diferencia de dos medias no entra. Al entregar ves la nota y la explicación de cada pregunta.', 45)
Q(7, 'En una muestra, x̄ es:', 'Un estimador de la media de la población μ', ['La media de la población', 'La desviación típica de la muestra', 'Un parámetro de la población'], 'x̄ se calcula con la muestra y sirve para estimar μ, que es desconocido.', '7.2')
d = [3, 7, 8]; m = sum(d)/3; s2 = sum((x-m)**2 for x in d)/2; assert s2 == 7
Q(7, 'Datos de una muestra: 3, 7 y 8. La cuasivarianza vale:', '7', ['4,67', '14', '2,65'], 'Media 6. Desviaciones al cuadrado: 9, 1 y 4 → 14. 14/(3 − 1) = 7. 4,67 es dividir entre n.', '7.2')
Q(7, 'En la calculadora, la cuasidesviación típica es la tecla:', 'sx', ['σx', 'x̄', 'Σx'], 'sx divide entre n − 1 (cuasidesviación); σx divide entre n.', '7.2')
Q(7, 'De 150 trabajadores encuestados, 45 teletrabajan. La proporción muestral es:', '0,3', ['45', '0,45', '0,15'], 'p̂ = 45/150 = 0,3.', '7.2')
Q(7, 'El valor de z para un intervalo al 90 % es:', '1,645', ['1,28', '1,96', '2,575'], 'Al 90 %, α = 0,1 y se busca 1 − α/2 = 0,95: z = 1,645. 1,28 deja el 90 % a la izquierda (una sola cola).', '7.3')
Q(7, 'Para un intervalo al 95 %, en la tabla de la normal se busca el área:', '0,975', ['0,95', '0,05', '0,025'], 'α = 0,05 se reparte entre dos colas: se busca 1 − 0,025 = 0,975, que da z = 1,96.', '7.3')
Q(7, 'En un intervalo al 99 %, α vale:', '0,01', ['0,99', '0,005', '0,1'], 'α = 1 − confianza = 1 − 0,99 = 0,01.', '7.3')
Q(7, 'En un intervalo al 90 %, 1 − α/2 vale:', '0,95', ['0,90', '0,05', '0,995'], 'α = 0,1; α/2 = 0,05; 1 − 0,05 = 0,95.', '7.3')
Q(7, 'Se conoce la desviación típica de la población. Para el intervalo de la media se usa:', 'z', ['t con n − 1 grados de libertad', 't con n grados de libertad', 'Depende del tamaño de la media'], 'σ de la población conocida → normal (z).', '7.5')
Q(7, 'Muestra de 16 datos, σ desconocida. Los grados de libertad de la t son:', '15', ['16', '14', '17'], 'Para una media, n − 1 = 15.', '7.4')
Q(7, 'Con 15 grados de libertad, el valor de t para un intervalo al 95 % es:', '2,131', ['1,753', '2,602', '1,96'], 'Fila 15, columna 0,975 de la tabla de la t: 2,131. 1,753 es la columna 0,95.', '7.4')
mg = 1.96*10/sqrt(25); assert abs(mg-3.92) < 1e-9
Q(7, 'σ = 10, n = 25 y x̄ = 70. El IC al 95 % para la media es:', '(66,08; 73,92)', ['(66,71; 73,29)', '(69,22; 70,78)', '(50,40; 89,60)'], 'Error típico 10/√25 = 2. Margen 1,96 · 2 = 3,92. La segunda opción es al 90 %; la tercera usa σ/n; la cuarta no divide σ.', '7.5')
mg = 1.645*2
Q(7, 'Mismos datos (σ = 10, n = 25, x̄ = 70). El IC al 90 % es:', '(66,71; 73,29)', ['(66,08; 73,92)', '(64,85; 75,15)', '(68,36; 71,65)'], 'Margen 1,645 · 2 = 3,29. Al 90 % el intervalo es más estrecho que al 95 %.', '7.5')
Q(7, 'Un IC para la media es (40,2; 45,8). La estimación y el margen de error son:', 'Estimación 43 y margen 2,8', ['Estimación 43 y margen 5,6', 'Estimación 40,2 y margen 5,6', 'Estimación 45,8 y margen 2,8'], 'La estimación es el centro: (40,2 + 45,8)/2 = 43. El margen es la mitad del ancho: 5,6/2 = 2,8.', '7.3')
Q(7, 'Si el tamaño de la muestra se multiplica por 4, el margen de error:', 'Se reduce a la mitad', ['Se reduce a la cuarta parte', 'Se duplica', 'No cambia'], 'El error típico divide entre √n, y √4 = 2.', '7.3')
Q(7, 'Con la misma muestra, un intervalo al 99 % comparado con uno al 95 % es:', 'Más ancho', ['Más estrecho', 'Igual', 'De centro distinto'], 'Más confianza exige más margen. El centro (la estimación) no cambia.', '7.3')
mg = 2.131*8/sqrt(16); assert abs(mg-4.262) < 1e-9
Q(7, 'n = 16, x̄ = 50 y cuasidesviación s = 8. El IC al 95 % para la media es:', '(45,74; 54,26)', ['(46,08; 53,92)', '(46,49; 53,51)', '(45,47; 54,53)'], 'σ desconocida → t con 15 g.l. = 2,131. Error típico 8/4 = 2. Margen 4,262. Con 1,96 saldría la segunda opción.', '7.6')
et = sqrt(0.4*0.6/150); assert abs(et-0.04) < 1e-9
Q(7, 'De 150 encuestados, 60 están a favor. El IC al 95 % para la proporción es:', '(0,3216; 0,4784)', ['(0,3342; 0,4658)', '(0,3984; 0,4016)', '(32,16; 47,84)'], 'p̂ = 0,4; error típico √(0,4 · 0,6/150) = 0,04; margen 1,96 · 0,04 = 0,0784. La segunda es al 90 %.', '7.8')
n = (2.575*5/1)**2; assert 165 < n < 166
Q(7, 'σ = 5. ¿Cuántos datos hacen falta para un margen de error de 1 al 99 %?', '166', ['165', '97', '13'], 'n = (2,575 · 5/1)² = 165,77, y se redondea al entero superior: 166. 97 sería al 95 %.', '7.5')
Q(7, 'Un IC al 95 % para la media significa que:', 'Con ese método, 95 de cada 100 intervalos contienen la media de la población', ['El 95 % de los datos de la muestra está dentro', 'La media de la muestra está dentro con probabilidad 0,95', 'La media de la población vale el 95 % del centro'], 'El 95 % es la fiabilidad del método. La media de la muestra está siempre en el centro.', '7.3')
Q(7, 'En un contraste, la hipótesis nula H₀:', 'Siempre contiene la igualdad', ['Es lo que se quiere demostrar', 'Nunca contiene la igualdad', 'Depende de α'], 'H₀ es la posición de partida, con la igualdad. Lo que se quiere demostrar va en H₁.', '7.9')
Q(7, '«¿Hay evidencia de que el salario medio supera los 1500 €?». H₁ es:', 'μ > 1500', ['μ = 1500', 'μ ≠ 1500', 'μ < 1500'], '«Supera» → mayor que. Es un contraste unilateral.', '7.9')
Q(7, '«¿La proporción de bajas difiere del 10 %?». El contraste es:', 'Bilateral', ['Unilateral a la derecha', 'Unilateral a la izquierda', 'No se puede plantear'], '«Difiere» → distinto de: bilateral.', '7.9')
Q(7, 'p-valor = 0,02 y α = 0,05. La decisión es:', 'Se rechaza H₀', ['No se rechaza H₀', 'Se acepta H₀', 'No se puede decidir'], '0,02 es menor que 0,05: se rechaza H₀.', '7.10')
Q(7, 'p-valor = 0,07 y α = 0,05. La decisión es:', 'No se rechaza H₀', ['Se rechaza H₀', 'Se acepta H₁', 'H₀ es verdadera'], '0,07 es mayor que 0,05: no se rechaza H₀. Nunca se escribe «H₀ es verdadera».', '7.10')
Q(7, 'El error de tipo II consiste en:', 'No rechazar H₀ cuando es falsa', ['Rechazar H₀ cuando es verdadera', 'Rechazar H₀ cuando es falsa', 'Elegir mal α'], 'Tipo II: absolver a un culpable. Tipo I: condenar a un inocente.', '7.10')
Q(7, 'La probabilidad de cometer un error de tipo I es:', 'α', ['1 − α', 'El p-valor', '0,5'], 'α es la probabilidad de rechazar H₀ siendo verdadera que se está dispuesto a aceptar.', '7.10')
Q(7, 'El IC al 95 % para la media es (2,1; 3,4). En el contraste bilateral H₀: μ = 3 con α = 0,05:', 'No se rechaza H₀, porque 3 está dentro del intervalo', ['Se rechaza H₀, porque 3 no es el centro', 'Se rechaza H₀, porque el intervalo es estrecho', 'No se puede decidir con un intervalo'], 'Si el valor de H₀ está dentro del intervalo, no se rechaza.', '7.11')
Q(7, 'Un intervalo de confianza NO sirve para decidir un contraste:', 'Unilateral («mayor que», «menor que»)', ['Bilateral', 'Con α = 0,05', 'Para una proporción'], 'El intervalo deja α/2 en cada cola: solo equivale a un contraste bilateral.', '7.11')
Q(7, 'En Excel, =INTERVALO.CONFIANZA.NORM(0,05;10;25) devuelve:', 'El margen de error al 95 %', ['El intervalo completo', 'El valor de z', 'La media'], 'Solo da el margen (3,92). El intervalo es la media menos y más ese valor.', '7.5')

# ---------------- Simulacro S5 ----------------
Q = mk('S5', None, 90)
OUT['S5']['intro'] = None  # usa el texto estándar del examen (30 + 10, 90 min)
Q(5, 'Una caja tiene 4 bolas blancas y 6 negras. Se saca una al azar. Probabilidad de que sea blanca:', '0,4', ['0,6', '0,6667', '0,25'], '4 favorables de 10 posibles: 0,4. 0,6667 sería 4/6 (blancas entre negras).', '5.3')
Q(5, 'P(A) = 0,7, P(B) = 0,4 y P(A ∪ B) = 0,8. P(A ∩ B) vale:', f(0.7+0.4-0.8, 1), ['1,1', '0,28', '0,1'], '0,8 = 0,7 + 0,4 − P(A ∩ B) → P(A ∩ B) = 0,3.', '5.3')
Q(5, 'Con los mismos datos, P(B | A) vale:', f(0.3/0.7), ['0,75', '0,3', '0,12'], 'P(B | A) = 0,3/0,7 = 0,4286. 0,75 sería P(A | B).', '5.4')
Q(5, 'Con los mismos datos, ¿son independientes?', 'No: P(A) · P(B) = 0,28, distinto de 0,3', ['Sí: P(A ∩ B) no vale 0', 'Sí: 0,7 · 0,4 = 0,28', 'No: son incompatibles'], 'Se comprueba con el producto: 0,28 frente a 0,3.', '5.5')
Q(5, 'Con los mismos datos, probabilidad de que ocurra exactamente uno de los dos:', f(0.8-0.3, 1), ['0,8', '0,3', '0,2'], 'Exactamente uno = alguno − los dos = 0,8 − 0,3 = 0,5.', '5.2')
CT = 'De 80 personas, 50 tienen grado universitario (30 de ellas hablan inglés) y 30 no lo tienen (6 hablan inglés).'
Q(5, CT+' Probabilidad de que una persona hable inglés:', f(36/80, 2), ['0,375', '0,60', '0,20'], '30 + 6 = 36 de 80: 0,45.', '5.3')
Q(5, CT+' Una persona habla inglés. Probabilidad de que tenga grado:', f(30/36), ['0,60', '0,375', '0,45'], 'La condición es «habla inglés»: 30/36 = 0,8333. 0,60 sería P(inglés | grado).', '5.4')
pt = 0.3*0.4 + 0.7*0.1; assert abs(pt-0.19) < 1e-9
Q(5, 'El 30 % de los candidatos llega por recomendación y el 70 % por un portal de empleo. Se contrata al 40 % de los recomendados y al 10 % de los del portal. Probabilidad de que un candidato sea contratado:', f(pt, 2), ['0,25', '0,50', '0,12'], '0,3 · 0,4 + 0,7 · 0,1 = 0,12 + 0,07 = 0,19. 0,25 es la media simple.', '5.6')
Q(5, 'Con los datos anteriores, un candidato ha sido contratado. Probabilidad de que llegara por recomendación:', f(0.12/pt), ['0,30', '0,40', '0,12'], 'Bayes: 0,12/0,19 = 0,6316.', '5.7')
Q(5, 'En Excel, P(grupo) está en B2:B4 y P(resultado | grupo) en C2:C4. La probabilidad total es:', '=SUMAPRODUCTO(B2:B4;C2:C4)', ['=SUMA(C2:C4)', '=PROMEDIO(C2:C4)', '=B2*C2'], 'SUMAPRODUCTO suma las tres ramas. =B2*C2 es solo una rama.', '5.6')
Q(6, 'Una empresa recibe de media 3 camiones al día. X = camiones en un día. X sigue una:', 'Poisson', ['Binomial', 'Hipergeométrica', 'Normal'], 'Una media por unidad de tiempo: Poisson con λ = 3.', '6.9')
Q(6, 'X toma los valores 1, 2, 3 y 4 con probabilidades 0,1; 0,2; 0,3 y 0,4. Su media es:', '3', ['2,5', '1', '0,25'], '0,1 + 0,4 + 0,9 + 1,6 = 3. 2,5 es la media sin ponderar.', '6.2')
v = 8*0.25*0.75**7
Q(6, 'X sigue una Bi(8; 0,25). P(X = 1) vale:', f(v), ['0,0334', '0,25', '0,1001'], 'C(8, 1) · 0,25 · 0,75⁷ = 8 · 0,25 · 0,1335 = 0,2670. 0,0334 es sin el combinatorio.', '6.5')
Q(6, 'X sigue una Bi(8; 0,25). P(al menos un éxito) vale:', f(1-0.75**8), ['0,1001', '0,2670', '2'], '1 − 0,75⁸ = 1 − 0,1001 = 0,8999.', '6.5')
Q(6, 'Llegan de media 5 consultas por hora (Poisson). Probabilidad de que no llegue ninguna en 24 minutos:', f(exp(-2)), ['0,0067', '0,2707', '0,4'], '24 minutos son 0,4 horas: λ = 5 · 0,4 = 2. P(0) = e elevado a −2 = 0,1353. 0,0067 usa λ = 5.', '6.8')
Q(6, 'X sigue una N(70, 10). P(X > 83) vale:', f(1-phi(1.3)), ['0,9032', '0,13', '0,4032'], 'z = 1,3. Área a la derecha: 1 − 0,9032 = 0,0968.', '6.11')
v = 2*phi(0.8)-1; assert abs(v-0.5762) < 1e-9
Q(6, 'X sigue una N(70, 10). P(62 < X < 78) vale:', f(v), ['0,7881', '0,2119', '0,8'], 'z = −0,8 y 0,8. 0,7881 − 0,2119 = 0,5762.', '6.11')
Q(6, 'X sigue una N(70, 10). ¿Qué valor deja el 1 % más alto por encima?', f(70+2.33*10, 1), ['46,7', '72,33', '95,75'], 'El 99 % queda a la izquierda: z = 2,33. 70 + 2,33 · 10 = 93,3.', '6.11')
Q(6, 'Una Bi(400; 0,5) se aproxima por:', 'N(200, 10)', ['N(200, 100)', 'N(400; 0,5)', 'N(200, 20)'], 'Media 400 · 0,5 = 200. Desviación √(400 · 0,5 · 0,5) = √100 = 10.', '6.13')
Q(6, 'En Excel, el valor que deja el 90 % por debajo en una N(70, 10) es:', '=INV.NORM(0,9;70;10)', ['=DISTR.NORM.N(0,9;70;10;VERDADERO)', '=INV.NORM(0,1;70;10)', '=INV.NORM.ESTAND(0,9)'], 'INV.NORM pide la probabilidad de la izquierda, la media y la desviación. La última da solo el z.', '6.11')
d = [5, 9, 13]; m = 9; s = sqrt(sum((x-m)**2 for x in d)/2); assert s == 4
Q(7, 'Datos de una muestra: 5, 9 y 13. La cuasidesviación típica vale:', '4', ['16', '3,27', '10,67'], 'Media 9; desviaciones al cuadrado 16, 0, 16 → 32; 32/2 = 16; √16 = 4. 3,27 divide entre n.', '7.2')
Q(7, 'El valor de z para un intervalo al 99 % es:', '2,575', ['2,33', '1,96', '1,645'], 'Se busca 0,995 en la tabla. 2,33 deja el 99 % a la izquierda: es de una sola cola.', '7.3')
Q(7, 'σ = 12, n = 36 y x̄ = 150. El IC al 95 % para la media es:', '(146,08; 153,92)', ['(146,71; 153,29)', '(149,35; 150,65)', '(126,48; 173,52)'], 'Error típico 12/6 = 2; margen 1,96 · 2 = 3,92.', '7.5')
Q(7, 'Muestra de 25 datos, σ desconocida, intervalo al 95 %. El valor de la tabla es:', '2,064', ['2,060', '1,711', '1,96'], 't con 24 g.l., columna 0,975: 2,064. 2,060 es la fila 25.', '7.4')
et = sqrt(0.35*0.65/400); mg = 1.96*et
Q(7, 'De 400 empleados encuestados, 140 prefieren teletrabajar. El IC al 95 % para la proporción es:', f'({f(0.35-mg)}; {f(0.35+mg)})', [f'({f(0.35-1.645*et)}; {f(0.35+1.645*et)})', '(0,3489; 0,3511)', '(30,33; 39,67)'], f'p̂ = 0,35; error típico √(0,35 · 0,65/400) = {f(et)}; margen 1,96 · {f(et)} = {f(mg)}. La segunda es al 90 %.', '7.8')
Q(7, '«¿Ha disminuido el tiempo medio de espera respecto a los 20 minutos?». H₁ es:', 'μ < 20', ['μ > 20', 'μ ≠ 20', 'μ = 20'], '«Disminuido» → menor que. Unilateral.', '7.9')
Q(7, 'p-valor = 0,012 y α = 0,01. La decisión es:', 'No se rechaza H₀', ['Se rechaza H₀', 'Se acepta H₁', 'Se acepta H₀'], '0,012 es mayor que 0,01. Con α = 0,05 sí se rechazaría.', '7.10')
Q(7, 'Rechazar H₀ cuando es verdadera es:', 'Un error de tipo I', ['Un error de tipo II', 'Una decisión correcta', 'El p-valor'], 'Condenar a un inocente: tipo I. Su probabilidad es α.', '7.10')
Q(7, 'El IC al 95 % para una proporción es (0,41; 0,53). En el contraste bilateral H₀: p = 0,5 con α = 0,05:', 'No se rechaza H₀', ['Se rechaza H₀', 'Se acepta H₀', 'No se puede decidir'], '0,5 está dentro del intervalo: no se rechaza H₀.', '7.11')
Q(7, 'En Excel, el valor de t de un intervalo al 95 % con 24 grados de libertad es:', '=INV.T(0,975;24)', ['=INV.T(0,95;24)', '=INV.T(0,975;25)', '=INV.NORM.ESTAND(0,975)'], 'INV.T pide la probabilidad de la izquierda (0,975 al 95 %) y los grados de libertad (n − 1).', '7.4')

C = OUT['S5']['cortas']
pu = 0.4+0.5-0.4*0.5
C.append({'q': 'A y B son independientes, con P(A) = 0,4 y P(B) = 0,5. Calcula P(A ∪ B).', 'kind': 'num', 'key': round(pu, 4), 'dec': 2, 'alts': [[0.9, 'Te falta restar la intersección, que con independencia es 0,4 · 0,5 = 0,2.'], [0.2, 'Esa es la intersección. La unión es P(A) + P(B) − P(A ∩ B).']], 'explain': 'Independientes: P(A ∩ B) = 0,4 · 0,5 = 0,2. P(A ∪ B) = 0,4 + 0,5 − 0,2 = 0,7.', 'where': '5.3 y 5.5'})
pt = 0.2*0.10 + 0.8*0.04; assert abs(pt-0.052) < 1e-9
C.append({'q': 'El 20 % de los empleados trabaja de noche. Comete algún error el 10 % de los de noche y el 4 % de los de día. Probabilidad de que un empleado cometa algún error.', 'kind': 'num', 'key': pt, 'dec': 3, 'alts': [[0.07, 'Has hecho la media simple. Pondera: 0,2 · 0,10 + 0,8 · 0,04.']], 'explain': 'Probabilidad total: 0,2 · 0,10 + 0,8 · 0,04 = 0,02 + 0,032 = 0,052.', 'where': '5.6'})
C.append({'q': 'Con los datos de P2, un empleado ha cometido un error. Probabilidad de que trabaje de noche (4 decimales).', 'kind': 'num', 'key': round(0.02/pt, 4), 'dec': 4, 'alts': [[0.2, 'Esa es la probabilidad a priori. Divide la rama de noche entre la total.'], [0.1, 'Esa es P(error | noche), la condición al revés.']], 'explain': 'Bayes: 0,02/0,052 = 0,3846.', 'where': '5.7'})
C.append({'q': 'Cada contrato tiene un error con probabilidad 0,1, de forma independiente. Se revisan 10. Probabilidad de que al menos uno tenga error (4 decimales).', 'kind': 'num', 'key': round(1-0.9**10, 4), 'dec': 4, 'alts': [[round(0.9**10, 4), 'Esa es la probabilidad de ninguno. Al menos uno = 1 − ninguno.'], [1, 'No es 10 · 0,1. Usa 1 − 0,9¹⁰.']], 'explain': 'Bi(10; 0,1). Al menos uno = 1 − 0,9¹⁰ = 1 − 0,3487 = 0,6513.', 'where': '6.5'})
v = exp(-4)*16/2
C.append({'q': 'X sigue una Poisson con λ = 4. Calcula P(X = 2) (4 decimales).', 'kind': 'num', 'key': round(v, 4), 'dec': 4, 'alts': [[round(exp(-4)*16, 4), 'Te falta dividir entre 2! = 2.']], 'explain': 'e elevado a −4 · 4²/2! = 0,0183 · 16/2 = 0,1465.', 'where': '6.8'})
C.append({'q': 'Los salarios siguen una N(1600, 250). ¿Qué porcentaje cobra menos de 1350 €? (escribe el número del %)', 'kind': 'pct', 'key': round(1-phi(1.0), 4), 'dec': 2, 'alts': [[0.8413, 'Esa es el área a la izquierda de +1. Con z = −1, el área a la izquierda es 1 − 0,8413.']], 'explain': 'z = (1350 − 1600)/250 = −1. Área a la izquierda: 1 − 0,8413 = 0,1587 → 15,87 %.', 'where': '6.11'})
C.append({'q': 'Los salarios siguen una N(1600, 250). ¿Qué salario deja el 95 % por debajo?', 'kind': 'num', 'key': round(1600+1.645*250, 2), 'dec': 1, 'alts': [[round(1600-1.645*250, 2), 'Has usado z negativo. El 95 % por debajo deja la cola a la derecha: z = 1,645.'], [round(1600+1.96*250, 2), '1,96 es para un intervalo al 95 % (dos colas). Aquí es una cola: 1,645.']], 'explain': 'z = 1,645. x = 1600 + 1,645 · 250 = 2011,25 €.', 'where': '6.11'})
C.append({'q': 'σ = 4, n = 64 y x̄ = 30. Calcula el margen de error de un IC al 95 % para la media.', 'kind': 'num', 'key': round(1.96*4/8, 4), 'dec': 2, 'alts': [[round(1.96*4/64, 4), 'Has dividido entre n. El error típico es σ/√n = 4/8.'], [round(1.645*0.5, 4), 'Ese es el margen al 90 %. Al 95 %, z = 1,96.']], 'explain': 'Error típico 4/√64 = 0,5. Margen 1,96 · 0,5 = 0,98. IC = (29,02; 30,98).', 'where': '7.5'})
n = (1.645*9/2)**2; assert 54 < n < 55
C.append({'q': 'σ = 9. ¿Cuántos datos hacen falta para que el margen de error de un IC al 90 % sea como mucho 2?', 'kind': 'num', 'key': 55, 'dec': 0, 'tol': 0.01, 'alts': [[54, 'n = 54,8 se redondea siempre al entero superior.'], [78, 'Ese sería al 95 % (z = 1,96). Al 90 %, z = 1,645.']], 'explain': 'n = (1,645 · 9/2)² = 54,8 → 55 datos.', 'where': '7.5'})
assert math.ceil((1.96*9/2)**2) == 78
C.append({'q': 'Se quiere saber si el tiempo medio de una tarea es superior a 30 minutos. El p-valor es 0,004 y α = 0,01. Escribe las hipótesis, la decisión y la conclusión.', 'kind': 'open', 'model': 'H₀: μ = 30 frente a H₁: μ mayor que 30 (unilateral). 0,004 es menor que 0,01, así que se rechaza H₀. Hay evidencia de que el tiempo medio de la tarea es superior a 30 minutos.', 'where': '7.9 y 7.10'})

for k, v in OUT.items():
    assert len(v['tests']) == 30, (k, len(v['tests']))
assert len(OUT['S5']['cortas']) == 10
json.dump(OUT, open('/home/claude/xl3/sim_test57.json', 'w'), ensure_ascii=False, indent=1)
print({k: (len(v['tests']), len(v['cortas'])) for k, v in OUT.items()})
