import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't7', 'tab': 'Tema 7', 'color': 't7'}
S = []
S.append(Scene('', '', 'title', card('Tema 7', 'Inferencia', 'De la muestra a la población: intervalos y contrastes'), [
    (3, 'Tema 7: la inferencia. Casi nunca se puede preguntar a toda la población. Se pregunta a una muestra y, con lo que sale, se dice algo de todos. Para eso hay dos herramientas: el intervalo de confianza y el contraste de hipótesis. Todo se apoya en lo que ya sabes del Tema 6: la normal, su tabla y la t de Student.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Qué vamos a ver</h1>', toc([('7.1–7.2', 'Muestra, población y estimadores'), ('7.3', 'Qué es un intervalo de confianza'), ('7.4', 'La tabla de la t'), ('7.5–7.6', 'Intervalos para una media'), ('7.7', 'Diferencia de dos medias'), ('7.8', 'Una proporción'), ('7.9–7.10', 'Contrastes, errores y p-valor'), ('7.11', 'Contrastar con un intervalo')])], [
    (2, 'Este es el recorrido. Primero los intervalos, que son casi todos la misma fórmula. Después los contrastes, que en este curso solo hay que plantear e interpretar.'),
]))
# 7.1-7.2
S.append(Scene('7.1.', 'De la muestra a la población', 'teo', [
    T(['Población (no la conocemos)', 'Muestra (la calculamos)'], [['Media **μ**', 'x̄ = Σx ÷ n'], ['Varianza **σ²**', 'Cuasivarianza s² = Σ(x − x̄)² ÷ (**n − 1**)'], ['Proporción **p**', 'p̂ = número de «sí» ÷ n']]),
    Ojo('La **cuasivarianza divide entre n − 1**. Datos 2, 4, 6: varianza 8 ÷ 3 = 2,67; cuasivarianza 8 ÷ 2 = **4**.'),
    XL('=DESVEST.M(A2:A11)', 'cuasidesviación típica · en la calculadora, la tecla sx'),
], [
    (1, 'Apartados 7.1 y 7.2. Lo que queremos saber es de la población, y no lo conocemos: la media mu, la varianza sigma cuadrado, la proporción p. Con la muestra calculamos su estimación: la media de la muestra, la cuasivarianza y la proporción de la muestra, p gorro.'),
    (2, 'Cuidado con la cuasivarianza: se calcula igual que la varianza, pero dividiendo entre n menos 1. Con los datos 2, 4 y 6, la varianza es 8 entre 3, y la cuasivarianza, 8 entre 2: 4. En este tema, cuando no se conoce sigma, se usa siempre la cuasi.'),
    (3, 'En Excel, la cuasidesviación típica es DESVEST punto M. M de muestra. Y en la calculadora, la tecla s x, no la sigma x.'),
], layout='full'))
# 7.3
S.append(Scene('7.3.', 'Qué es un intervalo de confianza', 'teo', [
    F('estimación ± (valor de la tabla) × (error típico)'),
    Img('t7_intervalos.svg', 560),
    Li('**95 % de confianza:** de cada 100 muestras, unas 95 dan un intervalo que **atrapa el valor real**.'),
    Li('**Más confianza → más ancho. Más datos → más estrecho.**'),
], [
    (1, 'Apartado 7.3. Un intervalo de confianza da un rango, y lo seguros que estamos de que el valor de la población está dentro. Todos tienen la misma forma: la estimación, más y menos el valor de la tabla por el error típico. Lo que va detrás del más menos es el margen de error.'),
    (2, 'Qué significa un 95 por ciento de confianza. Si sacáramos muchas muestras y con cada una hiciéramos su intervalo, el 95 por ciento de ellos atraparía el valor real. Aquí, 19 de 20.'),
    (3, 'No sabemos si el nuestro es de los que aciertan. Pero sabemos que acierta el 95 por ciento de las veces.'),
    (4, 'Y dos reglas. Más confianza, intervalo más ancho: para estar más seguro, hay que abarcar más. Más datos, intervalo más estrecho.'),
]))
S.append(Scene('7.3.', 'De la confianza a la tabla', 'teo', [
    Img('t7_alfa.svg', 760),
    T(['Confianza', 'α', 'Buscas 1 − α/2', 'z'], [['90 %', '0,10', '0,95', '**1,645**'], ['95 %', '0,05', '0,975', '**1,96**'], ['99 %', '0,01', '0,995', '**2,575**']]),
    Truco('Apréndete tres números: **1,645 · 1,96 · 2,575**.'),
], [
    (1, 'De dónde sale el número de la tabla. La confianza, uno menos alfa, va en el centro de la campana. Lo que sobra, alfa, se reparte a partes iguales en las dos colas: alfa medios en cada una.'),
    (2, 'Por eso se busca en la tabla uno menos alfa medios. Para un 95 por ciento, alfa es 0,05, la mitad es 0,025, y se busca 0,975: z igual a 1,96. Para un 90 por ciento, 1,645. Para un 99, 2,575.'),
    (3, 'Son tres números que salen en casi todos los ejercicios. Apréndetelos de memoria.'),
], layout='full'))
# 7.4
S.append(Scene('7.4.', 'La tabla de la t de Student', 'teo', [
    Li('Si **no conocemos σ**, el valor sale de la **t de Student**: una campana con colas más gruesas.'),
    T(['g.l.', '0,95', '0,975', '0,995'], [['8', '1,860', '2,306', '3,355'], ['**9**', '1,833', '**2,262**', '3,250'], ['10', '1,812', '2,228', '3,169'], ['∞', '1,645', '1,960', '2,576']]),
    Li('**Fila:** grados de libertad. **Columna:** probabilidad a la izquierda (1 − α/2).'),
    Ojo('Para una media, los grados de libertad son **n − 1**. Con 10 datos, la **fila 9**.'),
], [
    (1, 'Apartado 7.4. Cuando no conocemos la desviación típica de la población y usamos la de la muestra, el número de la tabla sale de la t de Student. Es una campana parecida a la normal, pero con las colas más gruesas.'),
    (2, 'La tabla tiene una fila por cada grado de libertad, y una columna por cada probabilidad a la izquierda. Con 9 grados de libertad y 0,975: 2,262.'),
    (3, 'Fíjate en la última fila, la de infinitos grados de libertad: son los números de la normal. Con muestras muy grandes, la t y la normal son lo mismo.'),
    (4, 'Y el error típico: los grados de libertad no son n. Para una media son n menos 1. Con 10 datos, se mira la fila 9.'),
]))
# 7.5
S.append(Scene('7.5.', 'Media con σ conocida', 'mano', [
    F('x̄ ± z · ' + frac('σ', '√n')),
    Enun('Horas extra: σ = 3, n = 50, x̄ = 8,4.'),
    Step(1, 'Error típico: 3 ÷ √50 = 3 ÷ 7,071 = **0,4243**'),
    Step(2, '95 %: margen 1,96 · 0,4243 = 0,8316 → **(7,57; 9,23)**'),
], [
    (1, 'Apartado 7.5: el intervalo para una media cuando se conoce sigma, la desviación de la población. La media, más y menos z por sigma entre la raíz de n.'),
    (2, 'El ejemplo de clase: horas extra al mes. Sigma es 3, la muestra tiene 50 empleados y la media es 8,4.'),
    (3, 'Primero el error típico: 3 entre la raíz de 50, 0,4243.'),
    (4, 'Al 95 por ciento, el margen es 1,96 por 0,4243: 0,83. El intervalo va de 7,57 a 9,23 horas. Con un 95 por ciento de confianza, la media de toda la plantilla está ahí. En los apuntes, el límite de arriba aparece como 9,0979: es una errata, está copiado del 90 por ciento.'),
]))
S.append(Scene('7.5.', 'Confianza y tamaño de muestra', 'teo', [
    Img('t7_tres_ic.svg', 820),
    F('n ≥ ' + frac('z² · σ²', 'E²') + ' → **siempre hacia arriba**'),
    Step(1, 'σ = 3, margen de 0,5 al 95 %: (1,96 · 3 ÷ 0,5)² = 138,3 → **139 empleados**'),
], [
    (1, 'Con el 90 y el 99 por ciento solo cambia el z. Y se ve la regla: más confianza, intervalo más ancho.'),
    (2, 'Si te preguntan cuántos datos hacen falta para un margen E, se despeja n: z por sigma entre E, al cuadrado. Y se redondea siempre hacia arriba.'),
    (3, 'Por ejemplo, para un margen de media hora al 95 por ciento: 1,96 por 3 entre 0,5, al cuadrado, 138,3. Hacen falta 139 empleados.'),
], layout='full'))
# 7.6
S.append(Scene('7.6.', 'Media con σ desconocida', 'mano', [
    F('x̄ ± t<sub>n−1</sub> · ' + frac('s', '√n')),
    Enun('Satisfacción de 10 empleados: x̄ = 7,65, s = 0,576.'),
    Step(1, 'Error típico: 0,576 ÷ √10 = **0,1821**. Grados de libertad: 10 − 1 = **9**'),
    Step(2, '95 %: t = 2,262 → margen 2,262 · 0,1821 = 0,412 → **(7,24; 8,06)**'),
    Truco('¿Te dan σ **de la población**? → **z**. ¿Solo la muestra o s? → **t** con n − 1.'),
], [
    (1, 'Apartado 7.6. Lo normal es no conocer sigma. Entonces se usa la cuasidesviación de la muestra, s, y la t con n menos 1 grados de libertad. La misma fórmula, cambiando sigma por s y z por t.'),
    (2, 'Ejemplo de clase: la satisfacción laboral de 10 empleados. Media 7,65 y cuasidesviación 0,576.'),
    (3, 'Error típico: 0,576 entre la raíz de 10, 0,1821. Y 9 grados de libertad.'),
    (4, 'Al 95 por ciento, la t de la fila 9 y la columna 0,975 es 2,262. Margen: 0,412. El intervalo va de 7,24 a 8,06 puntos.'),
    (5, 'Para elegir entre z y t, una sola pregunta: ¿te dan la desviación de la población, histórica o conocida? Entonces z. ¿Solo tienes la muestra? Entonces t.'),
]))
# 7.7
S.append(Scene('7.7.', 'Diferencia de dos medias', 'teo', [
    Li('Para **comparar dos grupos**. Lo importante: **¿está el 0 dentro?**'),
    T(['El intervalo', 'Conclusión'], [['Todo positivo', 'La media 1 es mayor'], ['Todo negativo', 'La media 2 es mayor'], ['Contiene el 0', 'No hay pruebas de que sean distintas']]),
    F('σ conocidas: (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂)'),
], [
    (1, 'Apartado 7.7: la diferencia de dos medias. Sirve para comparar dos grupos, dos máquinas o dos equipos. Y la clave está en mirar si el 0 queda dentro del intervalo.'),
    (2, 'Si todo el intervalo es positivo, la media del grupo 1 es mayor. Si todo es negativo, la del 2. Y si contiene el 0, no podemos decir que sean distintas.'),
    (3, 'Si se conocen las dos sigmas, la diferencia de medias, más menos z por la raíz de sigma uno al cuadrado entre n uno, más sigma dos al cuadrado entre n dos.'),
], layout='full'))
S.append(Scene('7.7.', 'Con varianzas iguales', 'mano', [
    F('(x̄₁ − x̄₂) ± t<sub>n₁+n₂−2</sub> · S<sub>p</sub> · √(1/n₁ + 1/n₂)'),
    F('S<sub>p</sub>² = ' + frac('(n₁ − 1)s₁² + (n₂ − 1)s₂²', 'n₁ + n₂ − 2')),
    Ojo('Si te dan **cuasivarianzas**, van tal cual. Si te dan **desviaciones**, se elevan al cuadrado.'),
    Step(1, 'Equipo A: n = 8, x̄ = 78,5, s² = 6. Equipo B: n = 7, x̄ = 71, s² = 4,667'),
    Step(2, 'Sₚ² = (7 · 6 + 6 · 4,667) ÷ 13 = 70 ÷ 13 = **5,385**. t con 13 g.l. = **2,160**'),
    Res('IC al 95 % = **(4,91; 10,09)**: todo positivo → el equipo A es más productivo'),
], [
    (1, 'Si no se conocen las sigmas pero se suponen iguales, se usa la t con n uno más n dos menos 2 grados de libertad.'),
    (2, 'Y una varianza combinada, ese pe al cuadrado: una media ponderada de las dos cuasivarianzas.'),
    (3, 'Ojo: si te dan cuasivarianzas, van tal cual. Si te dan desviaciones, se elevan al cuadrado.'),
    (4, 'Ejemplo de clase: la productividad de dos equipos. A, con 8 personas, media 78,5 y cuasivarianza 6. B, con 7, media 71 y cuasivarianza 4,667.'),
    (5, 'La varianza combinada: 7 por 6, más 6 por 4,667, entre 13. 70 entre 13, 5,385. Con 13 grados de libertad, t es 2,160.'),
    (6, 'El intervalo al 95 por ciento va de 4,91 a 10,09. Todo positivo: el equipo A es más productivo.'),
]))
# 7.8
S.append(Scene('7.8.', 'Una proporción', 'mano', [
    F('p̂ ± z · √(p̂ (1 − p̂) ÷ n)'),
    Enun('De 50 empleados, 34 prefieren la jornada híbrida.'),
    Step(1, 'p̂ = 34 ÷ 50 = **0,68**'),
    Step(2, 'Error típico: √(0,68 · 0,32 ÷ 50) = **0,066**'),
    Step(3, '95 %: 0,68 ± 1,96 · 0,066 = 0,68 ± 0,129 → **(0,55; 0,81)**'),
    Ojo('La proporción **en decimal**: 0,68, no 68.'),
], [
    (1, 'Apartado 7.8: el intervalo para una proporción. Siempre con z: p gorro, más menos z por la raíz de p gorro por 1 menos p gorro, entre n.'),
    (2, 'Ejemplo de clase: de 50 empleados, 34 prefieren la jornada híbrida.'),
    (3, 'La proporción de la muestra: 34 entre 50, 0,68.'),
    (4, 'El error típico: raíz de 0,68 por 0,32 entre 50, 0,066.'),
    (5, 'Al 95 por ciento, el margen es 0,129. Con un 95 por ciento de confianza, entre el 55 y el 81 por ciento de la plantilla prefiere la jornada híbrida.'),
    (6, 'Y cuidado: la proporción va en decimal. Si metes 68 en vez de 0,68, la raíz sale imposible.'),
]))
# 7.9
S.append(Scene('7.9.', 'Qué es un contraste de hipótesis', 'teo', [
    Li('Como un **juicio**: H₀ es **inocente hasta que se demuestre lo contrario**.'),
    Li('**H₀ (nula):** la posición de partida. Lleva **el igual**. **H₁ (alternativa):** lo que se quiere **probar**.'),
    T(['El enunciado dice', 'H₁', 'Tipo'], [['«distinta», «difiere»', 'μ ≠ 7 (distinto de)', 'Bilateral'], ['«superior», «mayor», «más de»', 'μ > 7 (mayor que)', 'Unilateral'], ['«inferior», «menor», «menos de»', 'μ < 7 (menor que)', 'Unilateral']]),
    Truco('**Lo que quieres demostrar va en H₁.**'),
], [
    (1, 'Apartado 7.9: el contraste de hipótesis. Sirve para decidir si los datos apoyan una afirmación. Funciona como un juicio: el acusado es inocente hasta que se demuestre lo contrario.'),
    (2, 'La hipótesis nula, hache cero, es la posición de partida, y siempre lleva el igual: la media es 7, las dos medias son iguales. La alternativa, hache uno, es lo que se quiere probar.'),
    (3, 'Hache uno sale de las palabras del enunciado. Si dice distinta o difiere, es distinto de: un contraste bilateral. Si dice superior o mayor, es mayor que. Y si dice inferior o menor, menor que. Esos dos son unilaterales.'),
    (4, 'La regla para no liarte: lo que quieres demostrar va en hache uno. Igual que en un juicio, son los datos los que tienen que probarlo.'),
], layout='full'))
# 7.10
S.append(Scene('7.10.', 'Los errores, α y el p-valor', 'teo', [
    T(['Decisión \\ Realidad', 'H₀ verdad', 'H₀ falsa'], [['Rechazo H₀', '**Error tipo I** (condenar a un inocente)', 'Bien'], ['No rechazo H₀', 'Bien', '**Error tipo II** (absolver a un culpable)']]),
    Li('**α:** la probabilidad de Error tipo I que aceptamos. Si no dicen nada, **0,05**.'),
    Res('**p-valor menor o igual que α → se rechaza H₀.** Mayor → no se rechaza.'),
    Truco('«**Si el p es bajo, H₀ abajo.**»'),
    Ojo('**No rechazar no es demostrar.** Escribe «no se rechaza H₀», nunca «H₀ es verdad».'),
], [
    (1, 'Apartado 7.10. Al decidir con una muestra hay dos errores posibles. El de tipo uno es rechazar hache cero cuando era verdad: condenar a un inocente. El de tipo dos, no rechazarla cuando era falsa: absolver a un culpable. Con la muestra fija, si bajas uno, sube el otro. Solo una muestra más grande baja los dos.'),
    (2, 'Alfa, el nivel de significación, es la probabilidad de error de tipo uno que aceptamos. Se fija antes de ver los datos. Si no dicen nada, 0,05.'),
    (3, 'El p-valor sale de los datos; en este curso te lo dan. Y la regla es una sola: si el p-valor es menor o igual que alfa, se rechaza hache cero. Si es mayor, no se rechaza.'),
    (4, 'Para recordarlo: si el p es bajo, hache cero abajo.'),
    (5, 'Y cuidado al escribir la conclusión. No rechazar hache cero no demuestra que sea verdad: solo que no hay pruebas suficientes. Igual que un no culpable no demuestra la inocencia.'),
], layout='full'))
S.append(Scene('7.10.', 'Cómo escribir la conclusión', 'int', [
    Enun('¿Cobra más Ventas que Administración? p-valor = 0,021, α = 0,05.'),
    Step(1, '**Hipótesis:** H₀: μ(Ventas) − μ(Admin.) = 0 frente a H₁: μ(Ventas) − μ(Admin.) > 0 (mayor que)'),
    Step(2, '**Compara:** 0,021 es menor que 0,05…'),
    Step(3, '**Decide:** …se rechaza H₀.'),
    Step(4, '**Explica:** hay evidencia de que el salario medio de Ventas es **mayor** que el de Administración.'),
    Ojo('Mismo p-valor, distinto α: con p = 0,045 se rechaza con α = 0,05 pero **no** con α = 0,01.'),
], [
    (1, 'Un ejemplo de clase entero. ¿El salario medio de Ventas es superior al de Administración? El p-valor es 0,021, con alfa 0,05.'),
    (2, 'Hipótesis: hache cero, la diferencia es 0. Hache uno, la diferencia es mayor que 0, porque el enunciado dice superior.'),
    (3, 'La conclusión, siempre en tres frases. Primero, compara: 0,021 es menor que 0,05.'),
    (4, 'Después, decide: se rechaza hache cero.'),
    (5, 'Y por último, explícalo con las palabras del enunciado: hay evidencia de que en Ventas se cobra más, de media, que en Administración.'),
    (6, 'Y un detalle importante: el mismo p-valor puede llevar a decisiones distintas. Con un p-valor de 0,045 se rechaza con alfa 0,05, pero no con alfa 0,01. Por eso alfa se fija antes de mirar los datos.'),
]))
# 7.11
S.append(Scene('7.11.', 'Contrastar con un intervalo', 'teo', [
    Img('t7_ic_contraste.svg', 720),
    Li('El valor de H₀ (o el **0**, al comparar dos medias) **dentro** → no se rechaza. **Fuera** → se rechaza.'),
    Li('Un IC al 95 % decide con **α = 0,05**.'),
    Ojo('**Solo para contrastes bilaterales** (con «distinto de»). Para «mayor que» o «menor que», el p-valor.'),
], [
    (1, 'Apartado 7.11. Un intervalo de confianza también sirve para decidir un contraste.'),
    (2, 'Si el valor de hache cero está dentro del intervalo, no se rechaza. Si está fuera, se rechaza. Al comparar dos medias, ese valor es el 0.'),
    (3, 'Un intervalo al 95 por ciento decide con alfa 0,05. Uno al 99, con alfa 0,01.'),
    (4, 'Pero solo vale para contrastes bilaterales, los de distinto de. Si hache uno dice mayor que o menor que, hay que usar el p-valor.'),
]))
S.append(Scene('', '', 'title', card('Tema 7', 'Fin del Tema 7', 'Ahora: el boletín del Tema 7 y las **Prácticas 15, 16 y 17**.'), [
    (3, 'Y hasta aquí el Tema 7. En la guía tienes el boletín resuelto, las prácticas 15, 16 y 17, y una tabla para saber qué intervalo usar en cada caso. Antes de calcular: ¿media, proporción o diferencia? ¿z o t? ¿y qué confianza?'),
]))
