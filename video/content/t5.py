import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't5', 'tab': 'Tema 5', 'color': 't5'}
S = []
S.append(Scene('', '', 'title', card('Tema 5', 'Probabilidad', 'Cómo de posible es que pase algo'), [
    (3, 'Tema 5: la probabilidad. Hasta ahora describíamos datos que ya teníamos. Ahora medimos cómo de posible es que pase algo: que un empleado elegido al azar tenga una formación, o que un candidato pase la entrevista. Casi todo el tema son sumas, restas, multiplicaciones y divisiones. Lo difícil es traducir el enunciado.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Qué vamos a ver</h1>', toc([('5.1', 'Sucesos'), ('5.2', 'Operaciones y Venn'), ('5.3', 'Reglas básicas'), ('5.4', 'Probabilidad condicionada'), ('5.5', 'Sucesos independientes'), ('5.6', 'Probabilidad total'), ('5.7', 'Teorema de Bayes'), ('5.8', 'Tres sucesos con Venn')])], [
    (2, 'Estos son los ocho apartados. Los cuatro primeros son la base. Los cuatro últimos son los que más salen en los ejercicios.'),
]))
# 5.1
S.append(Scene('5.1.', 'Experimentos aleatorios y sucesos', 'teo', [
    Li('**Experimento aleatorio:** no sabemos el resultado antes. Lanzar un dado, elegir un empleado al azar.'),
    Li('**Espacio muestral Ω:** todos los resultados posibles. Dado: {1, 2, 3, 4, 5, 6}.'),
    Li('**Suceso:** un grupo de resultados, con letra mayúscula. A = «sale par» = {2, 4, 6}.'),
    T(['Suceso', 'Qué es', 'Ejemplo'], [['Elemental', 'Un solo resultado', 'Sale un 4'], ['Seguro (Ω)', 'Pasa siempre', 'Sale del 1 al 6'], ['Imposible (∅)', 'No pasa nunca', 'Sale un 7']], small=True),
    Truco('Antes de calcular, **escribe cada suceso con su letra y en palabras**: «A = tiene formación en liderazgo».'),
], [
    (1, 'Apartado 5.1. Un experimento aleatorio es algo cuyo resultado no sabemos antes de hacerlo: lanzar un dado, o elegir a un empleado al azar.'),
    (2, 'El espacio muestral, la letra omega, es la lista de todos los resultados posibles. Con un dado, del 1 al 6.'),
    (3, 'Y un suceso es cualquier grupo de resultados que nos interese. Se nombra con una letra mayúscula. Por ejemplo, A, salir par: el 2, el 4 y el 6.'),
    (4, 'Tres sucesos con nombre propio: el elemental, que es un solo resultado; el seguro, que pasa siempre; y el imposible, que no pasa nunca, como sacar un 7.'),
    (5, 'El mejor consejo del tema: antes de calcular nada, escribe cada suceso con su letra y en palabras. La mitad de los fallos vienen de no tener claro qué es cada letra.'),
]))
# 5.2
S.append(Scene('5.2.', 'Operaciones con sucesos', 'teo', [
    T(['Operación', 'Símbolo', 'Se lee', 'Dado (A par, B múltiplo de 3)'], [['Unión', 'A ∪ B', 'A **o** B', '{2, 3, 4, 6}'], ['Intersección', 'A ∩ B', 'A **y** B', '{6}'], ['Complementario', 'Ā', '**no** A', '{1, 3, 5}'], ['Diferencia', 'A \\ B', 'A **pero no** B', '{2, 4}']]),
    Truco('«o», «alguno», «al menos uno» → **unión**. «y», «a la vez» → **intersección**. «no», «ninguno» → **complementario**.'),
], [
    (1, 'Apartado 5.2: las operaciones. La unión es A o B, o los dos. La intersección, A y B a la vez. El complementario, no A. Y la diferencia, A pero no B. Con el dado, salir par o múltiplo de 3 es el 2, el 3, el 4 y el 6. Par y múltiplo de 3 a la vez, solo el 6.'),
    (2, 'Para traducir el enunciado: o, alguno, al menos uno, es unión. Y, a la vez, los dos, es intersección. No y ninguno, complementario.'),
], layout='full'))
S.append(Scene('5.2.', 'Diagramas de Venn y De Morgan', 'teo', [
    Row(Img('t5_venn_union.svg', 560), Img('t5_venn_inter.svg', 560)),
    Li('**De Morgan:** «ninguno» es lo contrario de «alguno» → **P(ninguno) = 1 − P(alguno)**.'),
], [
    (1, 'El diagrama de Venn es un rectángulo con un círculo por cada suceso. La unión es todo lo que está dentro de algún círculo. La intersección, solo la parte común.'),
    (2, 'Y una ley que se usa muchísimo, la de De Morgan: que no pase ninguno es justo lo contrario de que pase alguno. Así que la probabilidad de ninguno es 1 menos la de alguno.'),
], layout='full'))
# 5.3
S.append(Scene('5.3.', 'La probabilidad y sus reglas básicas', 'teo', [
    F('P(A) = ' + frac('casos favorables', 'casos posibles')),
    Li('Siempre **entre 0 y 1**. 0 = imposible, 1 = seguro.'),
    F('P(Ā) = 1 − P(A)'),
    F('P(A ∪ B) = P(A) + P(B) − P(A ∩ B)'),
    Ojo('Se **resta la intersección** porque los que tienen las dos cosas se han contado dos veces.'),
], [
    (1, 'Apartado 5.3. La regla de Laplace: si todos los resultados son igual de posibles, la probabilidad es casos favorables entre casos posibles. Salir impar con un dado: 3 de 6, 0,5.'),
    (2, 'Una probabilidad siempre está entre 0 y 1. 0 es imposible y 1 es seguro.'),
    (3, 'La regla del complementario: la probabilidad de que no pase A es 1 menos la de A.'),
    (4, 'Y la regla de la adición: la probabilidad de A o B es la de A, más la de B, menos la de los dos a la vez.'),
    (5, 'Se resta la intersección porque, al sumar los dos círculos, los del centro se han contado dos veces. Si los sucesos son incompatibles, es decir, no pueden pasar a la vez, no hay nada que restar.'),
]))
S.append(Scene('5.3.', 'Ejemplo: 20 empleados', 'mano', [
    Enun('20 empleados: **8** con liderazgo (A), **6** con negociación (B) y **3** con las dos.'),
    Row(Img('t5_venn_form.svg', 520), '<div>' + Step(1, 'Centro: **3**') + Step(2, 'Solo A: 8 − 3 = **5**. Solo B: 6 − 3 = **3**') + Step(3, 'Fuera: 20 − 5 − 3 − 3 = **9**') + '</div>'),
    Res('Alguna: (8 + 6 − 3) ÷ 20 = **0,55**. Ninguna: 1 − 0,55 = **0,45**'),
    XL('=CONTAR.SI.CONJUNTO(B2:B21;"SI";C2:C21;"SI")/20', '→ 0,15'),
], [
    (1, 'El ejemplo de clase: 20 empleados. 8 tienen formación en liderazgo, 6 en negociación colectiva y 3 tienen las dos.'),
    (2, 'Rellena el Venn con personas, y siempre empezando por el centro: 3 tienen las dos. Solo liderazgo, 8 menos 3, 5. Solo negociación, 6 menos 3, 3. Y fuera de los círculos, 20 menos 5, menos 3, menos 3: 9 personas sin ninguna formación.'),
    (3, 'Ahora todo es contar. Alguna formación: 8 más 6 menos 3, 11 de 20, 0,55. Ninguna: 1 menos 0,55, 0,45. O directamente, los 9 de fuera entre 20.'),
    (4, 'En Excel se cuenta con CONTAR.SI para una condición, y CONTAR.SI.CONJUNTO para varias a la vez, que es la intersección. Se divide entre CONTARA, el total.'),
]))
# 5.4
S.append(Scene('5.4.', 'Probabilidad condicionada', 'teo', [
    F('P(A | B) = ' + frac('P(A ∩ B)', 'P(B)')),
    Li('Se lee «A **sabiendo** B». Es **hacer zoom** en el grupo B, como en el Tema 2.'),
    Step(1, 'P(A | B): de los **6** con negociación, 3 tienen liderazgo → 3 ÷ 6 = **0,5**'),
    Step(2, 'P(B | A): de los **8** con liderazgo, 3 tienen negociación → 3 ÷ 8 = **0,375**'),
    Ojo('**No son lo mismo.** Lo de detrás de la barra es el grupo, y va **abajo** en la división.'),
    F('Regla del producto: P(A ∩ B) = P(A) · P(B | A)'),
], [
    (1, 'Apartado 5.4: la probabilidad condicionada. La probabilidad de A sabiendo que ya ha pasado B: la de los dos a la vez, entre la de B.'),
    (2, 'La barra vertical se lee sabiendo. Y la idea es la misma que en el Tema 2: hacer zoom en un grupo. Si sé que ha pasado B, solo miro a los de B.'),
    (3, 'Con los 20 empleados: de los 6 que tienen negociación, 3 tienen también liderazgo. 3 de 6: 0,5.'),
    (4, 'Y al revés: de los 8 que tienen liderazgo, 3 tienen negociación. 3 de 8: 0,375.'),
    (5, 'Fíjate en que no dan lo mismo. Lo que va detrás de la barra es el grupo en el que haces zoom, y su probabilidad va abajo en la división. Es el error más común del tema.'),
    (6, 'Si despejas, sale la regla del producto: la probabilidad de los dos a la vez es la de A por la de B sabiendo A. Por ejemplo, si el 30 por ciento viaja en verano y, de esos, el 40 por ciento también en Semana Santa, los que viajan en las dos son 0,3 por 0,4: 0,12.'),
]))
# 5.5
S.append(Scene('5.5.', 'Sucesos independientes', 'teo', [
    F('Independientes ⟺ P(A ∩ B) = P(A) · P(B)'),
    Li('Saber uno **no cambia** la probabilidad del otro.'),
    Step(1, 'Empleados: 0,4 · 0,3 = **0,12**, pero P(A ∩ B) = **0,15** → **no** son independientes'),
    T(['', 'Incompatibles', 'Independientes'], [['¿Pueden pasar a la vez?', 'No', 'Sí'], ['Se comprueba con', 'P(A ∩ B) = 0', 'P(A ∩ B) = P(A) · P(B)']]),
    Ojo('**Independientes no es lo mismo que incompatibles.** Es la trampa clásica del test.'),
], [
    (1, 'Apartado 5.5. Dos sucesos son independientes si la probabilidad de los dos a la vez es el producto de sus probabilidades.'),
    (2, 'Quiere decir que saber que ha pasado uno no cambia nada la probabilidad del otro.'),
    (3, 'Con los empleados: la probabilidad de liderazgo por la de negociación, 0,4 por 0,3, es 0,12. Pero la de las dos a la vez es 0,15. No coinciden, así que no son independientes: tener una formación hace un poco más probable tener la otra.'),
    (4, 'Y la trampa clásica: incompatibles quiere decir que no pueden pasar a la vez, y su intersección es 0. Independientes quiere decir que pueden pasar a la vez, pero uno no influye en el otro.'),
    (5, 'Son cosas distintas. De hecho, dos sucesos incompatibles no son independientes: si sabes que pasó uno, sabes seguro que el otro no.'),
], layout='full'))
# 5.6
S.append(Scene('5.6.', 'Teorema de la probabilidad total', 'teo', [
    Enun('El **60 %** de los candidatos tiene experiencia. Con experiencia pasa la entrevista el **80 %**; sin ella, el **30 %**.'),
    Img('t5_arbol_entrevista.svg', 900),
    Li('**A lo largo de un camino se multiplica. Entre caminos que acaban igual se suma.**'),
    F('P(pasa) = 0,6 · 0,8 + 0,4 · 0,3 = 0,48 + 0,12 = **0,60**'),
    Truco('**Las 1000 personas:** 600 con experiencia, pasan 480. 400 sin ella, pasan 120. Pasan **600 de 1000**.'),
], [
    (1, 'Apartado 5.6: el teorema de la probabilidad total. Sirve cuando algo puede pasar por varios caminos. El ejemplo de clase: el 60 por ciento de los candidatos tiene experiencia. De ellos, el 80 por ciento pasa la entrevista. De los que no tienen experiencia, solo el 30 por ciento.'),
    (2, 'La herramienta es el árbol. Primero las ramas de los grupos, con experiencia o sin ella. Después, las del suceso que nos interesa: pasa o no pasa.'),
    (3, 'Dos reglas: a lo largo de un camino se multiplica, y entre caminos que acaban igual se suma.'),
    (4, 'Con experiencia y pasa: 0,6 por 0,8, 0,48. Sin experiencia y pasa: 0,4 por 0,3, 0,12. Sumando: 0,60. El 60 por ciento de los candidatos pasa la entrevista.'),
    (5, 'Si las probabilidades te lían, imagina 1000 candidatos. 600 tienen experiencia, y pasan 480. 400 no la tienen, y pasan 120. En total pasan 600 de 1000. Las mismas cuentas, pero con personas.'),
]))
# 5.7
S.append(Scene('5.7.', 'Teorema de Bayes', 'teo', [
    F('P(E | pasa) = ' + frac('el camino que te interesa', 'la suma de todos los caminos que acaban igual')),
    Step(1, 'Si ha pasado, ¿tenía experiencia? 0,48 ÷ 0,60 = **0,80**'),
    Li('**A priori:** antes de saber nada (60 %). **A posteriori:** después de saber que pasó (80 %).'),
    T(['Satisfacción', 'P(grupo)', 'P(deja | grupo)', 'Camino', 'Bayes'], [['Baja', '0,20', '0,40', '0,080', '**0,471**'], ['Media', '0,50', '0,15', '0,075', '**0,441**'], ['Alta', '0,30', '0,05', '0,015', '**0,088**'], ['**Total**', '1', '', '**0,17**', '1']]),
], [
    (1, 'Apartado 5.7: el teorema de Bayes. Le da la vuelta a la pregunta: va del resultado al grupo. Es el camino que te interesa, entre la suma de todos los caminos que acaban igual.'),
    (2, 'Si un candidato ha pasado la entrevista, ¿qué probabilidad hay de que tuviera experiencia? El camino de experiencia y pasa, 0,48, entre todos los que pasan, 0,60: 0,80. Con las 1000 personas: de los 600 que pasan, 480 tenían experiencia.'),
    (3, 'Al 60 por ciento del principio se le llama probabilidad a priori, antes de saber nada. Al 80 por ciento, a posteriori, después de saber el resultado. Saber que pasó la entrevista cambia la probabilidad.'),
    (4, 'Con tres grupos se hace igual, con una tabla. Satisfacción baja, media y alta, y la probabilidad de dejar la empresa en cada grupo. La columna camino es el producto. Su suma, 0,17, es la probabilidad total: el 17 por ciento se va. Y Bayes es cada camino entre 0,17: de los que se van, el 47,1 por ciento tenía satisfacción baja. La columna de Bayes siempre suma 1.'),
], layout='full'))
# 5.8
S.append(Scene('5.8.', 'Tres sucesos con Venn', 'teo', [
    Row(Img('t5_venn3_ej8.svg', 560), '<div>' + Step(1, '**Centro:** los tres') + Step(2, '**Zonas de dos:** pareja − centro') + Step(3, '**Zonas de uno:** suceso − sus dos zonas de dos − centro') + Step(4, '**Fuera:** 100 − los siete trozos') + '</div>'),
    Ojo('Los **8 trozos suman 100**. Si sale un trozo negativo, hay una resta mal.'),
    Res('Alguna: **94 %** · Ninguna: **6 %** · Exactamente dos: 54 + 0 + 5 = **59 %** · Solo una: 2 + 27 + 0 = **29 %**'),
], [
    (1, 'Apartado 5.8: los problemas con tres sucesos. Lo más seguro es rellenar los ocho trozos del Venn, siempre de dentro afuera. Primero el centro, los que cumplen las tres cosas.'),
    (2, 'Después las tres zonas de dos: la probabilidad de la pareja menos el centro.'),
    (3, 'Luego las de uno solo: la del suceso, menos las dos zonas de dos que lo tocan, menos el centro.'),
    (4, 'Y por último, fuera de todo: 100 menos los siete trozos de dentro.'),
    (5, 'Comprueba siempre que los ocho trozos suman 100. Si te sale un número negativo, te has equivocado en alguna resta.'),
    (6, 'Con el dibujo relleno, cualquier pregunta es sumar trozos. En el ejercicio 8 del boletín: alguna característica, el 94 por ciento. Ninguna, el 6. Exactamente dos, las tres zonas de dos, el 59. Y solo una, el 29.'),
]))
S.append(Scene('', '', 'title', card('Tema 5', 'Fin del Tema 5', 'Ahora: el boletín del Tema 5 y las **Prácticas 9, 10 y 11**.'), [
    (3, 'Y hasta aquí el Tema 5. En la guía tienes el boletín resuelto y las prácticas 9, 10 y 11. Recuerda: letras primero, dibujo después, y cuentas al final.'),
]))
