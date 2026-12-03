import sys; sys.path.insert(0, '/home/claude/video')
from engine import *
TEMA = {'id': 't5', 'tab': 'Tema 5', 'color': 't5'}
S = []
S.append(Scene('', '', 'title', card('Tema 5', 'Probabilidad', 'Medir la posibilidad de que ocurra un suceso'), [
    (3, 'Tema 5: probabilidad. En los temas anteriores se describían datos ya recogidos. Ahora se mide la posibilidad de que ocurra algo: que un empleado elegido al azar tenga una formación, o que un candidato supere la entrevista. Las operaciones son sumas, restas, multiplicaciones y divisiones. La parte importante es traducir el enunciado a sucesos.'),
]))
S.append(Scene('', '', 'card', ['<h1 class="card-t" style="font-size:80px">Contenido</h1>', toc([('5.1', 'Sucesos'), ('5.2', 'Operaciones y Venn'), ('5.3', 'Reglas básicas'), ('5.4', 'Probabilidad condicionada'), ('5.5', 'Sucesos independientes'), ('5.6', 'Probabilidad total'), ('5.7', 'Teorema de Bayes'), ('5.8', 'Tres sucesos con Venn')])], [
    (2, 'El tema tiene ocho apartados. Los cuatro primeros son la base. Los cuatro últimos son los que más aparecen en los ejercicios.'),
]))
# 5.1
S.append(Scene('5.1.', 'Experimentos aleatorios y sucesos', 'teo', [
    Li('**Experimento aleatorio:** su resultado no se conoce de antemano. Lanzar un dado, elegir un empleado al azar.'),
    Li('**Espacio muestral (Ω):** el conjunto de todos los resultados posibles. Dado: {1, 2, 3, 4, 5, 6}.'),
    Li('**Suceso:** un conjunto de resultados. Se nombra con una letra mayúscula. A = «sale par» = {2, 4, 6}.'),
    T(['Suceso', 'Qué es', 'Ejemplo'], [['Elemental', 'Un solo resultado', 'Sale un 4'], ['Seguro (Ω)', 'Ocurre siempre', 'Sale del 1 al 6'], ['Imposible (∅)', 'No ocurre nunca', 'Sale un 7']], small=True),
    Li('**Primer paso de cualquier ejercicio:** definir cada suceso con su letra y en palabras. A = «tiene formación en liderazgo».'),
], [
    (1, 'Apartado 5.1. Un experimento aleatorio es aquel cuyo resultado no se conoce antes de realizarlo: lanzar un dado o elegir a un empleado al azar.'),
    (2, 'El espacio muestral, que se representa con la letra omega, es el conjunto de todos los resultados posibles. Con un dado, del 1 al 6.'),
    (3, 'Un suceso es un conjunto de resultados. Se nombra con una letra mayúscula. Por ejemplo, A, salir par: el 2, el 4 y el 6.'),
    (4, 'Hay tres sucesos con nombre propio. El elemental, formado por un solo resultado. El seguro, que ocurre siempre. Y el imposible, que no ocurre nunca, como sacar un 7.'),
    (5, 'El primer paso de cualquier ejercicio es definir cada suceso con su letra y en palabras. Muchos errores del tema se deben a no tener claro qué representa cada letra.'),
]))
# 5.2
S.append(Scene('5.2.', 'Operaciones con sucesos', 'teo', [
    T(['Operación', 'Símbolo', 'Se lee', 'Dado (A par, B múltiplo de 3)'], [['Unión', 'A ∪ B', 'A **o** B', '{2, 3, 4, 6}'], ['Intersección', 'A ∩ B', 'A **y** B', '{6}'], ['Complementario', 'Ā', '**no** A', '{1, 3, 5}'], ['Diferencia', 'A \\ B', 'A **pero no** B', '{2, 4}']]),
    Li('«o», «alguno», «al menos uno» → **unión**. «y», «a la vez», «ambos» → **intersección**. «no», «ninguno» → **complementario**.'),
], [
    (1, 'Apartado 5.2: operaciones con sucesos. La unión es que ocurra A, o B, o ambos. La intersección, que ocurran A y B a la vez. El complementario, que no ocurra A. Y la diferencia, que ocurra A pero no B. Con el dado, salir par o múltiplo de 3 corresponde al 2, el 3, el 4 y el 6. Par y múltiplo de 3 a la vez, solo al 6.'),
    (2, 'Para traducir el enunciado: las expresiones o, alguno y al menos uno indican unión. Las expresiones y, a la vez y ambos indican intersección. No y ninguno indican complementario.'),
], layout='full'))
S.append(Scene('5.2.', 'Diagramas de Venn y De Morgan', 'teo', [
    Row(Img('t5_venn_union.svg', 560), Img('t5_venn_inter.svg', 560)),
    Li('**De Morgan:** «ninguno» es el complementario de «alguno» → **P(ninguno) = 1 − P(alguno)**.'),
], [
    (1, 'El diagrama de Venn representa el espacio muestral con un rectángulo y cada suceso con un círculo. La unión es toda la superficie de los dos círculos. La intersección, solo la parte común.'),
    (2, 'La ley de De Morgan que más se usa: que no ocurra ninguno de los sucesos es el complementario de que ocurra alguno. Por tanto, la probabilidad de ninguno es 1 menos la probabilidad de alguno.'),
], layout='full'))
# 5.3
S.append(Scene('5.3.', 'La probabilidad y sus reglas básicas', 'teo', [
    F('P(A) = ' + frac('casos favorables', 'casos posibles')),
    Li('Siempre está **entre 0 y 1**. 0 = imposible, 1 = seguro.'),
    F('P(Ā) = 1 − P(A)'),
    F('P(A ∪ B) = P(A) + P(B) − P(A ∩ B)'),
    Ojo('Se **resta la intersección** porque, al sumar P(A) y P(B), esos casos se cuentan dos veces.'),
], [
    (1, 'Apartado 5.3. Regla de Laplace: si todos los resultados son igual de probables, la probabilidad es el número de casos favorables dividido entre el número de casos posibles. Salir impar con un dado: 3 entre 6, 0,5.'),
    (2, 'Una probabilidad siempre está entre 0 y 1. Vale 0 para el suceso imposible y 1 para el seguro.'),
    (3, 'Regla del complementario: la probabilidad de que no ocurra A es 1 menos la probabilidad de A.'),
    (4, 'Regla de la adición: la probabilidad de A o B es la de A, más la de B, menos la de la intersección.'),
    (5, 'Se resta la intersección porque, al sumar las dos probabilidades, los casos comunes se han contado dos veces. Si los sucesos son incompatibles, es decir, no pueden ocurrir a la vez, la intersección es 0 y no se resta nada.'),
]))
S.append(Scene('5.3.', 'Ejemplo: 20 empleados', 'mano', [
    Enun('20 empleados: **8** con formación en liderazgo (A), **6** en negociación (B) y **3** en ambas.'),
    Row(Img('t5_venn_form.svg', 520), '<div>' + Step(1, 'Intersección: **3**') + Step(2, 'Solo A: 8 − 3 = **5**. Solo B: 6 − 3 = **3**') + Step(3, 'Ninguna: 20 − 5 − 3 − 3 = **9**') + '</div>'),
    Res('Alguna: (8 + 6 − 3)/20 = **0,55**. Ninguna: 1 − 0,55 = **0,45**'),
    XL('=CONTAR.SI.CONJUNTO(B2:B21;"SI";C2:C21;"SI")/20', '→ 0,15'),
], [
    (1, 'Ejemplo de clase: 20 empleados. 8 tienen formación en liderazgo, 6 en negociación colectiva y 3 en ambas.'),
    (2, 'El diagrama se rellena con número de personas, empezando por la intersección: 3. Solo liderazgo: 8 menos 3, 5. Solo negociación: 6 menos 3, 3. Sin ninguna formación: 20 menos 5, menos 3, menos 3, es decir, 9.'),
    (3, 'Con el diagrama completo, cada probabilidad es un recuento. Alguna formación: 8 más 6 menos 3, 11 de 20, 0,55. Ninguna: 1 menos 0,55, 0,45. Es el mismo resultado que 9 entre 20.'),
    (4, 'En Excel, CONTAR.SI cuenta los casos que cumplen una condición y CONTAR.SI.CONJUNTO los que cumplen varias a la vez, que corresponde a la intersección. Después se divide entre el total, que se obtiene con CONTARA.'),
]))
# 5.4
S.append(Scene('5.4.', 'Probabilidad condicionada', 'teo', [
    F('P(A | B) = ' + frac('P(A ∩ B)', 'P(B)')),
    Li('Se lee «A **condicionada a** B». Si se sabe que ha ocurrido B, el total de casos pasa a ser **solo los de B**.'),
    Step(1, 'P(A | B): de los **6** con negociación, 3 tienen liderazgo → 3/6 = **0,5**'),
    Step(2, 'P(B | A): de los **8** con liderazgo, 3 tienen negociación → 3/8 = **0,375**'),
    Ojo('**P(A | B) y P(B | A) son distintas.** La condición, lo que va detrás de la barra, determina el **denominador**.'),
    F('Regla del producto: P(A ∩ B) = P(A) · P(B | A)'),
], [
    (1, 'Apartado 5.4: probabilidad condicionada. Es la probabilidad de A cuando se sabe que ha ocurrido B. Se calcula como la probabilidad de la intersección dividida entre la probabilidad de B.'),
    (2, 'La barra vertical se lee condicionada a. La idea es la misma que la de las frecuencias condicionadas del Tema 2: si se sabe que ha ocurrido B, el total de casos ya no es toda la población, sino solo los casos de B.'),
    (3, 'Con los 20 empleados: de los 6 que tienen negociación, 3 tienen también liderazgo. 3 entre 6, 0,5.'),
    (4, 'Y a la inversa: de los 8 que tienen liderazgo, 3 tienen negociación. 3 entre 8, 0,375.'),
    (5, 'Los dos resultados son distintos. La condición, el suceso que va detrás de la barra, es la que determina el denominador. Confundir las dos probabilidades es el error más frecuente del tema.'),
    (6, 'Despejando la fórmula se obtiene la regla del producto: la probabilidad de la intersección es la de A por la de B condicionada a A. Por ejemplo, si el 30 por ciento de la plantilla viaja en verano y, de ellos, el 40 por ciento viaja también en Semana Santa, la probabilidad de viajar en ambos periodos es 0,3 por 0,4, es decir, 0,12.'),
]))
# 5.5
S.append(Scene('5.5.', 'Sucesos independientes', 'teo', [
    F('Independientes ⟺ P(A ∩ B) = P(A) · P(B)'),
    Li('Saber que ha ocurrido uno **no cambia** la probabilidad del otro.'),
    Step(1, 'Empleados: 0,4 · 0,3 = **0,12**, pero P(A ∩ B) = **0,15** → **no** son independientes'),
    T(['', 'Incompatibles', 'Independientes'], [['¿Pueden ocurrir a la vez?', 'No', 'Sí'], ['Se comprueba con', 'P(A ∩ B) = 0', 'P(A ∩ B) = P(A) · P(B)']]),
    Ojo('**Independientes e incompatibles son conceptos distintos.** Es una pregunta habitual del tipo test.'),
], [
    (1, 'Apartado 5.5. Dos sucesos son independientes si la probabilidad de la intersección es igual al producto de sus probabilidades.'),
    (2, 'Significa que saber que ha ocurrido uno no modifica la probabilidad del otro.'),
    (3, 'Con los empleados: la probabilidad de liderazgo por la de negociación, 0,4 por 0,3, es 0,12. La probabilidad de la intersección es 0,15. No coinciden, así que los sucesos no son independientes: tener una de las formaciones aumenta la probabilidad de tener la otra.'),
    (4, 'Hay que distinguirlo de los sucesos incompatibles. Incompatibles significa que no pueden ocurrir a la vez, y su intersección vale 0. Independientes significa que pueden ocurrir a la vez, pero uno no influye en el otro.'),
    (5, 'De hecho, dos sucesos incompatibles con probabilidad mayor que cero no son independientes: si ha ocurrido uno, se sabe con seguridad que el otro no ha ocurrido.'),
], layout='full'))
# 5.6
S.append(Scene('5.6.', 'Teorema de la probabilidad total', 'teo', [
    Enun('El **60 %** de los candidatos tiene experiencia. Con experiencia supera la entrevista el **80 %**; sin ella, el **30 %**.'),
    Img('t5_arbol_entrevista.svg', 900),
    Li('**En cada rama se multiplica. Se suman las ramas que terminan en el mismo resultado.**'),
    F('P(supera) = 0,6 · 0,8 + 0,4 · 0,3 = 0,48 + 0,12 = **0,60**'),
    Li('**Comprobación con 1000 candidatos:** 600 con experiencia, superan 480. 400 sin ella, superan 120. Superan **600 de 1000**.'),
], [
    (1, 'Apartado 5.6: teorema de la probabilidad total. Se aplica cuando un resultado puede producirse a través de varios grupos. Ejemplo de clase: el 60 por ciento de los candidatos tiene experiencia. De ellos, el 80 por ciento supera la entrevista. De los que no tienen experiencia, solo el 30 por ciento.'),
    (2, 'Se representa con un diagrama de árbol. Las primeras ramas son los grupos: con experiencia o sin ella. Las segundas, el resultado que interesa: supera o no supera la entrevista.'),
    (3, 'Dos reglas: a lo largo de cada rama se multiplican las probabilidades, y se suman las ramas que terminan en el mismo resultado.'),
    (4, 'Con experiencia y supera: 0,6 por 0,8, 0,48. Sin experiencia y supera: 0,4 por 0,3, 0,12. La suma es 0,60. El 60 por ciento de los candidatos supera la entrevista.'),
    (5, 'El resultado se puede comprobar con frecuencias. De 1000 candidatos, 600 tienen experiencia y de ellos superan la entrevista 480. Los otros 400 no la tienen, y la superan 120. En total, 600 de 1000. Son las mismas operaciones, expresadas en número de personas.'),
]))
# 5.7
S.append(Scene('5.7.', 'Teorema de Bayes', 'teo', [
    F('P(E | supera) = ' + frac('probabilidad de la rama pedida', 'probabilidad total del resultado')),
    Step(1, 'Si ha superado la entrevista, ¿tenía experiencia? 0,48/0,60 = **0,80**'),
    Li('**A priori:** antes de conocer el resultado (60 %). **A posteriori:** una vez conocido (80 %).'),
    T(['Satisfacción', 'P(grupo)', 'P(deja | grupo)', 'Rama', 'Bayes'], [['Baja', '0,20', '0,40', '0,080', '**0,471**'], ['Media', '0,50', '0,15', '0,075', '**0,441**'], ['Alta', '0,30', '0,05', '0,015', '**0,088**'], ['**Total**', '1', '', '**0,17**', '1']]),
], [
    (1, 'Apartado 5.7: teorema de Bayes. Plantea la pregunta inversa: conocido el resultado, cuál es la probabilidad de cada grupo. Se calcula dividiendo la probabilidad de la rama pedida entre la probabilidad total del resultado.'),
    (2, 'Si un candidato ha superado la entrevista, ¿qué probabilidad hay de que tuviera experiencia? La rama con experiencia y supera, 0,48, entre la probabilidad total de superar, 0,60: 0,80. En frecuencias: de los 600 que la superan, 480 tenían experiencia.'),
    (3, 'El 60 por ciento inicial es la probabilidad a priori, antes de conocer el resultado. El 80 por ciento es la probabilidad a posteriori, una vez conocido. La información sobre la entrevista modifica la probabilidad.'),
    (4, 'Con tres grupos el procedimiento es el mismo y conviene organizarlo en una tabla. Grupos de satisfacción baja, media y alta, y la probabilidad de dejar la empresa en cada uno. La columna rama es el producto de las dos anteriores. Su suma, 0,17, es la probabilidad total: el 17 por ciento deja la empresa. La columna de Bayes es cada rama dividida entre 0,17: de quienes dejan la empresa, el 47,1 por ciento tenía satisfacción baja. Esa columna siempre suma 1.'),
], layout='full'))
# 5.8
S.append(Scene('5.8.', 'Tres sucesos con Venn', 'teo', [
    Row(Img('t5_venn3_ej8.svg', 560), '<div>' + Step(1, '**Centro:** los tres sucesos') + Step(2, '**Zonas de dos:** pareja − centro') + Step(3, '**Zonas de uno:** suceso − sus dos zonas de dos − centro') + Step(4, '**Fuera:** 100 − las siete zonas interiores') + '</div>'),
    Ojo('Las **8 zonas suman 100**. Una zona negativa indica un error en alguna resta.'),
    Res('Alguna: **94 %** · Ninguna: **6 %** · Exactamente dos: 54 + 0 + 5 = **59 %** · Solo una: 2 + 27 + 0 = **29 %**'),
], [
    (1, 'Apartado 5.8: problemas con tres sucesos. El método más fiable es rellenar las ocho zonas del diagrama de Venn, desde el centro hacia fuera. Primero el centro, la intersección de los tres sucesos.'),
    (2, 'Después, las tres zonas de dos sucesos: la probabilidad de cada pareja menos el centro.'),
    (3, 'A continuación, las zonas de un solo suceso: la probabilidad del suceso, menos las dos zonas de dos que le corresponden, menos el centro.'),
    (4, 'Por último, la zona exterior: 100 menos las siete zonas interiores.'),
    (5, 'Las ocho zonas deben sumar 100. Si alguna sale negativa, hay un error en una resta.'),
    (6, 'Con el diagrama completo, cada pregunta se responde sumando zonas. En el ejercicio 8 del boletín: alguna característica, el 94 por ciento. Ninguna, el 6. Exactamente dos, la suma de las tres zonas de dos, el 59. Y solo una, el 29.'),
]))
S.append(Scene('', '', 'title', card('Tema 5', 'Fin del Tema 5', 'Siguiente: el boletín del Tema 5 y las **Prácticas 9, 10 y 11**.'), [
    (3, 'Fin del Tema 5. En la guía están el boletín resuelto y las prácticas 9, 10 y 11. El orden de trabajo es siempre el mismo: definir los sucesos, dibujar el diagrama y, por último, hacer las cuentas.'),
]))
