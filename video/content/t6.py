import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't6', 'tab': 'Tema 6', 'color': 't6'}
S = []
S.append(Scene('', '', 'title', card('Tema 6', 'Variables aleatorias', 'Contar con el azar: binomial, Poisson, normal…'), [
    (3, 'Tema 6: las variables aleatorias. Ahora no hablamos de sucesos, sino de números que dependen del azar: cuántos candidatos aprueban, cuántas reclamaciones llegan en un mes, cuántos minutos tarda una solicitud. La buena noticia: casi todos los ejercicios encajan en unos pocos modelos. El trabajo es reconocer el modelo y meter los números.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Qué vamos a ver</h1>', toc([('6.1', 'Variables y símbolos'), ('6.2', 'Discretas: tabla, media, varianza'), ('6.3', 'Continuas y uniforme'), ('6.4', 'Combinatorio'), ('6.5–6.8', 'Binomial, hipergeométrica, geométrica, Poisson'), ('6.9', 'Qué modelo uso'), ('6.10–6.11', 'La normal y su tabla'), ('6.13', 'Aproximar por la normal')])], [
    (2, 'Este es el recorrido. La parte más importante es la del medio: los cuatro modelos discretos, cómo distinguirlos, y la normal con su tabla.'),
]))
# 6.1
S.append(Scene('6.1.', 'Qué es una variable aleatoria', 'teo', [
    Li('Un **número que depende del azar**. Se escribe con mayúscula: X, Y.'),
    T(['¿Se cuenta o se mide?', 'Tipo', 'Ejemplo'], [['Se **cuenta**', 'Discreta', 'Reclamaciones al mes: 0, 1, 2…'], ['Se **mide**', 'Continua', 'Minutos que tarda una tarea']]),
    T(['El enunciado dice', 'Símbolo', 'Con el 2'], [['al menos 2, 2 o más', 'X ≥ 2', '2, 3, 4… (el 2 entra)'], ['más de 2', 'X > 2', '3, 4, 5… (el 2 no)'], ['como mucho 2, hasta 2', 'X ≤ 2', '0, 1 o 2'], ['menos de 2', 'X < 2', '0 o 1']]),
    Truco('Con **rayita** debajo, el número **entra**. Sin rayita, se queda fuera.'),
], [
    (1, 'Apartado 6.1. Una variable aleatoria es un número que depende del azar. Se escribe con una letra mayúscula.'),
    (2, 'La pregunta que lo decide todo: ¿se cuenta o se mide? Si se cuenta, como las reclamaciones de un mes, es discreta. Si se mide, como el tiempo, es continua.'),
    (3, 'Y antes de calcular nada, hay que pasar las palabras a símbolos sin equivocarse. Al menos 2, o 2 o más, es mayor o igual que 2: el 2 entra. Más de 2 es mayor que 2: el 2 no entra, empieza en el 3. Como mucho 2 es menor o igual que 2: 0, 1 o 2. Y menos de 2 es menor que 2: 0 o 1.'),
    (4, 'El truco para leer los símbolos: si llevan la rayita debajo, el número entra. Sin rayita, se queda fuera.'),
], layout='full'))
# 6.2
S.append(Scene('6.2.', 'Discretas: tabla, media y varianza', 'mano', [
    T(['x', '0', '1', '2', '3'], [['P(X = x)', '0,2', '0,4', '0,3', '0,1'], ['x · p', '0', '0,4', '0,6', '0,3'], ['x² · p', '0', '0,4', '1,2', '0,9']]),
    Step(1, 'Al menos 2: 0,3 + 0,1 = **0,4**'),
    Step(2, 'Media: 0 + 0,4 + 0,6 + 0,3 = **1,3**'),
    Step(3, 'Varianza: 2,5 − 1,3² = 2,5 − 1,69 = **0,81** → σ = **0,9**'),
    XL('=SUMAPRODUCTO(A2:A5;B2:B5)', '→ 1,3, la media'),
], [
    (1, 'Apartado 6.2. Una variable discreta se describe con una tabla: cada valor y su probabilidad. El ejemplo de clase: candidatos que aprueban un proceso, de 0 a 3. Las probabilidades suman 1. Debajo, añade dos filas: x por p, y x al cuadrado por p.'),
    (2, 'Que aprueben al menos dos: el 2 o el 3. 0,3 más 0,1: 0,4.'),
    (3, 'La media es la suma de la fila x por p: 1,3 candidatos. Es la misma media ponderada del Tema 1, con probabilidades en vez de frecuencias.'),
    (4, 'Y la varianza: la suma de la fila de los cuadrados, 2,5, menos la media al cuadrado, 1,69. Da 0,81. La desviación típica es la raíz: 0,9.'),
    (5, 'En Excel, la media sale con SUMAPRODUCTO de los valores y las probabilidades.'),
]))
# 6.3
S.append(Scene('6.3.', 'Continuas: la probabilidad es un área', 'teo', [
    Img('t6_uniforme.svg', 780),
    Li('La probabilidad es **el área bajo la curva**. El área total vale 1.'),
    Li('**Uniforme (a, b):** todo igual de probable → un rectángulo. P(entre c y d) = **(d − c) ÷ (b − a)**.'),
    Ojo('En las continuas, P(X = 3) = **0**. Así que **X < 3 y X ≤ 3 son lo mismo**.'),
], [
    (1, 'Apartado 6.3: las variables continuas. Aquí no hay tabla, hay una curva. Y la regla es una sola: la probabilidad es el área bajo la curva. El área total es 1.'),
    (2, 'Lo ves con la uniforme. Si el retraso del profesor puede ser cualquier valor entre 0 y 5 minutos, todos igual de probables, la curva es un rectángulo de altura un quinto, 0,2.'),
    (3, 'Probabilidad de que el retraso esté entre 0 y 2 minutos: base por altura, 2 por 0,2, 0,4. O, más rápido: el trozo que te piden entre el total, 2 entre 5.'),
    (4, 'Y un detalle: en una continua, un punto no tiene área, así que la probabilidad de un valor exacto es 0. Por eso aquí da igual que el símbolo lleve rayita o no.'),
]))
# 6.4
S.append(Scene('6.4.', 'Contar grupos', 'teo', [
    F('n! = n · (n − 1) ··· 1 &nbsp;&nbsp;&nbsp; 4! = 24'),
    F('C(n, k) = ' + frac('n!', 'k! · (n − k)!')),
    Step(1, 'Grupos de 4 con 10 personas: ' + '(10 · 9 · 8 · 7) ÷ (4 · 3 · 2 · 1) = 5040 ÷ 24 = **210**'),
    Truco('En la calculadora: tecla **nCr**. 10 nCr 4 = 210. En Excel: **=COMBINAT(10;4)**.'),
], [
    (1, 'Apartado 6.4: dos herramientas para contar. El factorial, n con exclamación, es multiplicar desde n hasta 1. 4 factorial es 24, y cuenta de cuántas formas se pueden ordenar 4 cosas.'),
    (2, 'Y el número combinatorio, n sobre k: cuántos grupos de k se pueden hacer con n personas, sin importar el orden.'),
    (3, 'Grupos de 4 con 10 personas: arriba, 10 por 9 por 8 por 7; abajo, 4 factorial. 5040 entre 24: 210 grupos.'),
    (4, 'En la calculadora científica es la tecla nCr: 10, nCr, 4. Y en Excel, COMBINAT.'),
]))
# 6.5
S.append(Scene('6.5.', 'Binomial', 'teo', [
    Li('**n pruebas** independientes, cada una con **la misma p** de éxito. X = número de éxitos.'),
    F('P(X = x) = C(n, x) · pˣ · (1 − p)ⁿ⁻ˣ'),
    F('μ = n · p &nbsp;&nbsp;&nbsp; σ² = n · p · (1 − p)'),
    Step(1, '10 trabajadores, p = 0,7. Media 10 · 0,7 = **7**. P(X ≥ 8) = 0,2335 + 0,1211 + 0,0282 = **0,383**'),
    Truco('**Al menos uno** = 1 − P(X = 0) = **1 − (1 − p)ⁿ**. Haz siempre la cuenta más corta.'),
    XL('=DISTR.BINOM.N(8;10;0,7;FALSO)', 'FALSO: P(X = 8) · VERDADERO: acumulada'),
], [
    (1, 'Apartado 6.5: la binomial. Hay n pruebas independientes, cada una con la misma probabilidad de éxito, p. Y X cuenta cuántos éxitos hay.'),
    (2, 'La fórmula tiene tres trozos: el combinatorio, que cuenta en qué pruebas caen los éxitos; p elevado a x, los éxitos; y 1 menos p elevado a n menos x, los fracasos.'),
    (3, 'La media es n por p, y la varianza, n por p por 1 menos p.'),
    (4, 'Ejemplo de clase: 10 trabajadores se presentan a una promoción y cada uno la supera con 0,7. De media la superan 7. Que la superen al menos 8 es el 8, el 9 o el 10: sumando las tres, 0,383.'),
    (5, 'El truco más útil: al menos uno es 1 menos ninguno. Y ninguno en una binomial es muy fácil: todos fracasan, 1 menos p elevado a n.'),
    (6, 'En Excel, DISTR.BINOM.N. Con FALSO da la probabilidad de un valor exacto; con VERDADERO, la acumulada.'),
]))
# 6.6
S.append(Scene('6.6.', 'Hipergeométrica', 'teo', [
    Li('Se eligen **n sin devolver** de un grupo **pequeño**: N en total, D con la característica.'),
    F('P(X = x) = ' + frac('C(D, x) · C(N − D, n − x)', 'C(N, n)')),
    Step(1, 'Bolsa con 8 rojas y 12 negras; saco 5. P(2 rojas) = C(8,2) · C(12,3) ÷ C(20,5) = 28 · 220 ÷ 15 504 = **0,397**'),
    Truco('Comprueba que cuadran: 8 + 12 = **20** y 2 + 3 = **5**.'),
    Li('Si **N ≥ 50 y N ≥ 10 · n**, se puede usar la **binomial** con p = D ÷ N.'),
], [
    (1, 'Apartado 6.6: la hipergeométrica. Se usa cuando se eligen n personas sin devolverlas, de un grupo pequeño. Te dan el total, N, y cuántos tienen la característica, D.'),
    (2, 'Arriba, de cuántas formas eliges x de los D buenos y el resto de los otros. Abajo, de cuántas formas eliges n de todos. Es casos favorables entre casos posibles.'),
    (3, 'Ejemplo de clase: una bolsa con 8 bolas rojas y 12 negras, y sacamos 5 sin devolver. Exactamente 2 rojas: 28 por 220, entre 15 504. Da 0,397.'),
    (4, 'Un truco para no equivocarte: los números de arriba tienen que sumar los de abajo. 8 más 12 es 20, y 2 más 3 es 5.'),
    (5, 'Y si la población es grande comparada con la muestra, sacar a una persona casi no cambia nada, y se puede usar la binomial, que es más fácil.'),
]))
# 6.7
S.append(Scene('6.7.', 'Geométrica', 'teo', [
    Li('Cuenta los **fracasos antes del primer éxito**.'),
    F('P(X = x) = (1 − p)ˣ · p &nbsp;&nbsp;&nbsp; μ = ' + frac('1 − p', 'p')),
    Step(1, 'Carné con p = 0,4. A la 1.ª: **0,4**. A la 2.ª: 0,6 · 0,4 = **0,24**. A la 3.ª: 0,6² · 0,4 = **0,144**'),
    Ojo('**Fracasos = intentos − 1.** Aprobar en el **cuarto** intento son **3** fracasos: 0,6³ · 0,4.'),
    Truco('**Más de k intentos** = fallar los k primeros: **(1 − p)ᵏ**.'),
], [
    (1, 'Apartado 6.7: la geométrica. Cuenta cuántos fracasos hay antes del primer éxito.'),
    (2, 'La fórmula se entiende sola: x fracasos seguidos, y luego un éxito.'),
    (3, 'El ejemplo del carné de conducir, con probabilidad de aprobar 0,4. Aprobar a la primera, 0,4. A la segunda, un suspenso y un aprobado: 0,24. A la tercera, dos suspensos y un aprobado: 0,144.'),
    (4, 'El error más típico: los fracasos son los intentos menos uno. Aprobar en el cuarto intento son tres suspensos y luego el aprobado.'),
    (5, 'Y necesitar más de k intentos es suspender los k primeros: 1 menos p, elevado a k.'),
]))
# 6.8
S.append(Scene('6.8.', 'Poisson', 'teo', [
    Li('Cuenta sucesos en un **intervalo de tiempo**. Solo necesita **λ**, la **media** en ese intervalo.'),
    F('P(X = x) = e<sup>−λ</sup> · ' + frac('λˣ', 'x!') + ' &nbsp;&nbsp;&nbsp; μ = σ² = λ'),
    Step(1, '3 pedidos por minuto. Ninguno: e⁻³ = **0,0498**. Exactamente 2: e⁻³ · 9 ÷ 2 = **0,2240**'),
    Ojo('**Si cambia el intervalo, cambia λ.** En 3 minutos, λ = 9.'),
    XL('=POISSON.DIST(2;3;FALSO)', '→ 0,2240'),
], [
    (1, 'Apartado 6.8: la Poisson. Cuenta cuántas veces pasa algo en un intervalo: pedidos por minuto, accidentes por semana. Solo necesita un número, lambda, la media en ese intervalo.'),
    (2, 'La fórmula usa el número e, que en la calculadora es la tecla e elevado a x. Y una curiosidad: en la Poisson la media y la varianza son iguales, las dos valen lambda.'),
    (3, 'Ejemplo de clase: 3 pedidos por minuto de media. Ningún pedido: e elevado a menos 3, 0,0498. Exactamente 2: e elevado a menos 3, por 9, entre 2: 0,2240.'),
    (4, 'Y cuidado: lambda es la media en el intervalo que te preguntan. Si son 3 por minuto y preguntan por 3 minutos, lambda es 9.'),
    (5, 'En Excel, POISSON.DIST.'),
]))
# 6.9
S.append(Scene('6.9.', '¿Qué modelo uso?', 'res', [
    T(['Si el enunciado…', 'Modelo'], [['Da una tabla de valores y probabilidades', 'Discreta con tabla'], ['n pruebas, misma p («el 10 % de…»)', '**Binomial**'], ['De un grupo pequeño, sin devolver («de 20, 12 son…»)', '**Hipergeométrica**'], ['«En qué intento», «hasta el primer…»', '**Geométrica**'], ['Una media por unidad de tiempo («3 al mes»)', '**Poisson**'], ['Algo que se mide, con media y desviación', '**Normal**']]),
], [
    (1, 'Apartado 6.9, el más importante para el examen: qué modelo es. Si te dan una tabla, es una discreta con tabla. Si hay un número fijo de pruebas con la misma probabilidad, binomial. Si eliges de un grupo pequeño sin devolver, y te dicen cuántos hay de cada, hipergeométrica. Si preguntan en qué intento, geométrica. Si te dan una media por unidad de tiempo, Poisson. Y si es algo que se mide, con media y desviación típica, la normal. Practica reconocerlo sin calcular nada.'),
], layout='full'))
# 6.10
S.append(Scene('6.10.', 'La distribución normal', 'teo', [
    Img('t6_tres_sigmas.svg', 820),
    Li('Campana **simétrica**. N(μ, σ): **μ** dice dónde está el centro; **σ**, lo ancha que es.'),
    F('Tipificar: Z = ' + frac('X − μ', 'σ')),
    Li('Z dice **a cuántas desviaciones típicas** está el valor de la media.'),
], [
    (1, 'Apartado 6.10: la normal, la campana de Gauss. Es simétrica: la mayoría de los valores están cerca de la media, y cuanto más te alejas, menos hay.'),
    (2, 'Se escribe N de mu y sigma. Mu, la media, dice dónde está el centro. Sigma, la desviación típica, dice lo ancha que es: más sigma, campana más baja y más ancha.'),
    (3, 'Hay infinitas normales, pero solo una tabla, la de la normal estándar, con media 0 y desviación 1. Para usarla se tipifica: al valor se le resta la media y se divide entre la desviación típica.'),
    (4, 'Z dice a cuántas desviaciones típicas está el valor de la media. Z igual a 1 es una desviación por encima.'),
]))
# 6.11
S.append(Scene('6.11.', 'La tabla de la normal', 'teo', [
    Li('La tabla da **siempre el área a la izquierda**: P(Z ≤ z). Fila 1,5 y columna 0,04 → P(Z ≤ 1,54).'),
    Row(Img('t6_z_der.svg', 620), Img('t6_z_neg.svg', 620)),
], [
    (1, 'Apartado 6.11: la tabla. Da siempre lo mismo: el área a la izquierda de z. La fila es el número con un decimal, y la columna, el segundo decimal.'),
    (2, 'A la derecha de 1,5: 1 menos la tabla, 1 menos 0,9332, 0,0668. Y la tabla no tiene negativos, pero la campana es simétrica: la cola de menos 1,6 es igual que la de más 1,6.'),
], layout='full'))
S.append(Scene('6.11.', 'Los cuatro casos', 'res', [
    T(['Te piden', 'Cómo'], [['A la izquierda', 'Directo de la tabla'], ['A la derecha', '**1 − tabla**'], ['z negativo', 'Date la vuelta: P(Z ≤ −a) = 1 − P(Z ≤ a)'], ['Entre dos valores', 'Tabla del grande − tabla del pequeño']]),
    Truco('**Dibuja siempre la campana** y sombrea lo que te piden antes de mirar la tabla.'),
], [
    (1, 'Así salen todos los casos. A la izquierda, directo. A la derecha, 1 menos la tabla. Un z negativo, dándole la vuelta. Y entre dos valores, la tabla del grande menos la del pequeño.'),
    (2, 'El mejor consejo: dibuja siempre la campana y sombrea lo que te piden. Si sombreas a la derecha, sabes que toca 1 menos.'),
], layout='full'))
S.append(Scene('6.11.', 'Al revés: del porcentaje al valor', 'mano', [
    T(['Área a la izquierda', 'z'], [['0,90', '1,28'], ['0,95', '**1,645**'], ['0,99', '2,33']]),
    F('x = μ + z · σ'),
    Enun('Solicitudes N(20, 5). ¿Desde qué tiempo está el **5 %** que más tarda?'),
    Step(1, 'Deja el 95 % a la izquierda → z = **1,645**'),
    Step(2, 'x = 20 + 1,645 · 5 = **28,2 minutos**'),
    Li('**Regla:** μ ± 2σ tiene el **95,45 %**; μ ± 3σ, el **99,73 %**.'),
], [
    (1, 'A veces te dan el porcentaje y piden el valor. Se busca la probabilidad dentro de la tabla y se lee el z. Tres que conviene saberse: 1,28 para el 90 por ciento, 1,645 para el 95, y 2,33 para el 99.'),
    (2, 'Y después se destipifica: el valor es la media más z por la desviación típica.'),
    (3, 'Un ejemplo del boletín: el tiempo de una solicitud es normal con media 20 y desviación 5. ¿A partir de qué tiempo está el 5 por ciento que más tarda?'),
    (4, 'Si arriba queda el 5 por ciento, a la izquierda queda el 95: z igual a 1,645.'),
    (5, 'Y destipificando: 20 más 1,645 por 5, 28,2 minutos.'),
    (6, 'Una regla para cualquier normal: entre la media menos dos desviaciones y la media más dos está el 95,45 por ciento de los datos. Con tres desviaciones, el 99,73.'),
]))
# 6.13
S.append(Scene('6.13.', 'Aproximar por la normal', 'teo', [
    T(['Modelo', 'Cuándo', 'Se aproxima por'], [['Binomial', 'n > 30', 'N(n · p, √(n · p · q))'], ['Poisson', 'λ > 10', 'N(λ, √λ)']]),
    Step(1, 'Bi(50; 0,6): μ = 30, σ = √12 = 3,46'),
    Step(2, 'P(X > 40) ≈ P(Z > (40 − 30) ÷ 3,46) = P(Z > 2,89) = **0,002**'),
    Li('**Teorema central del límite:** con muestras grandes, la media de la muestra es casi normal.'),
], [
    (1, 'Apartado 6.13. Cuando los números son grandes, la binomial y la Poisson se parecen a la normal y se pueden aproximar por ella. La binomial, si n es mayor que 30. La Poisson, si lambda es mayor que 10. La normal se construye con la media y la desviación típica del modelo original.'),
    (2, 'Ejemplo de clase: una binomial de 50 y 0,6. Media 30. Desviación típica, raíz de 50 por 0,6 por 0,4, raíz de 12: 3,46.'),
    (3, 'Probabilidad de más de 40: tipificamos con esa media y esa desviación. 40 menos 30, entre 3,46: 2,89. Y 1 menos la tabla: 0,002.'),
    (4, 'Todo esto se apoya en el teorema central del límite: si tomas muestras grandes, la media de la muestra se comporta casi como una normal. Por eso la normal aparece en todas partes.'),
]))
S.append(Scene('', '', 'title', card('Tema 6', 'Fin del Tema 6', 'Ahora: el boletín del Tema 6 y las **Prácticas 12, 13 y 14**.'), [
    (3, 'Y hasta aquí el Tema 6. En la guía tienes el boletín con los 25 ejercicios resueltos y las prácticas 12, 13 y 14. Primer paso de cada ejercicio: qué cuenta X y qué modelo sigue.'),
]))
