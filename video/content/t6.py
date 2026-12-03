import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't6', 'tab': 'Tema 6', 'color': 't6'}
S = []
S.append(Scene('', '', 'title', card('Tema 6', 'Variables aleatorias', 'Modelos de probabilidad: binomial, Poisson, normal'), [
    (3, 'Tema 6: variables aleatorias. Ya no se trabaja con sucesos, sino con números que dependen del azar: cuántos candidatos aprueban, cuántas reclamaciones llegan en un mes o cuántos minutos se tarda en tramitar una solicitud. Casi todos los ejercicios corresponden a unos pocos modelos. El trabajo consiste en identificar el modelo y aplicar su fórmula.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Contenido</h1>', toc([('6.1', 'Variables y símbolos'), ('6.2', 'Discretas: tabla, media, varianza'), ('6.3', 'Continuas y uniforme'), ('6.4', 'Combinatorio'), ('6.5–6.8', 'Binomial, hipergeométrica, geométrica, Poisson'), ('6.9', 'Elegir el modelo'), ('6.10–6.11', 'La normal y su tabla'), ('6.13', 'Aproximar por la normal')])], [
    (2, 'Estos son los apartados. Los más importantes son los cuatro modelos discretos, cómo distinguirlos, y la normal con su tabla.'),
]))
# 6.1
S.append(Scene('6.1.', 'Qué es una variable aleatoria', 'teo', [
    Li('Asigna **un número a cada resultado** de un experimento aleatorio. Se escribe con mayúscula: X, Y.'),
    T(['¿Se cuenta o se mide?', 'Tipo', 'Ejemplo'], [['Se **cuenta**', 'Discreta', 'Reclamaciones al mes: 0, 1, 2…'], ['Se **mide**', 'Continua', 'Minutos que tarda una tarea']]),
    T(['El enunciado dice', 'Símbolo', 'Con el 2'], [['al menos 2, 2 o más', 'X ≥ 2', '2, 3, 4… (el 2 entra)'], ['más de 2', 'X > 2', '3, 4, 5… (el 2 no)'], ['como mucho 2, hasta 2', 'X ≤ 2', '0, 1 o 2'], ['menos de 2', 'X < 2', '0 o 1']]),
    Li('El símbolo con **raya debajo** (≥, ≤) **incluye** el número; sin raya (>, <), lo excluye.'),
], [
    (1, 'Apartado 6.1. Una variable aleatoria asigna un número a cada resultado de un experimento aleatorio. Se escribe con una letra mayúscula.'),
    (2, 'Para clasificarla basta una pregunta: ¿se cuenta o se mide? Si se cuenta, como las reclamaciones de un mes, es discreta. Si se mide, como el tiempo, es continua.'),
    (3, 'Antes de calcular hay que traducir el enunciado a símbolos. Al menos 2, o 2 o más, es mayor o igual que 2: el 2 se incluye. Más de 2 es mayor que 2: el 2 no se incluye, se empieza en el 3. Como mucho 2 es menor o igual que 2: 0, 1 o 2. Y menos de 2 es menor que 2: 0 o 1.'),
    (4, 'Para leer los símbolos: el que lleva una raya debajo incluye el número; el que no la lleva, lo excluye.'),
], layout='full'))
# 6.2
S.append(Scene('6.2.', 'Discretas: tabla, media y varianza', 'mano', [
    T(['x', '0', '1', '2', '3'], [['P(X = x)', '0,2', '0,4', '0,3', '0,1'], ['x · p', '0', '0,4', '0,6', '0,3'], ['x² · p', '0', '0,4', '1,2', '0,9']]),
    Step(1, 'Al menos 2: 0,3 + 0,1 = **0,4**'),
    Step(2, 'Media: 0 + 0,4 + 0,6 + 0,3 = **1,3**'),
    Step(3, 'Varianza: 2,5 − 1,3² = 2,5 − 1,69 = **0,81** → σ = **0,9**'),
    XL('=SUMAPRODUCTO(A2:A5;B2:B5)', '→ 1,3, la media'),
], [
    (1, 'Apartado 6.2. Una variable discreta se describe con una tabla: cada valor y su probabilidad. El ejemplo de clase: candidatos que aprueban un proceso, de 0 a 3. Las probabilidades suman 1. Se añaden dos filas: x por p, y x al cuadrado por p.'),
    (2, 'Probabilidad de que aprueben al menos dos: se suman los valores 2 y 3. 0,3 más 0,1, 0,4.'),
    (3, 'La media es la suma de la fila x por p: 1,3 candidatos. Es la media ponderada del Tema 1, con probabilidades en lugar de frecuencias.'),
    (4, 'La varianza es la suma de la fila de los cuadrados, 2,5, menos la media al cuadrado, 1,69: 0,81. La desviación típica es su raíz cuadrada, 0,9.'),
    (5, 'En Excel, la media se calcula con SUMAPRODUCTO de los valores y las probabilidades.'),
]))
# 6.3
S.append(Scene('6.3.', 'Continuas: la probabilidad es un área', 'teo', [
    Img('t6_uniforme.svg', 780),
    Li('La probabilidad es **el área bajo la curva**. El área total vale 1.'),
    Li('**Uniforme (a, b):** todos los valores igual de probables → un rectángulo. P(entre c y d) = **(d − c)/(b − a)**.'),
    Ojo('En las continuas, P(X = 3) = **0**. Por eso **P(X < 3) = P(X ≤ 3)**.'),
], [
    (1, 'Apartado 6.3: variables continuas. No se describen con una tabla, sino con una curva, la función de densidad. La probabilidad es el área bajo esa curva, y el área total vale 1.'),
    (2, 'El caso más sencillo es la uniforme. Si el retraso del profesor puede ser cualquier valor entre 0 y 5 minutos, todos igual de probables, la densidad es un rectángulo de altura un quinto, 0,2.'),
    (3, 'Probabilidad de que el retraso esté entre 0 y 2 minutos: base por altura, 2 por 0,2, 0,4. Es lo mismo que dividir la longitud del intervalo pedido entre la longitud total: 2 entre 5.'),
    (4, 'En una variable continua, un punto no tiene área, así que la probabilidad de un valor exacto es 0. Por eso, en las continuas, menor que y menor o igual que dan la misma probabilidad.'),
]))
# 6.4
S.append(Scene('6.4.', 'Contar grupos', 'teo', [
    F('n! = n · (n − 1) ··· 1 &nbsp;&nbsp;&nbsp; 4! = 24'),
    F('C(n, k) = ' + frac('n!', 'k! · (n − k)!')),
    Step(1, 'Grupos de 4 con 10 personas: ' + '(10 · 9 · 8 · 7)/(4 · 3 · 2 · 1) = 5040/24 = **210**'),
    Li('**Calculadora:** tecla **nCr**, 10 nCr 4 = 210. **Excel:** =COMBINAT(10;4).'),
], [
    (1, 'Apartado 6.4: dos herramientas de recuento. El factorial de n es el producto de todos los números desde n hasta 1. 4 factorial es 24: el número de formas de ordenar 4 elementos.'),
    (2, 'El número combinatorio, n sobre k, es el número de grupos de k elementos que se pueden formar con n, sin importar el orden.'),
    (3, 'Grupos de 4 con 10 personas: en el numerador, 10 por 9 por 8 por 7; en el denominador, 4 factorial. 5040 entre 24: 210 grupos.'),
    (4, 'En la calculadora científica se usa la tecla nCr: 10, nCr, 4. En Excel, la función COMBINAT.'),
]))
# 6.5
S.append(Scene('6.5.', 'Binomial', 'teo', [
    Li('**n pruebas** independientes, cada una con **la misma p** de éxito. X = número de éxitos.'),
    F('P(X = x) = C(n, x) · pˣ · (1 − p)ⁿ⁻ˣ'),
    F('μ = n · p &nbsp;&nbsp;&nbsp; σ² = n · p · (1 − p)'),
    Step(1, '10 trabajadores, p = 0,7. Media 10 · 0,7 = **7**. P(X ≥ 8) = 0,2335 + 0,1211 + 0,0282 = **0,383**'),
    Li('**Al menos uno** = 1 − P(X = 0) = **1 − (1 − p)ⁿ**.'),
    XL('=DISTR.BINOM.N(8;10;0,7;FALSO)', 'FALSO: P(X = 8) · VERDADERO: acumulada'),
], [
    (1, 'Apartado 6.5: distribución binomial. Se realizan n pruebas independientes, cada una con la misma probabilidad de éxito, p. X es el número de éxitos.'),
    (2, 'La fórmula tiene tres factores: el número combinatorio, que cuenta las posibles posiciones de los éxitos; p elevado a x, la probabilidad de los éxitos; y 1 menos p elevado a n menos x, la de los fracasos.'),
    (3, 'La media es n por p, y la varianza, n por p por 1 menos p.'),
    (4, 'Ejemplo de clase: 10 trabajadores se presentan a una promoción y cada uno la supera con probabilidad 0,7. La media es 7. Que la superen al menos 8 incluye los valores 8, 9 y 10: la suma de las tres probabilidades es 0,383.'),
    (5, 'Un resultado muy utilizado: la probabilidad de al menos un éxito es 1 menos la de ninguno. Y ninguno significa que fracasan todas las pruebas: 1 menos p, elevado a n.'),
    (6, 'En Excel, DISTR.BINOM.N. Con FALSO devuelve la probabilidad de un valor exacto; con VERDADERO, la probabilidad acumulada.'),
]))
# 6.6
S.append(Scene('6.6.', 'Hipergeométrica', 'teo', [
    Li('Se eligen **n sin devolver** de un grupo **pequeño**: N en total, D con la característica.'),
    F('P(X = x) = ' + frac('C(D, x) · C(N − D, n − x)', 'C(N, n)')),
    Step(1, 'Bolsa con 8 rojas y 12 negras; se extraen 5. P(2 rojas) = C(8,2) · C(12,3)/C(20,5) = 28 · 220/15 504 = **0,397**'),
    Li('**Comprobación:** 8 + 12 = **20** y 2 + 3 = **5**.'),
    Li('Si la población es **al menos 50 y al menos diez veces la muestra**, se puede usar la **binomial** con p = D/N.'),
], [
    (1, 'Apartado 6.6: distribución hipergeométrica. Se usa cuando se eligen n elementos sin reemplazamiento de un grupo pequeño. Los datos son el total, N, y cuántos tienen la característica, D.'),
    (2, 'El numerador cuenta las formas de elegir x elementos entre los D que tienen la característica y el resto entre los demás. El denominador, las formas de elegir n entre el total. Es la regla de Laplace: casos favorables entre casos posibles.'),
    (3, 'Ejemplo de clase: una bolsa con 8 bolas rojas y 12 negras, de la que se extraen 5 sin reemplazamiento. Probabilidad de exactamente 2 rojas: 28 por 220, entre 15 504, 0,397.'),
    (4, 'Para comprobar el planteamiento: los números de los combinatorios del numerador deben sumar los del denominador. 8 más 12 es 20, y 2 más 3 es 5.'),
    (5, 'Si la población es grande en comparación con la muestra, extraer un elemento apenas cambia las proporciones, y se puede usar la binomial, que tiene cálculos más sencillos.'),
]))
# 6.7
S.append(Scene('6.7.', 'Geométrica', 'teo', [
    Li('Cuenta los **fracasos antes del primer éxito**.'),
    F('P(X = x) = (1 − p)ˣ · p &nbsp;&nbsp;&nbsp; μ = ' + frac('1 − p', 'p')),
    Step(1, 'Carné con p = 0,4. A la 1.ª: **0,4**. A la 2.ª: 0,6 · 0,4 = **0,24**. A la 3.ª: 0,6² · 0,4 = **0,144**'),
    Ojo('**Fracasos = intentos − 1.** Aprobar en el **cuarto** intento son **3** fracasos: 0,6³ · 0,4.'),
    Li('**Más de k intentos** = fracasar en los k primeros: **(1 − p)ᵏ**.'),
], [
    (1, 'Apartado 6.7: distribución geométrica. X es el número de fracasos antes del primer éxito.'),
    (2, 'La fórmula corresponde a x fracasos seguidos de un éxito.'),
    (3, 'Ejemplo del carné de conducir, con probabilidad de aprobar 0,4. Aprobar en el primer intento: 0,4. En el segundo, un suspenso y un aprobado: 0,24. En el tercero, dos suspensos y un aprobado: 0,144.'),
    (4, 'El error más frecuente es confundir intentos y fracasos. El número de fracasos es el de intentos menos uno: aprobar en el cuarto intento supone tres suspensos y después el aprobado.'),
    (5, 'Necesitar más de k intentos equivale a suspender los k primeros: 1 menos p, elevado a k.'),
]))
# 6.8
S.append(Scene('6.8.', 'Poisson', 'teo', [
    Li('Cuenta sucesos en un **intervalo de tiempo**. Solo necesita **λ**, la **media** en ese intervalo.'),
    F('P(X = x) = e<sup>−λ</sup> · ' + frac('λˣ', 'x!') + ' &nbsp;&nbsp;&nbsp; μ = σ² = λ'),
    Step(1, '3 pedidos por minuto. Ninguno: e⁻³ = **0,0498**. Exactamente 2: e⁻³ · 9 ÷ 2 = **0,2240**'),
    Ojo('**Si cambia el intervalo, cambia λ.** En 3 minutos, λ = 9.'),
    XL('=POISSON.DIST(2;3;FALSO)', '→ 0,2240'),
], [
    (1, 'Apartado 6.8: distribución de Poisson. Cuenta el número de veces que ocurre un suceso en un intervalo: pedidos por minuto, accidentes por semana. Su único parámetro es lambda, la media en ese intervalo.'),
    (2, 'La fórmula usa el número e; en la calculadora, la tecla e elevado a x. En la Poisson, la media y la varianza son iguales: ambas valen lambda.'),
    (3, 'Ejemplo de clase: 3 pedidos por minuto de media. Ningún pedido: e elevado a menos 3, 0,0498. Exactamente 2: e elevado a menos 3, por 9, entre 2: 0,2240.'),
    (4, 'Lambda es la media en el intervalo de la pregunta. Si la media es 3 por minuto y se pregunta por 3 minutos, lambda es 9.'),
    (5, 'En Excel, la función POISSON.DIST.'),
]))
# 6.9
S.append(Scene('6.9.', 'Elegir el modelo', 'res', [
    T(['Si el enunciado…', 'Modelo'], [['Da una tabla de valores y probabilidades', 'Discreta con tabla'], ['n pruebas, misma p («el 10 % de…»)', '**Binomial**'], ['De un grupo pequeño, sin devolver («de 20, 12 son…»)', '**Hipergeométrica**'], ['«En qué intento», «hasta el primer…»', '**Geométrica**'], ['Una media por unidad de tiempo («3 al mes»)', '**Poisson**'], ['Algo que se mide, con media y desviación', '**Normal**']]),
], [
    (1, 'Apartado 6.9, el más importante para el examen: elegir el modelo. Si el enunciado da una tabla de valores y probabilidades, es una discreta con tabla. Si hay un número fijo de pruebas con la misma probabilidad, binomial. Si se eligen elementos de un grupo pequeño sin reemplazamiento y se indica cuántos hay de cada tipo, hipergeométrica. Si se pregunta en qué intento ocurre el primer éxito, geométrica. Si se da una media por unidad de tiempo, Poisson. Y si la variable se mide y se dan media y desviación típica, normal. Conviene practicar la identificación del modelo sin hacer cálculos.'),
], layout='full'))
# 6.10
S.append(Scene('6.10.', 'La distribución normal', 'teo', [
    Img('t6_tres_sigmas.svg', 820),
    Li('Campana **simétrica**. N(μ, σ): **μ** indica el centro; **σ**, la dispersión.'),
    F('Tipificar: Z = ' + frac('X − μ', 'σ')),
    Li('Z indica **a cuántas desviaciones típicas** está el valor de la media.'),
], [
    (1, 'Apartado 6.10: distribución normal, o campana de Gauss. Es simétrica respecto a la media: la mayoría de los valores están cerca de ella, y cuanto más se alejan, menos frecuentes son.'),
    (2, 'Se escribe N de mu y sigma. Mu, la media, indica dónde está el centro. Sigma, la desviación típica, indica la dispersión: a mayor sigma, campana más baja y más ancha.'),
    (3, 'Hay infinitas normales, pero solo una tabla: la de la normal estándar, con media 0 y desviación típica 1. Para usarla se tipifica: al valor se le resta la media y el resultado se divide entre la desviación típica.'),
    (4, 'Z indica a cuántas desviaciones típicas está el valor de la media. Z igual a 1 significa una desviación típica por encima de la media.'),
]))
# 6.11
S.append(Scene('6.11.', 'La tabla de la normal', 'teo', [
    Li('La tabla da **siempre el área a la izquierda**: P(Z ≤ z). Fila 1,5 y columna 0,04 → P(Z ≤ 1,54).'),
    Row(Img('t6_z_der.svg', 620), Img('t6_z_neg.svg', 620)),
], [
    (1, 'Apartado 6.11: la tabla de la normal estándar. Da siempre el área a la izquierda de z. La fila corresponde al entero y el primer decimal; la columna, al segundo decimal.'),
    (2, 'El área a la derecha de 1,5 es 1 menos el valor de la tabla: 1 menos 0,9332, 0,0668. La tabla no incluye valores negativos, pero la campana es simétrica: el área a la izquierda de menos 1,6 es igual que el área a la derecha de 1,6.'),
], layout='full'))
S.append(Scene('6.11.', 'Los cuatro casos', 'res', [
    T(['Área pedida', 'Cálculo'], [['A la izquierda', 'Directo de la tabla'], ['A la derecha', '**1 − tabla**'], ['z negativo', 'Simetría: P(Z ≤ −a) = 1 − P(Z ≤ a)'], ['Entre dos valores', 'Tabla del mayor − tabla del menor']]),
    Li('**Antes de consultar la tabla:** dibujar la campana y sombrear el área pedida.'),
], [
    (1, 'Todos los casos se reducen a cuatro. Área a la izquierda: lectura directa. A la derecha: 1 menos el valor de la tabla. Con z negativo, se aplica la simetría. Y entre dos valores, el valor de la tabla del mayor menos el del menor.'),
    (2, 'Antes de consultar la tabla conviene dibujar la campana y sombrear el área pedida. Si el área sombreada está a la derecha, el cálculo es 1 menos el valor de la tabla.'),
], layout='full'))
S.append(Scene('6.11.', 'Del porcentaje al valor', 'mano', [
    T(['Área a la izquierda', 'z'], [['0,90', '1,28'], ['0,95', '**1,645**'], ['0,99', '2,33']]),
    F('x = μ + z · σ'),
    Enun('Solicitudes N(20, 5). ¿Desde qué tiempo está el **5 %** que más tarda?'),
    Step(1, 'El 95 % queda a la izquierda → z = **1,645**'),
    Step(2, 'x = 20 + 1,645 · 5 = **28,2 minutos**'),
    Li('**Regla:** μ ± 2σ tiene el **95,45 %**; μ ± 3σ, el **99,73 %**.'),
], [
    (1, 'En algunos ejercicios se da el porcentaje y se pide el valor. Se busca la probabilidad en el interior de la tabla y se lee el z correspondiente. Conviene memorizar tres: 1,28 para el 90 por ciento, 1,645 para el 95 y 2,33 para el 99.'),
    (2, 'Después se destipifica: el valor es la media más z por la desviación típica.'),
    (3, 'Ejemplo del boletín: el tiempo de tramitación de una solicitud es normal con media 20 y desviación típica 5. ¿A partir de qué tiempo se encuentra el 5 por ciento de solicitudes que más tardan?'),
    (4, 'Si a la derecha queda el 5 por ciento, a la izquierda queda el 95: z igual a 1,645.'),
    (5, 'Destipificando: 20 más 1,645 por 5, 28,2 minutos.'),
    (6, 'En cualquier normal, entre la media menos dos desviaciones típicas y la media más dos se encuentra el 95,45 por ciento de los datos. Con tres desviaciones, el 99,73.'),
]))
# 6.13
S.append(Scene('6.13.', 'Aproximar por la normal', 'teo', [
    T(['Modelo', 'Condición', 'Se aproxima por'], [['Binomial', 'n mayor que 30', 'N(n · p, √(n · p · q))'], ['Poisson', 'λ mayor que 10', 'N(λ, √λ)']]),
    Step(1, 'Bi(50; 0,6): μ = 30, σ = √12 = 3,46'),
    Step(2, 'P(X > 40) ≈ P(Z > (40 − 30)/3,46) = P(Z > 2,89) = **0,002**'),
    Li('**Teorema central del límite:** con muestras grandes, la media de la muestra es casi normal.'),
], [
    (1, 'Apartado 6.13. Con valores grandes de los parámetros, la binomial y la Poisson se pueden aproximar por una normal. La binomial, si n es mayor que 30. La Poisson, si lambda es mayor que 10. La normal se construye con la media y la desviación típica del modelo original.'),
    (2, 'Ejemplo de clase: una binomial de parámetros 50 y 0,6. Media, 30. Desviación típica, raíz de 50 por 0,6 por 0,4, es decir, raíz de 12: 3,46.'),
    (3, 'Probabilidad de más de 40: se tipifica con esa media y esa desviación. 40 menos 30, entre 3,46: 2,89. El área a la derecha es 1 menos el valor de la tabla: 0,002.'),
    (4, 'La base de estas aproximaciones es el teorema central del límite: con muestras grandes, la media muestral sigue aproximadamente una distribución normal. Este resultado es el punto de partida del Tema 7.'),
]))
S.append(Scene('', '', 'title', card('Tema 6', 'Fin del Tema 6', 'Siguiente: el boletín del Tema 6 y las **Prácticas 12, 13 y 14**.'), [
    (3, 'Fin del Tema 6. En la guía están el boletín con los 25 ejercicios resueltos y las prácticas 12, 13 y 14. El primer paso de cada ejercicio es definir X y decidir qué modelo sigue.'),
]))
