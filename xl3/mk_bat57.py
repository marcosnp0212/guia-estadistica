"""Baterías de la plataforma «Aprobar el lunes»: 5 baterías de 10 preguntas por tema (Temas 5, 6 y 7).
Estilo del parcial anterior: sobre todo teoría (definiciones, propiedades, interpretar) y cuentas cortas.
Cada cifra se calcula aquí y se comprueba con assert. Salida: bat57.json"""
import json
from math import comb, exp, sqrt

def f(x, d=4): return f'{x:.{d}f}'.replace('.', ',')
PHI = {0.5: 0.6915, 1.0: 0.8413, 1.2: 0.8849, 1.25: 0.8944, 1.5: 0.9332, 1.8: 0.9641, 2.0: 0.9772, 0.25: 0.5987, 0.75: 0.7734}
def phi(z): return PHI[abs(z)] if z >= 0 else 1 - PHI[abs(z)]

BAT = {5: [], 6: [], 7: []}
cur = None
def bat(t):
    global cur; cur = []; BAT[t].append(cur)
def Q(q, right, wrong, exp_, where):
    assert len(wrong) == 3 and right not in wrong and len(set(wrong)) == 3, q
    k = (len(cur) * 3 + len(BAT[5]) + len(BAT[6]) + len(BAT[7])) % 4
    cur.append({'q': q, 'opts': wrong[:k] + [right] + wrong[k:], 'ok': k, 'exp': exp_, 'where': where})

# =================== TEMA 5 ===================
bat(5)
Q('Un suceso elemental es:', 'Un suceso formado por un solo resultado', ['El conjunto de todos los resultados', 'Un suceso que no ocurre nunca', 'La unión de dos sucesos'], 'Elemental = un único resultado, como «sale un 4». El conjunto de todos es el espacio muestral.', '5.1')
Q('El suceso seguro es:', 'El espacio muestral Ω, que ocurre siempre', ['El suceso con probabilidad 0,5', 'El conjunto vacío', 'Un suceso elemental'], 'El suceso seguro coincide con Ω y su probabilidad es 1. El vacío es el imposible.', '5.1')
Q('Se lanza un dado. ¿Probabilidad de obtener un múltiplo de 3?', f(2/6), ['0,5', '0,1667', '0,6667'], 'Múltiplos de 3: el 3 y el 6. 2 casos de 6: 0,3333.', '5.3')
Q('Si P(A) = 0,72, la probabilidad de que no ocurra A es:', '0,28', ['0,72', '1,72', '0,5184'], 'Complementario: 1 − 0,72 = 0,28.', '5.3')
Q('¿Cuál de estos valores NO puede ser una probabilidad?', '1,2', ['0', '1', '0,05'], 'Una probabilidad está siempre entre 0 y 1, ambos incluidos.', '5.3')
Q('«Ocurren A y B a la vez» corresponde a:', 'La intersección A ∩ B', ['La unión A ∪ B', 'El complementario de A', 'La diferencia A − B'], '«Y», «a la vez», «ambos» → intersección.', '5.2')
Q('P(A) = 0,4, P(B) = 0,35 y P(A ∩ B) = 0,15. P(A ∪ B) vale:', f(0.4+0.35-0.15, 1), ['0,75', '0,15', '0,14'], 'Regla de la adición: 0,4 + 0,35 − 0,15 = 0,6. Sin restar la intersección saldría 0,75.', '5.3')
Q('Con los mismos datos (P(A) = 0,4, P(B) = 0,35, P(A ∩ B) = 0,15), la probabilidad de que no ocurra ninguno es:', f(1-0.6, 1), ['0,6', '0,25', '0,85'], 'Ninguno = 1 − alguno = 1 − 0,6 = 0,4.', '5.2')
Q('Con los mismos datos, la probabilidad de «A pero no B» es:', f(0.4-0.15, 2), ['0,40', '0,15', '0,05'], 'Solo A = P(A) − P(A ∩ B) = 0,4 − 0,15 = 0,25.', '5.2')
Q('En un diagrama de Venn de dos sucesos, la zona que queda fuera de los dos círculos representa:', 'Que no ocurre ninguno de los dos', ['Que ocurren los dos', 'Que ocurre exactamente uno', 'El espacio muestral'], 'Lo de fuera de los círculos es el complementario de la unión: ninguno.', '5.2')

bat(5)
Q('Dos sucesos son incompatibles cuando:', 'No pueden ocurrir a la vez', ['Uno no influye en el otro', 'Siempre ocurren juntos', 'Sus probabilidades suman 1'], 'Incompatibles: intersección vacía, P(A ∩ B) = 0. «No se influyen» es la independencia.', '5.3')
Q('A y B son incompatibles, con P(A) = 0,25 y P(B) = 0,4. P(A ∪ B) vale:', '0,65', ['0,10', '0,55', '0,35'], 'Incompatibles: se suman, 0,25 + 0,4 = 0,65. 0,10 sería el producto.', '5.3')
Q('P(A ∩ B) = 0,12 y P(B) = 0,3. P(A | B) vale:', f(0.12/0.3, 1), ['0,036', '0,12', '0,42'], 'P(A | B) = P(A ∩ B)/P(B) = 0,12/0,3 = 0,4.', '5.4')
Q('En P(A | B), la condición (lo que se da por sabido) es:', 'B', ['A', 'A ∩ B', 'A ∪ B'], 'Lo que va detrás de la barra es lo que se sabe que ha ocurrido, y va en el denominador.', '5.4')
Q('«De los trabajadores con contrato temporal, el 30 % tiene menos de 25 años.» Esa probabilidad es:', 'P(menor de 25 | temporal)', ['P(temporal | menor de 25)', 'P(temporal ∩ menor de 25)', 'P(menor de 25)'], '«De los que…» marca la condición: temporal va detrás de la barra.', '5.4')
Q('La regla del producto dice que P(A ∩ B) es igual a:', 'P(A) · P(B | A)', ['P(A) + P(B)', 'P(A) · P(B), siempre', 'P(A | B) / P(B)'], 'Sale de despejar la fórmula de la condicionada. P(A) · P(B) solo vale si son independientes.', '5.4')
Q('El 60 % de la plantilla es de producción y, de ellos, el 25 % trabaja de noche. Probabilidad de ser de producción y trabajar de noche:', f(0.6*0.25, 2), ['0,85', '0,25', '0,35'], 'Regla del producto: 0,6 · 0,25 = 0,15.', '5.4')
Q('A y B son independientes si:', 'P(A ∩ B) = P(A) · P(B)', ['P(A ∩ B) = 0', 'P(A ∪ B) = 1', 'P(A) = P(B)'], 'Es la definición de independencia. P(A ∩ B) = 0 es la de incompatibles.', '5.5')
Q('P(A) = 0,5, P(B) = 0,4 y P(A ∩ B) = 0,25. ¿Son independientes?', 'No: P(A) · P(B) = 0,2, distinto de 0,25', ['Sí: P(A ∩ B) no vale 0', 'Sí: 0,5 · 0,4 = 0,2', 'No: son incompatibles'], 'Se comprueba con el producto: 0,2 frente a 0,25. Tampoco son incompatibles (la intersección no es 0).', '5.5')
Q('A y B son independientes, con P(A) = 0,2 y P(B) = 0,7. P(A ∩ B) vale:', f(0.2*0.7, 2), ['0,90', '0,76', '0,50'], 'Independientes: se multiplican, 0,2 · 0,7 = 0,14.', '5.5')

bat(5)
pt = 0.7*0.04 + 0.3*0.1; assert abs(pt-0.058) < 1e-9
EN = 'El 70 % de los candidatos llega por un portal de empleo y el 30 % por recomendación. Abandona el proceso el 4 % de los del portal y el 10 % de los recomendados.'
Q(EN+' Probabilidad de que un candidato abandone:', f(pt, 3), ['0,070', '0,140', '0,030'], 'Probabilidad total: 0,7 · 0,04 + 0,3 · 0,1 = 0,028 + 0,03 = 0,058. 0,07 es la media simple de 4 % y 10 %.', '5.6')
Q(EN+' Un candidato ha abandonado. Probabilidad de que llegara por recomendación:', f(0.03/pt), ['0,3000', '0,1000', '0,4828'], 'Bayes: 0,03/0,058 = 0,5172. 0,4828 es la del portal.', '5.7')
Q(EN+' La probabilidad de que un candidato llegue por recomendación, antes de saber si abandona, es:', '0,3', ['0,5172', '0,1', '0,03'], 'Es la probabilidad a priori: un dato del enunciado.', '5.7')
Q('En un diagrama de árbol, las probabilidades de las segundas ramas son:', 'Probabilidades condicionadas a la primera rama', ['Probabilidades de intersección', 'Probabilidades a posteriori', 'Siempre iguales entre sí'], 'Cada segunda rama da la probabilidad del resultado dentro de su grupo: P(resultado | grupo).', '5.6')
Q('En un árbol, la probabilidad del final de una rama se obtiene:', 'Multiplicando las probabilidades de la rama', ['Sumando las probabilidades de la rama', 'Dividiendo entre la probabilidad total', 'Restando a 1'], 'A lo largo de la rama se multiplica; las ramas que acaban igual se suman.', '5.6')
Q('En el teorema de Bayes, el numerador es:', 'La probabilidad de la rama pedida', ['La probabilidad total', '1', 'La probabilidad a priori sola'], 'Bayes = rama pedida (P(grupo) · P(resultado | grupo)) / probabilidad total.', '5.7')
pt = 0.5*0.02 + 0.5*0.06
Q('Dos turnos producen la misma cantidad de piezas. Son defectuosas el 2 % de un turno y el 6 % del otro. Probabilidad de que una pieza sea defectuosa:', f(pt, 2), ['0,08', '0,03', '0,06'], 'Con grupos iguales, la total coincide con la media simple: 0,5 · 0,02 + 0,5 · 0,06 = 0,04.', '5.6')
Q('Los grupos de un árbol de probabilidad total deben:', 'Ser incompatibles entre sí y cubrir toda la población', ['Ser independientes', 'Tener el mismo tamaño', 'Tener probabilidad mayor que 0,5'], 'Tienen que formar un sistema completo: cada elemento en un grupo y solo en uno.', '5.6')
Q('La probabilidad a posteriori es:', 'La probabilidad de un grupo una vez conocido el resultado', ['La probabilidad de un grupo antes de conocer el resultado', 'La probabilidad total', 'La probabilidad de la intersección'], 'A posteriori = después de conocer el resultado. Es lo que calcula Bayes.', '5.7')
Q('Probabilidad total: P(grupo) en B2:B3 y P(resultado | grupo) en C2:C3. ¿Qué fórmula de Excel la calcula?', '=SUMAPRODUCTO(B2:B3;C2:C3)', ['=SUMA(B2:C3)', '=PROMEDIO(C2:C3)', '=PRODUCTO(B2:C3)'], 'SUMAPRODUCTO multiplica cada pareja y suma: es la suma de las ramas.', '5.6')

bat(5)
Q('La regla de Laplace solo puede aplicarse cuando:', 'Todos los resultados son igual de probables', ['Los sucesos son incompatibles', 'Hay dos resultados posibles', 'La probabilidad es menor que 0,5'], 'Contar casos favorables entre posibles exige que cada caso tenga la misma probabilidad.', '5.3')
Q('Una urna tiene 3 bolas rojas, 5 azules y 2 verdes. Probabilidad de sacar una bola que no sea azul:', '0,5', ['0,3', '0,2', '0,8'], 'No azul: 3 + 2 = 5 de 10 → 0,5. También 1 − 5/10.', '5.3')
Q('Si A y B son incompatibles, P(A ∩ B) vale:', '0', ['P(A) · P(B)', '1', 'P(A) + P(B)'], 'No pueden ocurrir a la vez: la intersección es el suceso imposible.', '5.3')
Q('P(A) = 0,5, P(B) = 0,6 y P(A ∪ B) = 0,8. P(A ∩ B) vale:', f(0.5+0.6-0.8, 1), ['1,1', '0,2', '0,4'], 'De la regla de la adición: 0,8 = 0,5 + 0,6 − P(A ∩ B) → 0,3.', '5.3')
Q('Con esos datos, P(B | A) vale:', f(0.3/0.5, 1), ['0,5', '0,3', '0,375'], 'P(B | A) = 0,3/0,5 = 0,6.', '5.4')
Q('Si A y B son independientes, P(A | B):', 'Es igual a P(A)', ['Vale 0', 'Es igual a P(B)', 'Vale 1'], 'Saber B no cambia la probabilidad de A.', '5.5')
Q('Dos sucesos independientes con probabilidad mayor que 0:', 'Pueden ocurrir a la vez', ['Nunca pueden ocurrir a la vez', 'Son siempre incompatibles', 'Tienen siempre la misma probabilidad'], 'Su intersección vale P(A) · P(B), que es mayor que 0.', '5.5')
Q('La ley de De Morgan permite calcular «ninguno de los dos» como:', '1 − P(A ∪ B)', ['1 − P(A ∩ B)', 'P(A) · P(B)', 'P(A) + P(B)'], 'Ninguno es el complementario de alguno (la unión).', '5.2')
Q('En un Venn de tres sucesos, el primer paso para rellenar las zonas es:', 'Escribir el centro: los tres sucesos a la vez', ['Escribir la zona de fuera', 'Escribir las zonas de un solo suceso', 'Sumar las tres probabilidades'], 'Se rellena desde el centro hacia fuera: centro, zonas de dos, zonas de uno y fuera.', '5.8')
Q('En un Venn de tres sucesos, P(A ∩ C) = 0,18 y P(A ∩ B ∩ C) = 0,06. La zona «A y C, pero no B» vale:', f(0.18-0.06, 2), ['0,24', '0,18', '0,06'], 'Zona de dos = pareja − centro = 0,12.', '5.8')

bat(5)
Q('Un experimento aleatorio es aquel en el que:', 'No se puede saber el resultado antes de hacerlo', ['El resultado es siempre el mismo', 'Solo hay dos resultados posibles', 'Los resultados son números'], 'Por ejemplo, lanzar un dado o elegir un empleado al azar.', '5.1')
Q('Con los datos de 50 empleados en Excel (columna B, «SI»/«NO» si tienen formación, filas 2 a 51), la probabilidad de tener formación es:', '=CONTAR.SI(B2:B51;"SI")/50', ['=CONTAR.SI(B2:B51;"SI")', '=SUMA(B2:B51)/50', '=CONTAR(B2:B51)/50'], 'CONTAR.SI cuenta los «SI»; se divide entre el total para obtener la probabilidad.', '5.3')
ST = 'De 200 empleados, 120 son mujeres. De ellas, 48 tienen un puesto de responsabilidad; de los 80 hombres, 32.'
Q(ST+' Probabilidad de que un empleado tenga un puesto de responsabilidad:', f(80/200, 1), ['0,24', '0,6', '0,16'], '48 + 32 = 80 de 200: 0,4.', '5.3')
Q(ST+' Probabilidad de que una mujer tenga un puesto de responsabilidad:', f(48/120, 1), ['0,24', '0,6', '0,48'], 'La condición es «mujer»: 48/120 = 0,4.', '5.4')
assert abs(48/120 - 80/200) < 1e-12
Q(ST+' ¿Son independientes «ser mujer» y «tener un puesto de responsabilidad»?', 'Sí: P(responsabilidad | mujer) = P(responsabilidad) = 0,4', ['No: hay más mujeres que hombres', 'No: P(mujer ∩ responsabilidad) no es 0', 'Sí: son incompatibles'], 'Saber que es mujer no cambia la probabilidad (0,4 en los dos casos). Que haya más mujeres no importa.', '5.5')
Q(ST+' Probabilidad de ser mujer y tener un puesto de responsabilidad:', f(48/200, 2), ['0,40', '0,60', '0,48'], 'Intersección: 48 de 200 → 0,24. No hay condición: se divide entre el total.', '5.4')
Q('Si P(A | B) es mayor que P(A), se puede afirmar que:', 'A y B no son independientes', ['A y B son incompatibles', 'A y B son independientes', 'P(B) vale 0'], 'Saber B aumenta la probabilidad de A: B influye en A.', '5.5')
Q('Para dos sucesos cualesquiera, P(A ∪ B) es como máximo:', 'P(A) + P(B)', ['P(A) · P(B)', 'P(A ∩ B)', '0,5'], 'Se resta la intersección, que es 0 o positiva: la unión nunca supera la suma.', '5.3')
Q('«Ocurre exactamente uno de los dos sucesos» se calcula como:', 'P(A ∪ B) − P(A ∩ B)', ['P(A) + P(B)', 'P(A ∩ B)', '1 − P(A ∪ B)'], 'Alguno menos los dos a la vez.', '5.2')
Q('La suma de las probabilidades a posteriori de todos los grupos (Bayes) vale:', '1', ['La probabilidad total', '0', 'Depende de los datos'], 'Una vez conocido el resultado, el elemento viene de algún grupo: las probabilidades de los grupos suman 1.', '5.7')

# =================== TEMA 6 ===================
bat(6)
Q('Una variable aleatoria discreta:', 'Toma valores aislados que se pueden contar', ['Toma cualquier valor de un intervalo', 'Siempre sigue una normal', 'Solo toma los valores 0 y 1'], 'Por ejemplo, número de bajas: 0, 1, 2… Si toma cualquier valor de un intervalo, es continua.', '6.1')
Q('¿Cuál de estas variables es discreta?', 'Número de reclamaciones recibidas en un día', ['Tiempo de espera en una consulta', 'Peso de un paquete', 'Temperatura de una oficina'], 'Se cuenta. Las otras tres se miden.', '6.1')
Q('X es discreta. «X es menor que 3» incluye los valores:', '0, 1 y 2', ['0, 1, 2 y 3', '3, 4, 5…', '4, 5, 6…'], '«Menor que 3» no incluye el 3.', '6.1')
tb = {0: 0.1, 1: 0.5, 2: 0.3, 3: 0.1}; mu = sum(k*v for k, v in tb.items())
TB = 'X toma los valores 0, 1, 2 y 3 con probabilidades 0,1; 0,5; 0,3 y 0,1.'
Q(TB+' Su media es:', f(mu, 1), ['1,5', '1', '0,25'], '0 + 0,5 + 0,6 + 0,3 = 1,4. 1,5 es la media sin ponderar.', '6.2')
Q(TB+' P(X ≥ 2) vale:', f(0.4, 1), ['0,3', '0,9', '0,6'], 'Al menos 2: 0,3 + 0,1 = 0,4.', '6.2')
v2 = sum(k*k*v for k, v in tb.items()) - mu**2; assert abs(v2-0.64) < 1e-9
Q(TB+' Su varianza es:', '0,64', ['2,6', '1,96', '0,8'], 'Σx²·p = 0,5 + 1,2 + 0,9 = 2,6. Varianza = 2,6 − 1,4² = 2,6 − 1,96 = 0,64.', '6.2')
Q('La media de una variable discreta es:', 'Una media ponderada por las probabilidades', ['El valor más probable', 'El valor central de la tabla', 'La suma de las probabilidades'], 'μ = Σ x · p. El valor más probable es la moda.', '6.2')
Q('En una variable continua, la probabilidad se calcula como:', 'Un área bajo la función de densidad', ['La altura de la función de densidad', 'Una suma de valores', 'El número de casos favorables'], 'En las continuas no hay tabla: la probabilidad es un área.', '6.3')
Q('En una variable continua, P(X ≤ 5) y P(X < 5):', 'Son iguales', ['Se diferencian en P(X = 5), que es positiva', 'La primera siempre es el doble', 'No se pueden calcular'], 'P(X = 5) = 0 en una continua: un punto no tiene área.', '6.3')
Q('C(6, 2) vale:', str(comb(6, 2)), ['12', '30', '36'], '6 · 5/(2 · 1) = 15. 30 es sin dividir entre 2!.', '6.4')

bat(6)
Q('X sigue una binomial cuando:', 'Cuenta los éxitos en n pruebas independientes con la misma probabilidad de éxito', ['Cuenta sucesos en un intervalo de tiempo', 'Cuenta fracasos hasta el primer éxito', 'Elige sin reemplazamiento en un grupo pequeño'], 'Las otras tres son Poisson, geométrica e hipergeométrica.', '6.5')
Q('La distribución de Bernoulli es:', 'Una binomial con n = 1', ['Una Poisson con λ = 1', 'Una normal con media 0', 'Una geométrica con p = 0,5'], 'Una sola prueba con dos resultados: éxito (1) o fracaso (0).', '6.5')
Q('X sigue una Bi(10; 0,3). Su media es:', '3', ['0,3', '2,1', '10'], 'n · p = 10 · 0,3 = 3. 2,1 es la varianza.', '6.5')
Q('X sigue una Bi(10; 0,3). Su varianza es:', f(10*0.3*0.7, 1), ['3', '0,21', '0,7'], 'n · p · (1 − p) = 10 · 0,3 · 0,7 = 2,1.', '6.5')
Q('X sigue una Bi(4; 0,5). P(X = 4) vale:', f(0.5**4), ['0,5', '0,25', '1'], 'Los cuatro éxitos: 0,5⁴ = 0,0625.', '6.5')
v = comb(4, 1)*0.2*0.8**3
Q('X sigue una Bi(4; 0,2). P(X = 1) vale:', f(v), ['0,1024', '0,2', '0,8'], 'C(4, 1) · 0,2 · 0,8³ = 4 · 0,2 · 0,512 = 0,4096. 0,1024 es sin el combinatorio.', '6.5')
Q('Cada solicitud se rechaza con probabilidad 0,1. Se presentan 5. Probabilidad de que al menos una sea rechazada:', f(1-0.9**5), ['0,5', '0,5905', '0,00001'], '1 − 0,9⁵ = 1 − 0,5905 = 0,4095.', '6.5')
Q('En una binomial, «al menos uno» se calcula más rápido como:', '1 − P(X = 0)', ['P(X = 1)', '1 − P(X = 1)', 'n · p'], 'Al menos uno es todo menos el 0.', '6.5')
Q('En Excel, P(X = 3) en una Bi(10; 0,3) se calcula con:', '=DISTR.BINOM.N(3;10;0,3;FALSO)', ['=DISTR.BINOM.N(3;10;0,3;VERDADERO)', '=DISTR.BINOM.N(10;3;0,3;FALSO)', '=POISSON.DIST(3;0,3;FALSO)'], 'Valor exacto → FALSO. Con VERDADERO sería «como mucho 3».', '6.5')
Q('La binomial es simétrica cuando:', 'p = 0,5', ['n es par', 'p = 0,1', 'n = 1'], 'Con p = 0,5, éxitos y fracasos son igual de probables y la distribución es simétrica.', '6.5')

bat(6)
Q('La hipergeométrica se diferencia de la binomial en que:', 'Se elige sin reemplazamiento en una población pequeña', ['Cuenta sucesos en un intervalo', 'Solo tiene dos valores', 'Es continua'], 'Sin devolver, la probabilidad de éxito cambia en cada elección.', '6.6')
v = comb(4, 2)*comb(6, 1)/comb(10, 3)
Q('En un grupo de 10 personas hay 4 que hablan alemán. Se eligen 3 sin reemplazamiento. Probabilidad de que exactamente 2 hablen alemán:', f(v), ['0,2880', '0,5', '0,1667'], 'C(4, 2) · C(6, 1)/C(10, 3) = 6 · 6/120 = 0,3. 0,2880 es la binomial Bi(3; 0,4), que no corresponde.', '6.6')
Q('La hipergeométrica se puede aproximar por una binomial cuando:', 'La población es grande comparada con la muestra', ['La muestra es mayor que la población', 'p = 0,5', 'n es menor que 5'], 'Si la población es mucho mayor que la muestra, sacar a uno apenas cambia la proporción.', '6.6')
Q('La geométrica cuenta:', 'Los fracasos antes del primer éxito', ['Los éxitos en n pruebas', 'Los sucesos por unidad de tiempo', 'Los elementos elegidos sin devolver'], 'Ejemplo: suspensos antes de aprobar el carné.', '6.7')
Q('La probabilidad de aprobar en cada intento es 0,4. Probabilidad de aprobar por primera vez en el segundo intento:', f(0.6*0.4, 2), ['0,16', '0,40', '0,36'], 'Un suspenso y un aprobado: 0,6 · 0,4 = 0,24.', '6.7')
Q('En una geométrica, «aprobar en el cuarto intento» corresponde a:', '3 fracasos y después un éxito', ['4 fracasos y un éxito', '4 éxitos', '1 fracaso y 3 éxitos'], 'Fracasos = intentos − 1.', '6.7')
Q('La Poisson se usa para contar:', 'Sucesos en un intervalo de tiempo o espacio', ['Éxitos en n pruebas', 'Fracasos hasta el primer éxito', 'Valores que se miden'], 'Llamadas por hora, accidentes por semana…', '6.8')
Q('X sigue una Poisson con λ = 3. P(X = 0) vale:', f(exp(-3)), ['0,1494', '0,2240', '0'], 'e elevado a −3 = 0,0498.', '6.8')
Q('Llegan de media 8 pedidos por hora (Poisson). En 15 minutos, λ vale:', '2', ['8', '15', '32'], '15 minutos son un cuarto de hora: 8/4 = 2.', '6.8')
Q('En una Poisson con media 5, la desviación típica es:', f(sqrt(5), 2), ['5', '25', '2,5'], 'La varianza vale λ = 5, así que la desviación típica es √5 = 2,24.', '6.8')

bat(6)
Q('La distribución normal es:', 'Simétrica respecto a su media', ['Asimétrica a la derecha', 'Discreta', 'Siempre positiva'], 'La campana de Gauss es simétrica: media, mediana y moda coinciden.', '6.10')
Q('En N(μ, σ), el parámetro σ representa:', 'La desviación típica', ['La varianza', 'La media', 'La mediana'], 'El segundo número es la desviación típica, no la varianza.', '6.10')
Q('Al aumentar σ en una normal, manteniendo la media, la campana:', 'Se hace más baja y más ancha', ['Se hace más alta y más estrecha', 'Se desplaza a la derecha', 'No cambia'], 'Más dispersión: los datos se separan más de la media. El área sigue valiendo 1.', '6.10')
Q('X sigue una N(50, 4). El valor tipificado de 56 es:', '1,5', ['6', '0,67', '14'], 'z = (56 − 50)/4 = 1,5.', '6.10')
Q('La tabla de la normal estándar da:', 'El área a la izquierda de z', ['El área a la derecha de z', 'El área entre 0 y z', 'El valor de la función de densidad'], 'Siempre la probabilidad acumulada P(Z ≤ z).', '6.11')
Q('P(Z > 1,2) vale:', f(1-phi(1.2)), ['0,8849', '0,3849', '1,2'], 'Área a la derecha: 1 − 0,8849 = 0,1151.', '6.11')
Q('P(Z < −1) vale:', f(phi(-1.0)), ['0,8413', '−0,8413', '0,3413'], 'Por simetría: 1 − 0,8413 = 0,1587.', '6.11')
Q('X sigue una N(200, 20). P(X < 230) vale:', f(phi(1.5)), ['0,0668', '0,4332', '0,5'], 'z = 1,5. Lectura directa: 0,9332.', '6.11')
Q('En cualquier normal, el intervalo μ ± 2σ contiene aproximadamente:', 'El 95,45 % de los datos', ['El 68,26 % de los datos', 'El 99,73 % de los datos', 'El 50 % de los datos'], 'μ ± σ: 68,26 %; μ ± 2σ: 95,45 %; μ ± 3σ: 99,73 %.', '6.10')
Q('X sigue una N(40, 5). ¿Qué valor deja el 90 % de los datos por debajo?', f(40+1.28*5, 1), ['33,6', '41,28', '49,8'], 'z = 1,28: 40 + 1,28 · 5 = 46,4. 33,6 sería con z negativo.', '6.11')

bat(6)
Q('El teorema central del límite afirma que, con muestras grandes:', 'La media muestral sigue aproximadamente una normal', ['Todos los datos siguen una normal', 'La varianza es siempre 1', 'La media es igual a la mediana'], 'Sea cual sea la distribución de partida, la media de muestras grandes se comporta como una normal.', '6.13')
Q('Una binomial se puede aproximar por una normal cuando:', 'n es grande (mayor que 30)', ['p = 0', 'n es menor que 10', 'La población es pequeña'], 'Con n grande, la binomial toma forma de campana.', '6.13')
Q('Una Bi(100; 0,2) se aproxima por:', 'N(20, 4)', ['N(20, 16)', 'N(100; 0,2)', 'N(20; 0,2)'], 'Media 100 · 0,2 = 20. Desviación √(100 · 0,2 · 0,8) = √16 = 4.', '6.13')
Q('Una Poisson con λ = 25 se aproxima por:', 'N(25, 5)', ['N(25, 25)', 'N(5, 25)', 'N(0, 1)'], 'Media λ = 25 y desviación típica √λ = 5.', '6.13')
Q('La t de Student, la chi-cuadrado y la F se usan sobre todo en:', 'Inferencia (intervalos y contrastes)', ['Contar casos favorables', 'Diagramas de Venn', 'La regla de Laplace'], 'Son las distribuciones del Tema 7.', '6.12')
Q('X sigue una N(0, 1). P(−2 < X < 2) vale aproximadamente:', f(phi(2.0)-phi(-2.0)), ['0,9772', '0,6826', '0,9973'], '0,9772 − 0,0228 = 0,9544: la regla del 95,45 %.', '6.11')
Q('En Excel, P(X < 1500) en una N(1800, 200) se calcula con:', '=DISTR.NORM.N(1500;1800;200;VERDADERO)', ['=DISTR.NORM.N(1500;1800;200;FALSO)', '=INV.NORM(1500;1800;200)', '=DISTR.NORM.N(1800;1500;200;VERDADERO)'], 'Área a la izquierda → VERDADERO. INV.NORM hace el camino contrario (de probabilidad a valor).', '6.11')
Q('En Excel, el salario que deja el 95 % por debajo en una N(1800, 200) es:', '=INV.NORM(0,95;1800;200)', ['=INV.NORM(0,05;1800;200)', '=DISTR.NORM.N(0,95;1800;200;VERDADERO)', '=INV.NORM.ESTAND(0,95)'], 'INV.NORM pide la probabilidad de la izquierda, la media y la desviación. La última da solo z.', '6.11')
Q('Una empresa recibe de media 2 quejas al día. X = quejas en una semana (7 días). X sigue una:', 'Poisson con λ = 14', ['Poisson con λ = 2', 'Bi(7; 2)', 'Normal N(2, 7)'], 'Media por unidad de tiempo → Poisson. En 7 días, λ = 2 · 7 = 14.', '6.9')
Q('El 8 % de las piezas de una gran producción es defectuoso. Se eligen 50. El número de defectuosas sigue una:', 'Bi(50; 0,08)', ['Poisson con λ = 8', 'Hipergeométrica', 'Geométrica'], 'Población muy grande, número fijo de piezas y un porcentaje: binomial.', '6.9')

# =================== TEMA 7 ===================
bat(7)
Q('La población es:', 'El conjunto de todos los elementos que interesan en un estudio', ['La parte que se observa', 'Un valor calculado con la muestra', 'El número de datos'], 'La muestra es la parte que se observa.', '7.1')
Q('Un parámetro es:', 'Un valor que describe a la población, normalmente desconocido', ['Un valor calculado con la muestra', 'El tamaño de la muestra', 'Un dato atípico'], 'Por ejemplo, μ, σ o p. Lo que se calcula con la muestra es un estimador.', '7.1')
Q('¿Cuál de estos es un estimador?', 'La media de la muestra, x̄', ['La media de la población, μ', 'La proporción de la población, p', 'La desviación de la población, σ'], 'x̄ se calcula con la muestra para estimar μ.', '7.2')
d = [4, 8, 9, 11]; m = sum(d)/4; s2 = sum((x-m)**2 for x in d)/3; assert abs(s2-26/3) < 1e-9
Q('Datos de una muestra: 4, 8, 9 y 11. La cuasivarianza es:', f(s2, 2), ['6,50', '26,00', '2,94'], 'Media 8. Desviaciones al cuadrado: 16, 0, 1 y 9 → 26. 26/(4 − 1) = 8,67. 6,50 divide entre n.', '7.2')
Q('La proporción muestral p̂ se calcula como:', 'Número de casos con la característica / n', ['n / número de casos', 'La media de la población', '1 − n'], 'Por ejemplo, 45 de 150 → p̂ = 0,3.', '7.2')
Q('En Excel, la cuasidesviación típica de los datos de A2:A31 se calcula con:', '=DESVEST.M(A2:A31)', ['=DESVEST.P(A2:A31)', '=PROMEDIO(A2:A31)', '=VAR.P(A2:A31)'], 'DESVEST.M divide entre n − 1 (muestra). DESVEST.P divide entre n.', '7.2')
Q('Un estimador:', 'Cambia de una muestra a otra', ['Es siempre igual al parámetro', 'No depende de la muestra', 'Solo existe para la media'], 'Cada muestra da un valor distinto; por eso se dan intervalos.', '7.2')
Q('Una estimación por intervalo, frente a una puntual:', 'Da un rango y un nivel de confianza', ['Da un solo número', 'Siempre acierta', 'No necesita muestra'], 'La puntual da un número (x̄); el intervalo, un rango con su confianza.', '7.3')
Q('En la estructura «estimación ± valor de la tabla · error típico», lo que va detrás de ± es:', 'El margen de error', ['El parámetro', 'La confianza', 'El tamaño de la muestra'], 'El margen es la mitad del ancho del intervalo.', '7.3')
Q('Un IC para la media es (12,4; 15,6). El margen de error es:', '1,6', ['3,2', '14', '12,4'], 'La mitad del ancho: (15,6 − 12,4)/2 = 1,6. El centro, 14, es la estimación.', '7.3')

bat(7)
Q('El nivel de confianza de un intervalo es:', '1 − α', ['α', 'α/2', 'El p-valor'], 'Al 95 %, α = 0,05.', '7.3')
Q('Para un intervalo al 90 %, en la tabla de la normal se busca:', '0,95', ['0,90', '0,975', '0,10'], 'α = 0,10 se reparte en dos colas: 1 − 0,05 = 0,95 → z = 1,645.', '7.3')
Q('El valor de z para un intervalo al 95 % es:', '1,96', ['1,645', '2,575', '1,28'], 'Se busca 0,975 en la tabla.', '7.3')
Q('Al pasar de un intervalo al 90 % a uno al 99 %, con la misma muestra:', 'El intervalo se ensancha', ['El intervalo se estrecha', 'El centro cambia', 'No cambia nada'], 'Más confianza → más margen. El centro (la estimación) es el mismo.', '7.3')
Q('Para reducir el margen de error a la mitad, manteniendo la confianza, el tamaño de la muestra debe:', 'Multiplicarse por 4', ['Multiplicarse por 2', 'Dividirse entre 2', 'No cambiar'], 'El error típico divide entre √n: para dividirlo entre 2, n se multiplica por 4.', '7.3')
Q('Si σ es desconocida y la población es normal, el intervalo para la media se construye con:', 'La t de Student con n − 1 grados de libertad', ['La normal con z', 'La t con n grados de libertad', 'La binomial'], 'σ se estima con s, y por eso se usa la t.', '7.6')
Q('Con 10 grados de libertad, el valor de t para un intervalo al 95 % es:', '2,228', ['1,812', '2,201', '1,96'], 'Fila 10, columna 0,975: 2,228. 1,812 es la columna 0,95.', '7.4')
Q('Al aumentar mucho los grados de libertad, la t de Student:', 'Se parece cada vez más a la normal', ['Se hace asimétrica', 'Se hace más ancha', 'Pasa a ser una binomial'], 'La última fila de la tabla (infinitos grados de libertad) coincide con la normal.', '7.4')
Q('Comparada con la normal estándar, la t de Student tiene:', 'Las colas más gruesas', ['Las colas más finas', 'La media distinta de 0', 'Asimetría a la derecha'], 'Compensa que σ se ha estimado con la muestra.', '7.4')
Q('Para un intervalo para una proporción se usa:', 'Siempre la normal (z)', ['Siempre la t', 'La t si n es pequeño', 'La Poisson'], 'p̂ ± z · √(p̂ (1 − p̂)/n).', '7.8')

bat(7)
mg = 1.96*8/sqrt(64)
Q('σ = 8, n = 64 y x̄ = 120. El IC al 95 % para la media es:', f'({f(120-mg,2)}; {f(120+mg,2)})', ['(118,36; 121,65)', '(119,76; 120,25)', '(104,32; 135,68)'], f'Error típico 8/8 = 1; margen 1,96 · 1 = 1,96. La segunda opción es al 90 %; la tercera usa σ/n; la cuarta no divide σ.', '7.5')
mg = 1.645*6/sqrt(36)
Q('σ = 6, n = 36 y x̄ = 50. El IC al 90 % para la media es:', f'({f(50-mg,3)}; {f(50+mg,3)})', ['(48,040; 51,960)', '(47,425; 52,575)', '(49,726; 50,274)'], 'Error típico 6/6 = 1; margen 1,645 · 1 = 1,645.', '7.5')
mg = 2.262*3/sqrt(10)
Q('n = 10, x̄ = 25 y s = 3. Para el IC al 95 % se usa:', 't = 2,262 (9 grados de libertad)', ['z = 1,96', 't = 2,228 (10 grados de libertad)', 't = 1,833 (9 grados de libertad)'], 'σ desconocida → t con n − 1 = 9, columna 0,975: 2,262. 1,833 es la columna 0,95.', '7.6')
et = sqrt(0.25*0.75/300); mg = 1.96*et
Q('De 300 encuestados, 75 cambiarían de empresa. El IC al 95 % para la proporción es:', f'({f(0.25-mg)}; {f(0.25+mg)})', [f'({f(0.25-1.645*et)}; {f(0.25+1.645*et)})', '(0,2484; 0,2516)', '(20,10; 29,90)'], f'p̂ = 0,25; error típico √(0,25 · 0,75/300) = {f(et)}; margen 1,96 · {f(et)} = {f(mg)}. La segunda es al 90 %; la cuarta usa porcentajes.', '7.8')
n = (1.96*12/3)**2; assert 61 < n < 62
Q('σ = 12. ¿Cuántos datos hacen falta para que el margen de error al 95 % sea como mucho 3?', '62', ['61', '8', '44'], '(1,96 · 12/3)² = 7,84² = 61,47 → se redondea al entero superior: 62. 44 sería al 90 %.', '7.5')
assert round((1.645*12/3)**2) == 43 and (1.645*12/3)**2 > 43
Q('En el cálculo del tamaño de muestra, el resultado se redondea:', 'Siempre al entero superior', ['Al entero más cercano', 'Siempre al entero inferior', 'No se redondea'], 'Si se redondeara hacia abajo, el margen pasaría del máximo pedido.', '7.5')
Q('Un IC al 95 % para la media es (48,2; 53,8). Se puede afirmar que:', 'Con un 95 % de confianza, la media de la población está entre 48,2 y 53,8', ['El 95 % de los datos está entre 48,2 y 53,8', 'La media de la muestra es 48,2', 'La media de la población es exactamente 51'], 'El intervalo habla de la media de la población. La media de la muestra es el centro, 51.', '7.3')
Q('En Excel, =INTERVALO.CONFIANZA.NORM(0,05;8;64) devuelve:', 'El margen de error al 95 %', ['El intervalo completo', 'La media de la muestra', 'El valor de z'], 'Devuelve 1,96 · 8/√64 = 1,96. El intervalo es la media ± ese margen.', '7.5')
Q('En Excel, el valor de t de un intervalo al 95 % con 9 grados de libertad se obtiene con:', '=INV.T(0,975;9)', ['=INV.T(0,95;9)', '=INV.T(0,975;10)', '=INV.NORM.ESTAND(0,975)'], 'Probabilidad de la izquierda (0,975) y grados de libertad (n − 1).', '7.4')
Q('En el intervalo para una proporción, p̂ se escribe:', 'En decimal (0,25), no en porcentaje', ['En porcentaje (25)', 'Como fracción sin simplificar', 'Da igual'], 'Con 25 en vez de 0,25, la raíz da un número imposible.', '7.8')

bat(7)
Q('Un contraste de hipótesis sirve para:', 'Decidir con una muestra si los datos apoyan una afirmación sobre la población', ['Calcular la media de la población exactamente', 'Elegir el tamaño de la muestra', 'Comprobar que los datos son normales'], 'Se parte de H₀ y se mira si los datos aportan pruebas contra ella.', '7.9')
Q('La hipótesis nula H₀:', 'Es la posición de partida y contiene la igualdad', ['Es lo que se quiere demostrar', 'Nunca contiene la igualdad', 'Es siempre falsa'], 'Lo que se quiere demostrar va en H₁.', '7.9')
Q('«¿Ha cambiado el tiempo medio de atención, que antes era de 12 minutos?». H₁ es:', 'μ ≠ 12', ['μ = 12', 'μ > 12', 'μ < 12'], '«Ha cambiado» sin decir en qué sentido → distinto de: bilateral.', '7.9')
Q('«¿Ha disminuido el absentismo, que era del 6 %?». Las hipótesis son:', 'H₀: p = 0,06 frente a H₁: p < 0,06', ['H₀: p = 0,06 frente a H₁: p > 0,06', 'H₀: p < 0,06 frente a H₁: p = 0,06', 'H₀: p = 0,06 frente a H₁: p ≠ 0,06'], '«Disminuido» → menor que. H₀ lleva la igualdad.', '7.9')
Q('Un contraste es unilateral cuando H₁:', 'Indica un sentido (mayor que o menor que)', ['Contiene la igualdad', 'Es «distinto de»', 'Tiene dos valores'], '«Distinto de» es bilateral.', '7.9')
Q('El error de tipo II consiste en:', 'No rechazar H₀ cuando es falsa', ['Rechazar H₀ cuando es verdadera', 'Rechazar H₀ cuando es falsa', 'Elegir mal la muestra'], 'Es «absolver a un culpable».', '7.10')
Q('El nivel de significación α es:', 'La probabilidad máxima de cometer un error de tipo I que se acepta', ['La probabilidad de que H₀ sea verdadera', 'El p-valor', 'La probabilidad del error de tipo II'], 'Se fija antes de ver los datos. Si no se dice, 0,05.', '7.10')
Q('Con el tamaño de muestra fijo, si se reduce α:', 'Aumenta la probabilidad del error de tipo II', ['Disminuyen los dos errores', 'Aumenta la probabilidad del error de tipo I', 'No cambia nada'], 'Bajar uno sube el otro. Solo una muestra mayor reduce los dos.', '7.10')
Q('p-valor = 0,004 y α = 0,01. La decisión es:', 'Se rechaza H₀', ['No se rechaza H₀', 'Se acepta H₀', 'No se puede decidir'], '0,004 es menor que 0,01.', '7.10')
Q('p-valor = 0,08 y α = 0,05. La conclusión correcta es:', 'No se rechaza H₀: no hay evidencia suficiente para afirmar H₁', ['Se acepta H₀: H₀ es verdadera', 'Se rechaza H₀', 'H₁ es verdadera'], 'No rechazar no demuestra H₀: solo indica que no hay pruebas suficientes.', '7.10')

bat(7)
Q('El mismo p-valor, 0,03, lleva a:', 'Rechazar H₀ con α = 0,05, pero no con α = 0,01', ['Rechazar H₀ con cualquier α', 'No rechazar H₀ con α = 0,05', 'Rechazar H₀ solo con α = 0,01'], '0,03 es menor que 0,05 pero mayor que 0,01.', '7.10')
Q('Cuanto más pequeño es el p-valor:', 'Más evidencia hay contra H₀', ['Más evidencia hay a favor de H₀', 'Mayor es α', 'Mayor es el error de tipo II'], 'Un p-valor pequeño indica que los datos serían muy raros si H₀ fuera cierta.', '7.10')
Q('IC al 95 % para la media: (7,57; 9,23). En el contraste bilateral H₀: μ = 10 con α = 0,05:', 'Se rechaza H₀, porque 10 está fuera del intervalo', ['No se rechaza H₀, porque 10 está fuera', 'No se rechaza H₀, porque el intervalo es estrecho', 'No se puede decidir'], 'Valor de H₀ fuera del intervalo → se rechaza.', '7.11')
Q('IC al 95 % para una proporción: (0,28; 0,36). En el contraste bilateral H₀: p = 0,3 con α = 0,05:', 'No se rechaza H₀', ['Se rechaza H₀', 'Se acepta H₀', 'Hace falta el p-valor'], '0,3 está dentro del intervalo.', '7.11')
Q('Un IC al 99 % permite decidir un contraste bilateral con:', 'α = 0,01', ['α = 0,05', 'α = 0,99', 'α = 0,1'], 'Confianza 1 − α = 0,99 → α = 0,01.', '7.11')
Q('Para decidir un contraste unilateral («mayor que») se usa:', 'El p-valor', ['El intervalo de confianza bilateral', 'La regla de Laplace', 'El tamaño de muestra'], 'El intervalo bilateral solo equivale a un contraste bilateral.', '7.11')
Q('Se rechaza H₀: «el curso no cambia la productividad», pero en realidad el curso no la cambia. Se ha cometido:', 'Un error de tipo I', ['Un error de tipo II', 'Ningún error', 'Un error de muestreo'], 'Se ha rechazado una H₀ verdadera.', '7.10')
Q('La conclusión de un contraste en la respuesta corta debe incluir:', 'Las hipótesis, la decisión y la interpretación con las palabras del enunciado', ['Solo «se rechaza H₀»', 'Solo el p-valor', 'Solo las hipótesis'], 'Los tres pasos puntúan: comparar, decidir e interpretar.', '7.10')
Q('«¿Es el salario medio de Ventas superior al de Administración?». Las hipótesis son:', 'H₀: μ_V − μ_A = 0 frente a H₁: μ_V − μ_A > 0', ['H₀: μ_V − μ_A = 0 frente a H₁: μ_V − μ_A ≠ 0', 'H₀: μ_V − μ_A > 0 frente a H₁: μ_V − μ_A = 0', 'H₀: μ_V − μ_A = 0 frente a H₁: μ_V − μ_A < 0'], '«Superior» → mayor que. H₀, la igualdad (diferencia 0).', '7.9')
Q('En este curso, en los contrastes, el p-valor:', 'Lo da el enunciado: hay que plantear, decidir e interpretar', ['Se calcula siempre con la tabla de la t', 'No se usa', 'Es siempre 0,05'], 'Por eso la clave es escribir bien las hipótesis y la conclusión.', '7.9')

for t in (5, 6, 7):
    assert len(BAT[t]) == 5, t
    for b in BAT[t]: assert len(b) == 10, (t, len(b))
# explicaciones ampliadas (por qué + la trampa), en exp57.py
import sys; sys.path.insert(0, '/home/claude/xl3')
from exp57 import E
assert len(E) == 150
for t in (5, 6, 7):
    for bi, b in enumerate(BAT[t]):
        for qi, q in enumerate(b):
            k = f'b{t}-{bi+1}-{qi+1}'; q['exp'], q['trap'] = E[k]
            for txt in E[k]: assert not any(c in txt for c in '≤≥<>'), k
json.dump({str(k): v for k, v in BAT.items()}, open('/home/claude/xl3/bat57.json', 'w'), ensure_ascii=False, indent=1)
import collections
print({t: sum(len(b) for b in BAT[t]) for t in BAT}, collections.Counter(q['ok'] for t in BAT for b in BAT[t] for q in b))
