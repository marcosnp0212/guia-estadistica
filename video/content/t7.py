import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't7', 'tab': 'Tema 7', 'color': 't7'}
S = []
S.append(Scene('', '', 'title', card('Tema 7', 'Inferencia', 'De la muestra a la población: intervalos y contrastes'), [
    (3, 'Tema 7: inferencia estadística. Casi nunca se pueden obtener datos de toda la población. Se toma una muestra y, a partir de ella, se extraen conclusiones sobre la población. Las dos herramientas del tema son el intervalo de confianza y el contraste de hipótesis. Ambas se basan en la distribución normal del Tema 6 y en la t de Student.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Contenido</h1>', toc([('7.1–7.2', 'Muestra, población y estimadores'), ('7.3', 'Qué es un intervalo de confianza'), ('7.4', 'La tabla de la t'), ('7.5–7.6', 'Intervalos para una media'), ('7.7', 'Diferencia de dos medias'), ('7.8', 'Una proporción'), ('7.9–7.10', 'Contrastes, errores y p-valor'), ('7.11', 'Contrastar con un intervalo')])], [
    (2, 'Estos son los apartados. Primero, los intervalos de confianza, que siguen casi todos la misma fórmula. Después, los contrastes, que en este curso solo hay que plantear e interpretar.'),
]))
# 7.1-7.2
S.append(Scene('7.1.', 'De la muestra a la población', 'teo', [
    T(['Población (desconocida)', 'Muestra (se calcula)'], [['Media **μ**', 'x̄ = Σx/n'], ['Varianza **σ²**', 'Cuasivarianza s² = Σ(x − x̄)²/(**n − 1**)'], ['Proporción **p**', 'p̂ = número de «sí»/n']]),
    Ojo('La **cuasivarianza divide entre n − 1**. Datos 2, 4, 6: varianza 8/3 = 2,67; cuasivarianza 8/2 = **4**.'),
    XL('=DESVEST.M(A2:A11)', 'cuasidesviación típica · en la calculadora, la tecla sx'),
], [
    (1, 'Apartados 7.1 y 7.2. Los parámetros de la población son desconocidos: la media mu, la varianza sigma cuadrado y la proporción p. Con la muestra se calculan sus estimadores: la media muestral, la cuasivarianza y la proporción muestral, p gorro.'),
    (2, 'La cuasivarianza se calcula como la varianza, pero dividiendo entre n menos 1. Con los datos 2, 4 y 6, la varianza es 8 entre 3, y la cuasivarianza, 8 entre 2, es decir, 4. En este tema, cuando no se conoce sigma, se usa siempre la cuasivarianza.'),
    (3, 'En Excel, la cuasidesviación típica se calcula con DESVEST punto M, de muestra. En la calculadora, con la tecla s x, no con sigma x.'),
], layout='full'))
# 7.3
S.append(Scene('7.3.', 'Qué es un intervalo de confianza', 'teo', [
    F('estimación ± (valor de la tabla) × (error típico)'),
    Img('t7_intervalos.svg', 560),
    Li('**95 % de confianza:** de cada 100 muestras, unas 95 dan un intervalo que **contiene el valor real**.'),
    Li('**Mayor confianza → intervalo más ancho. Mayor tamaño de muestra → más estrecho.**'),
], [
    (1, 'Apartado 7.3. Un intervalo de confianza es un rango de valores entre los que se espera encontrar el parámetro de la población, con un nivel de confianza determinado. Todos tienen la misma estructura: la estimación, más y menos el valor de la tabla por el error típico. Lo que sigue al más menos es el margen de error.'),
    (2, 'Un 95 por ciento de confianza significa lo siguiente: si se tomaran muchas muestras y con cada una se calculara su intervalo, el 95 por ciento de esos intervalos contendría el valor real. En la figura, 19 de 20.'),
    (3, 'De un intervalo concreto no se sabe si contiene el valor real. Lo que se conoce es que el método acierta el 95 por ciento de las veces.'),
    (4, 'Dos propiedades: a mayor confianza, intervalo más ancho; a mayor tamaño de muestra, intervalo más estrecho.'),
]))
S.append(Scene('7.3.', 'De la confianza a la tabla', 'teo', [
    Img('t7_alfa.svg', 760),
    T(['Confianza', 'α', 'Se busca 1 − α/2', 'z'], [['90 %', '0,10', '0,95', '**1,645**'], ['95 %', '0,05', '0,975', '**1,96**'], ['99 %', '0,01', '0,995', '**2,575**']]),
    Li('**Valores que conviene memorizar:** 1,645 · 1,96 · 2,575.'),
], [
    (1, 'El valor de la tabla se obtiene así. La confianza, uno menos alfa, es el área central de la campana. El resto, alfa, se reparte a partes iguales entre las dos colas: alfa medios en cada una.'),
    (2, 'Por eso se busca en la tabla uno menos alfa medios. Para un 95 por ciento, alfa es 0,05, su mitad 0,025, y se busca 0,975: z igual a 1,96. Para un 90 por ciento, 1,645. Para un 99, 2,575.'),
    (3, 'Estos tres valores aparecen en casi todos los ejercicios y conviene memorizarlos.'),
], layout='full'))
# 7.4
S.append(Scene('7.4.', 'La tabla de la t de Student', 'teo', [
    Li('Si **σ es desconocida**, el valor se toma de la **t de Student**: una campana con colas más gruesas.'),
    T(['g.l.', '0,95', '0,975', '0,995'], [['8', '1,860', '2,306', '3,355'], ['**9**', '1,833', '**2,262**', '3,250'], ['10', '1,812', '2,228', '3,169'], ['∞', '1,645', '1,960', '2,576']]),
    Li('**Fila:** grados de libertad. **Columna:** probabilidad a la izquierda (1 − α/2).'),
    Ojo('Para una media, los grados de libertad son **n − 1**. Con 10 datos, la **fila 9**.'),
], [
    (1, 'Apartado 7.4. Cuando la desviación típica de la población es desconocida y se usa la de la muestra, el valor se toma de la tabla de la t de Student. Es una campana parecida a la normal, pero con las colas más gruesas.'),
    (2, 'La tabla tiene una fila por cada grado de libertad, y una columna por cada probabilidad a la izquierda. Con 9 grados de libertad y 0,975: 2,262.'),
    (3, 'La última fila, la de infinitos grados de libertad, coincide con los valores de la normal. Con muestras muy grandes, la t y la normal son prácticamente iguales.'),
    (4, 'Un error frecuente es tomar n como grados de libertad. Para una media son n menos 1: con 10 datos, se usa la fila 9.'),
]))
# 7.5
S.append(Scene('7.5.', 'Media con σ conocida', 'mano', [
    F('x̄ ± z · ' + frac('σ', '√n')),
    Enun('Horas extra: σ = 3, n = 50, x̄ = 8,4.'),
    Step(1, 'Error típico: 3/√50 = 3/7,071 = **0,4243**'),
    Step(2, '95 %: margen 1,96 · 0,4243 = 0,8316 → **(7,57; 9,23)**'),
], [
    (1, 'Apartado 7.5: intervalo para una media con sigma conocida, es decir, cuando se conoce la desviación típica de la población. La media muestral, más y menos z por sigma entre la raíz de n.'),
    (2, 'Ejemplo de clase: horas extra al mes. Sigma vale 3, la muestra es de 50 empleados y la media es 8,4.'),
    (3, 'Primero, el error típico: 3 entre la raíz de 50, 0,4243.'),
    (4, 'Al 95 por ciento, el margen es 1,96 por 0,4243: 0,83. El intervalo va de 7,57 a 9,23 horas. Con un 95 por ciento de confianza, la media de toda la plantilla está entre esos valores. En los apuntes, el límite superior aparece como 9,0979: es una errata, corresponde al intervalo del 90 por ciento.'),
]))
S.append(Scene('7.5.', 'Confianza y tamaño de muestra', 'teo', [
    Img('t7_tres_ic.svg', 820),
    F('n = ' + frac('z² · σ²', 'E²') + ' → **se redondea al entero superior**'),
    Step(1, 'σ = 3, margen de 0,5 al 95 %: (1,96 · 3/0,5)² = 138,3 → **139 empleados**'),
], [
    (1, 'Con el 90 y el 99 por ciento solo cambia el valor de z. La figura muestra la propiedad anterior: a mayor confianza, intervalo más ancho.'),
    (2, 'Si se pregunta qué tamaño de muestra hace falta para un margen de error E, se despeja n: z por sigma entre E, al cuadrado. El resultado se redondea siempre al entero superior.'),
    (3, 'Por ejemplo, para un margen de media hora al 95 por ciento: 1,96 por 3 entre 0,5, al cuadrado, 138,3. Hacen falta 139 empleados.'),
], layout='full'))
# 7.6
S.append(Scene('7.6.', 'Media con σ desconocida', 'mano', [
    F('x̄ ± t<sub>n−1</sub> · ' + frac('s', '√n')),
    Enun('Satisfacción de 10 empleados: x̄ = 7,65, s = 0,576.'),
    Step(1, 'Error típico: 0,576/√10 = **0,1821**. Grados de libertad: 10 − 1 = **9**'),
    Step(2, '95 %: t = 2,262 → margen 2,262 · 0,1821 = 0,412 → **(7,24; 8,06)**'),
    Li('**σ de la población conocida** → **z**. **Solo datos de la muestra** → **t** con n − 1.'),
], [
    (1, 'Apartado 7.6. Lo habitual es que sigma sea desconocida. En ese caso se usa la cuasidesviación típica de la muestra, s, y la t con n menos 1 grados de libertad. La fórmula es la misma, con s en lugar de sigma y t en lugar de z.'),
    (2, 'Ejemplo de clase: satisfacción laboral de 10 empleados. Media 7,65 y cuasidesviación típica 0,576.'),
    (3, 'Error típico: 0,576 entre la raíz de 10, 0,1821. Grados de libertad: 9.'),
    (4, 'Al 95 por ciento, la t de la fila 9 y la columna 0,975 es 2,262. Margen: 0,412. El intervalo va de 7,24 a 8,06 puntos.'),
    (5, 'Para elegir entre z y t: si el enunciado da la desviación típica de la población, por ejemplo una desviación histórica o conocida, se usa z. Si solo hay datos de la muestra, se usa t.'),
]))
# 7.7
S.append(Scene('7.7.', 'Diferencia de dos medias', 'teo', [
    Li('Sirve para **comparar dos grupos**. La conclusión depende de **si el 0 está dentro del intervalo**.'),
    T(['El intervalo', 'Conclusión'], [['Todo positivo', 'La media 1 es mayor'], ['Todo negativo', 'La media 2 es mayor'], ['Contiene el 0', 'No hay pruebas de que sean distintas']]),
    F('σ conocidas: (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂)'),
], [
    (1, 'Apartado 7.7: intervalo para la diferencia de dos medias. Sirve para comparar dos grupos, dos máquinas o dos equipos. La conclusión depende de si el 0 está dentro del intervalo.'),
    (2, 'Si los dos límites son positivos, la media del grupo 1 es mayor. Si los dos son negativos, la del grupo 2. Si el intervalo contiene el 0, no hay evidencia de que las medias sean distintas.'),
    (3, 'Si se conocen las dos sigmas: la diferencia de medias, más menos z por la raíz de sigma uno al cuadrado entre n uno, más sigma dos al cuadrado entre n dos.'),
], layout='full'))
S.append(Scene('7.7.', 'Con varianzas iguales', 'mano', [
    F('(x̄₁ − x̄₂) ± t<sub>n₁+n₂−2</sub> · S<sub>p</sub> · √(1/n₁ + 1/n₂)'),
    F('S<sub>p</sub>² = ' + frac('(n₁ − 1)s₁² + (n₂ − 1)s₂²', 'n₁ + n₂ − 2')),
    Ojo('Si el enunciado da **cuasivarianzas**, se usan tal cual. Si da **desviaciones**, se elevan al cuadrado.'),
    Step(1, 'Equipo A: n = 8, x̄ = 78,5, s² = 6. Equipo B: n = 7, x̄ = 71, s² = 4,667'),
    Step(2, 'Sₚ² = (7 · 6 + 6 · 4,667)/13 = 70/13 = **5,385**. t con 13 g.l. = **2,160**'),
    Res('IC al 95 % = **(4,91; 10,09)**: límites positivos → el equipo A es más productivo'),
], [
    (1, 'Si las sigmas son desconocidas pero se suponen iguales, se usa la t con n uno más n dos menos 2 grados de libertad.'),
    (2, 'Se necesita además la varianza combinada, ese pe al cuadrado, que es una media ponderada de las dos cuasivarianzas.'),
    (3, 'Si el enunciado da cuasivarianzas, se usan tal cual. Si da desviaciones típicas, se elevan al cuadrado.'),
    (4, 'Ejemplo de clase: productividad de dos equipos. Equipo A: 8 personas, media 78,5 y cuasivarianza 6. Equipo B: 7 personas, media 71 y cuasivarianza 4,667.'),
    (5, 'Varianza combinada: 7 por 6, más 6 por 4,667, entre 13. 70 entre 13, 5,385. Con 13 grados de libertad, t vale 2,160.'),
    (6, 'El intervalo al 95 por ciento va de 4,91 a 10,09. Los dos límites son positivos: el equipo A es más productivo.'),
]))
# 7.8
S.append(Scene('7.8.', 'Una proporción', 'mano', [
    F('p̂ ± z · √(p̂ (1 − p̂)/n)'),
    Enun('De 50 empleados, 34 prefieren la jornada híbrida.'),
    Step(1, 'p̂ = 34/50 = **0,68**'),
    Step(2, 'Error típico: √(0,68 · 0,32/50) = **0,066**'),
    Step(3, '95 %: 0,68 ± 1,96 · 0,066 = 0,68 ± 0,129 → **(0,55; 0,81)**'),
    Ojo('La proporción **en decimal**: 0,68, no 68.'),
], [
    (1, 'Apartado 7.8: intervalo para una proporción. Se usa siempre z: p gorro, más menos z por la raíz de p gorro por 1 menos p gorro, entre n.'),
    (2, 'Ejemplo de clase: de 50 empleados, 34 prefieren la jornada híbrida.'),
    (3, 'Proporción muestral: 34 entre 50, 0,68.'),
    (4, 'Error típico: raíz de 0,68 por 0,32 entre 50, 0,066.'),
    (5, 'Al 95 por ciento, el margen es 0,129. Con un 95 por ciento de confianza, entre el 55 y el 81 por ciento de la plantilla prefiere la jornada híbrida.'),
    (6, 'La proporción se escribe en decimal. Con 68 en lugar de 0,68, el radicando sale negativo y la raíz no se puede calcular.'),
]))
# 7.9
S.append(Scene('7.9.', 'Qué es un contraste de hipótesis', 'teo', [
    Li('Funciona como un **juicio**: H₀ se mantiene **mientras los datos no demuestren lo contrario**.'),
    Li('**H₀ (nula):** la posición de partida. Lleva **el igual**. **H₁ (alternativa):** lo que se quiere **probar**.'),
    T(['El enunciado dice', 'H₁', 'Tipo'], [['«distinta», «difiere»', 'μ ≠ 7 (distinto de)', 'Bilateral'], ['«superior», «mayor», «más de»', 'μ > 7 (mayor que)', 'Unilateral'], ['«inferior», «menor», «menos de»', 'μ < 7 (menor que)', 'Unilateral']]),
    Li('**Lo que se quiere demostrar va en H₁.**'),
], [
    (1, 'Apartado 7.9: contraste de hipótesis. Sirve para decidir si los datos apoyan una afirmación. Funciona como un juicio: se presume la inocencia mientras no se demuestre lo contrario.'),
    (2, 'La hipótesis nula, hache cero, es la posición de partida y siempre contiene la igualdad: la media es 7, o las dos medias son iguales. La hipótesis alternativa, hache uno, es lo que se quiere demostrar.'),
    (3, 'Hache uno se deduce del enunciado. Si dice distinta o difiere, hache uno es distinto de: contraste bilateral. Si dice superior o mayor, es mayor que. Si dice inferior o menor, menor que. Estos dos últimos son unilaterales.'),
    (4, 'La regla general: lo que se quiere demostrar va en hache uno. Como en un juicio, son los datos los que deben probarlo.'),
], layout='full'))
# 7.10
S.append(Scene('7.10.', 'Los errores, α y el p-valor', 'teo', [
    T(['Decisión \\ Realidad', 'H₀ verdad', 'H₀ falsa'], [['Se rechaza H₀', '**Error tipo I** (condenar a un inocente)', 'Correcto'], ['No se rechaza H₀', 'Correcto', '**Error tipo II** (absolver a un culpable)']]),
    Li('**α:** probabilidad de error de tipo I que se acepta. Si no se indica, **0,05**.'),
    Res('**p-valor menor o igual que α → se rechaza H₀.** Mayor → no se rechaza.'),
    Ojo('**No rechazar H₀ no demuestra que sea cierta.** Se escribe «no se rechaza H₀», nunca «H₀ es verdadera».'),
], [
    (1, 'Apartado 7.10. Al decidir a partir de una muestra se pueden cometer dos errores. El de tipo uno consiste en rechazar hache cero cuando es verdadera: condenar a un inocente. El de tipo dos, en no rechazarla cuando es falsa: absolver a un culpable. Con un tamaño de muestra fijo, reducir uno aumenta el otro. Solo una muestra mayor reduce los dos.'),
    (2, 'Alfa, el nivel de significación, es la probabilidad de error de tipo uno que se acepta. Se fija antes de ver los datos. Si el enunciado no lo indica, es 0,05.'),
    (3, 'El p-valor se calcula a partir de los datos; en este curso, el enunciado lo proporciona. La regla de decisión es única: si el p-valor es menor o igual que alfa, se rechaza hache cero. Si es mayor, no se rechaza.'),
    (4, 'En la conclusión hay que tener en cuenta que no rechazar hache cero no demuestra que sea cierta: solo indica que no hay pruebas suficientes en su contra. Del mismo modo, un veredicto de no culpable no demuestra la inocencia.'),
], layout='full'))
S.append(Scene('7.10.', 'Cómo escribir la conclusión', 'int', [
    Enun('¿Cobra más Ventas que Administración? p-valor = 0,021, α = 0,05.'),
    Step(1, '**Hipótesis:** H₀: μ(Ventas) − μ(Admin.) = 0 frente a H₁: μ(Ventas) − μ(Admin.) > 0 (mayor que)'),
    Step(2, '**Comparar:** 0,021 es menor que 0,05…'),
    Step(3, '**Decidir:** …se rechaza H₀.'),
    Step(4, '**Interpretar:** hay evidencia de que el salario medio de Ventas es **mayor** que el de Administración.'),
    Ojo('Mismo p-valor, distinto α: con p = 0,045 se rechaza con α = 0,05 pero **no** con α = 0,01.'),
], [
    (1, 'Ejemplo de clase completo. ¿Es el salario medio de Ventas superior al de Administración? El p-valor es 0,021, con alfa 0,05.'),
    (2, 'Hipótesis: hache cero, la diferencia de medias es 0. Hache uno, la diferencia es mayor que 0, porque el enunciado dice superior.'),
    (3, 'La conclusión se redacta en tres pasos. Primero, comparar: 0,021 es menor que 0,05.'),
    (4, 'Después, decidir: se rechaza hache cero.'),
    (5, 'Por último, interpretar el resultado en el contexto del enunciado: hay evidencia de que el salario medio de Ventas es mayor que el de Administración.'),
    (6, 'El mismo p-valor puede llevar a decisiones distintas según alfa. Con un p-valor de 0,045 se rechaza con alfa 0,05, pero no con alfa 0,01. Por eso alfa se fija antes de ver los datos.'),
]))
# 7.11
S.append(Scene('7.11.', 'Contrastar con un intervalo', 'teo', [
    Img('t7_ic_contraste.svg', 720),
    Li('El valor de H₀ (o el **0**, al comparar dos medias) **dentro** → no se rechaza. **Fuera** → se rechaza.'),
    Li('Un IC al 95 % decide con **α = 0,05**.'),
    Ojo('**Solo para contrastes bilaterales** (con «distinto de»). Para «mayor que» o «menor que», el p-valor.'),
], [
    (1, 'Apartado 7.11. Un intervalo de confianza también permite resolver un contraste.'),
    (2, 'Si el valor de hache cero está dentro del intervalo, no se rechaza. Si está fuera, se rechaza. Al comparar dos medias, ese valor es el 0.'),
    (3, 'Un intervalo al 95 por ciento decide con alfa 0,05. Uno al 99, con alfa 0,01.'),
    (4, 'Este método solo es válido para contrastes bilaterales, en los que hache uno es distinto de. Si hache uno es mayor que o menor que, se usa el p-valor.'),
]))
S.append(Scene('', '', 'title', card('Tema 7', 'Fin del Tema 7', 'Siguiente: el boletín del Tema 7 y las **Prácticas 15, 16 y 17**.'), [
    (3, 'Fin del Tema 7. En la guía están el boletín resuelto, las prácticas 15, 16 y 17 y una tabla para elegir el intervalo adecuado en cada caso. Antes de calcular hay que decidir tres cosas: si se trata de una media, una proporción o una diferencia; si se usa z o t; y el nivel de confianza.'),
]))
