# Tema 5. Introducción al cálculo de probabilidades

::: {.video data-v="t5"}
:::

**De qué trata el tema.** Hasta ahora se describían datos ya recogidos. En este tema se mide **cómo de probable** es que ocurra algo: que un empleado elegido al azar tenga una formación concreta o que un candidato supere una entrevista. La probabilidad es siempre un número entre 0 (imposible) y 1 (seguro). Las cuentas son sumas, restas, multiplicaciones y divisiones; la dificultad está en traducir el enunciado a sucesos.

## 5.1. Experimentos aleatorios y sucesos

**Experimento aleatorio.** Experimento cuyo resultado no se conoce antes de realizarlo: lanzar un dado, elegir un empleado al azar, revisar si un expediente tiene irregularidades. Si el resultado es siempre el mismo, el experimento es **determinista**.

**Espacio muestral.** Conjunto de todos los resultados posibles. Se representa con la letra griega Ω (omega). Al lanzar un dado: Ω = {1, 2, 3, 4, 5, 6}.

**Suceso.** Cualquier conjunto de resultados del experimento. Se nombra con una letra mayúscula.

- A = «salir par» = {2, 4, 6}.
- B = «salir múltiplo de 3» = {3, 6}.

| Suceso | Definición | Ejemplo con el dado |
|:---|:---|:---|
| **Elemental** | Un solo resultado | «Sale un 4» |
| **Seguro** (Ω) | Ocurre siempre | «Sale un número del 1 al 6» |
| **Imposible** (∅) | No puede ocurrir | «Sale un 7» |

**Pasos para empezar un ejercicio.** Antes de calcular, se define cada suceso con su letra y su significado: «A = el empleado tiene formación en liderazgo». Buena parte de los errores del tema se deben a no tener claro qué representa cada letra.

## 5.2. Operaciones con sucesos y diagramas de Venn

**Qué es un diagrama de Venn.** Un rectángulo que representa todo el espacio muestral, con un círculo para cada suceso. Permite ver qué resultados entran en cada operación.

**Las cuatro operaciones.** Con el dado, A = par y B = múltiplo de 3:

| Operación | Significado | Cómo se escribe | Resultado con el dado |
|:---|:---|:---|:---|
| **Unión** | A o B (o ambos) | A ∪ B | {2, 3, 4, 6} |
| **Intersección** | A y B a la vez | A ∩ B | {6} |
| **Complementario** | no A | Ā | {1, 3, 5} |
| **Diferencia** | A pero no B | A \\ B | {2, 4} |

![Unión](img/t5_venn_union.svg){width=45%} ![Intersección](img/t5_venn_inter.svg){width=45%}
![Complementario](img/t5_venn_comp.svg){width=45%} ![Diferencia](img/t5_venn_dif.svg){width=45%}

**Cómo se traduce el enunciado.**

- «o», «alguno», «al menos uno» → unión.
- «y», «a la vez», «los dos» → intersección.
- «no», «ninguno» → complementario.
- «solo A», «A pero no B» → diferencia.

**Sucesos incompatibles.** Dos sucesos son incompatibles si no pueden ocurrir a la vez; su intersección está vacía. En el diagrama, los círculos no se tocan. Ejemplo: «salir par» y «salir impar».

**Leyes de De Morgan.** Relacionan «ninguno» con «alguno»:

- No ocurre ni A ni B = lo contrario de «ocurre alguno». En notación: el complementario de A ∪ B es Ā ∩ B̄.
- No ocurren A y B a la vez = ocurre como mucho uno. En notación: el complementario de A ∩ B es Ā ∪ B̄.

La consecuencia práctica es **P(ninguno) = 1 − P(alguno)**, que aparece en casi todos los ejercicios.

## 5.3. La probabilidad y sus reglas básicas

**Qué es.** La probabilidad de un suceso es un número entre 0 y 1 que mide lo posible que es. Puede expresarse en porcentaje: 0,25 = 25 %.

**Regla de Laplace.** Si todos los resultados son igual de probables (un dado sin trucar, un empleado elegido al azar):

$$P(A)=\frac{\text{casos favorables}}{\text{casos posibles}}$$

Ejemplo: P(impar) = 3/6 = **0,5**; P(múltiplo de 3) = 2/6 = **0,333**.

**Reglas.**

| Regla | Fórmula | Significado |
|:---|:---|:---|
| Límites | entre 0 y 1 | Nunca es negativa ni mayor que 1 |
| Seguro e imposible | P(Ω) = 1 y P(∅) = 0 | |
| **Complementario** | **P(Ā) = 1 − P(A)** | La probabilidad de que no ocurra A |
| Incompatibles | P(A ∪ B) = P(A) + P(B) | Si no pueden ocurrir a la vez, se suman |
| **Adición** | **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)** | Se resta la intersección porque se ha sumado dos veces |

**Con tres sucesos**, la regla de la adición suma los tres sucesos, resta las tres intersecciones dos a dos y suma la intersección de los tres:

$$P(A\cup B\cup C)=P(A)+P(B)+P(C)-P(A\cap B)-P(A\cap C)-P(B\cap C)+P(A\cap B\cap C)$$

En la práctica es más sencillo rellenar el diagrama de Venn (apartado 5.8).

**Ejemplo.** De 20 empleados, 8 tienen formación en liderazgo (A), 6 en negociación colectiva (B) y 3 en ambas. Se elige uno al azar.

![Los 20 empleados: 5 solo liderazgo, 3 ambas, 3 solo negociación, 9 ninguna](img/t5_venn_form.svg){width=50%}

- Alguna de las dos formaciones (unión): P(A ∪ B) = 8/20 + 6/20 − 3/20 = 11/20 = **0,55**.
- Ninguna (De Morgan): 1 − 0,55 = **0,45**.

**Pasos para rellenar el diagrama.**

1. Intersección: 3 empleados tienen las dos formaciones.
2. Solo liderazgo: 8 − 3 = 5. Solo negociación: 6 − 3 = 3.
3. Fuera de los círculos: 20 − 5 − 3 − 3 = 9.

Con el diagrama completo, cada pregunta se responde sumando zonas: «alguna» = 5 + 3 + 3 = 11 de 20.

**En Excel** (hoja *Datos_Tema_5*: liderazgo en B2:B21 y negociación en C2:C21, con SI o NO):

- P(A): `=CONTAR.SI(B2:B21;"SI")/CONTARA(B2:B21)` → 0,4.
- P(A ∩ B): `=CONTAR.SI.CONJUNTO(B2:B21;"SI";C2:C21;"SI")/CONTARA(B2:B21)` → 0,15.
- P(A ∪ B): regla de la adición con las celdas anteriores → 0,55.

CONTAR.SI cuenta las celdas que cumplen una condición; CONTAR.SI.CONJUNTO, las que cumplen varias a la vez (la intersección); CONTARA cuenta las celdas no vacías (el total).

::: {custom-style="Ojo"}
**⚠️ En la unión se resta la intersección.** Si se suman los dos sucesos sin restarla, los casos comunes se cuentan dos veces y el resultado puede superar 1.
:::

## 5.4. Probabilidad condicionada

**Qué es.** Es la probabilidad de un suceso A cuando se sabe que ha ocurrido otro suceso B. Se escribe P(A | B) y se lee «probabilidad de A condicionada a B».

**Idea clave.** Si se sabe que ha ocurrido B, el total de casos ya no es toda la población, sino solo los casos de B.

**Ejemplo.** De los 20 empleados, 8 tienen formación en liderazgo (A), 6 en negociación (B) y 3 en ambas.

- P(A | B): de los 6 empleados con negociación, 3 tienen liderazgo → 3/6 = **0,5**.
- P(B | A): de los 8 empleados con liderazgo, 3 tienen negociación → 3/8 = **0,375**.

Los resultados son distintos porque el total de casos cambia en cada pregunta.

**Fórmula.**

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$$

Con el ejemplo: P(A ∩ B) = 3/20 = 0,15 y P(B) = 6/20 = 0,30, así que P(A | B) = 0,15/0,30 = **0,5**.

**Pasos para resolver un ejercicio.**

1. Identificar la condición, es decir, lo que se da por sabido. Suele aparecer tras «de los que», «entre los que» o «sabiendo que».
2. Denominador: la probabilidad (o el número de casos) de la condición.
3. Numerador: la probabilidad (o el número de casos) de que ocurran los dos sucesos.

**Regla del producto.** Despejando la fórmula: P(A ∩ B) = P(B) · P(A | B). Por ejemplo, si el 30 % de la plantilla viaja en verano y el 40 % de ellos viaja también en Semana Santa, P(ambos) = 0,30 · 0,40 = **0,12**.

**Complementario dentro de la condición.** P(Ā | B) = 1 − P(A | B). Si el 50 % de quienes tienen negociación tiene liderazgo, el otro 50 % no lo tiene.

::: {custom-style="Ojo"}
**⚠️ P(A | B) y P(B | A) son probabilidades distintas.** La condición, el suceso que va detrás de la barra, es la que determina el denominador. (En los apuntes, las dos frases que interpretan P(B | A) y P(A | B) en este ejemplo aparecen intercambiadas; la conclusión final es correcta.)
:::

## 5.5. Sucesos independientes

**Qué es.** Dos sucesos son independientes si saber que ha ocurrido uno no cambia la probabilidad del otro: P(A | B) = P(A).

**Fórmula para comprobarlo.**

$$A \text{ y } B \text{ son independientes} \iff P(A\cap B)=P(A)\cdot P(B)$$

**Ejemplo.** En los 20 empleados, P(A) · P(B) = 0,4 · 0,3 = 0,12, pero P(A ∩ B) = 0,15. Como no coinciden, **no son independientes**: tener una formación hace algo más probable tener la otra.

**Pasos para resolver un ejercicio.**

1. Calcular P(A) · P(B).
2. Compararlo con P(A ∩ B).
3. Si coinciden, son independientes; si no, son dependientes.

| | Incompatibles | Independientes |
|:---|:---|:---|
| ¿Pueden ocurrir a la vez? | No | Sí |
| Se comprueba con | P(A ∩ B) = 0 | P(A ∩ B) = P(A) · P(B) |

::: {custom-style="Ojo"}
**⚠️ Independientes e incompatibles son conceptos distintos.** Dos sucesos incompatibles con probabilidad mayor que 0 nunca son independientes: si ocurre uno, se sabe que el otro no ha ocurrido.
:::

## 5.6. Teorema de la probabilidad total

**Qué es.** Permite calcular la probabilidad de un suceso que puede ocurrir por varias vías, una por cada grupo de la población.

**Ejemplo.** El 60 % de los candidatos tiene experiencia (E). Con experiencia, supera la entrevista el 80 %; sin experiencia, el 30 %. ¿Qué probabilidad tiene un candidato cualquiera de superarla?

![Árbol de la entrevista: se multiplica a lo largo de cada camino](img/t5_arbol_entrevista.svg){width=80%}

**Pasos para resolver un ejercicio.**

1. Dibujar el árbol: primero las ramas de los grupos (con y sin experiencia) y después las del suceso (supera o no supera).
2. Multiplicar a lo largo de cada camino: con experiencia y supera = 0,6 · 0,8 = 0,48; sin experiencia y supera = 0,4 · 0,3 = 0,12.
3. Sumar los caminos que terminan en el suceso: 0,48 + 0,12 = **0,60**.

**Fórmula.**

$$P(A)=P(E)\cdot P(A\mid E)+P(\bar E)\cdot P(A\mid \bar E)=0{,}6\cdot 0{,}8+0{,}4\cdot 0{,}3=0{,}60$$

Con más grupos se añade una rama por grupo. Los grupos deben cubrir a toda la población sin solaparse (sus probabilidades suman 1); a esto se le llama **partición**.

**Comprobación con recuentos.** Sobre 1000 candidatos: 600 con experiencia, de los que superan 480; 400 sin experiencia, de los que superan 120. Superan 600 de 1000 → 0,60.

## 5.7. Teorema de Bayes

**Qué es.** Invierte la pregunta del árbol. El árbol va del grupo al resultado (de «tiene experiencia» a «supera la entrevista»); Bayes va del resultado al grupo: si un candidato **ha superado** la entrevista, ¿qué probabilidad hay de que **tuviera experiencia**?

**Fórmula.**

$$P(E\mid A)=\frac{P(E)\cdot P(A\mid E)}{P(A)}$$

El numerador es el camino del grupo que interesa; el denominador, la probabilidad total del apartado anterior.

**Ejemplo.** P(E | supera) = 0,48/0,60 = **0,80**. De los candidatos que superan la entrevista, el 80 % tenía experiencia. Con recuentos: de los 600 que la superan, 480 tenían experiencia.

**Probabilidad a priori y a posteriori.** El 60 % inicial es la probabilidad **a priori** (antes de conocer el resultado). El 80 % es la probabilidad **a posteriori** (después de saber que superó la entrevista).

**Ejemplo con tres grupos.** Satisfacción baja (20 %), media (50 %) y alta (30 %). La probabilidad de dejar la empresa en un año es 0,40, 0,15 y 0,05 respectivamente.

| Grupo | P(grupo) | P(deja \| grupo) | Camino | Bayes: camino / 0,17 |
|:---|---:|---:|---:|---:|
| Baja | 0,20 | 0,40 | 0,080 | **0,471** |
| Media | 0,50 | 0,15 | 0,075 | **0,441** |
| Alta | 0,30 | 0,05 | 0,015 | **0,088** |
| **Total** | 1 | | **0,17** | 1 |

- Probabilidad total: el 17 % de la plantilla deja la empresa en un año. Con 200 empleados, se esperan 200 · 0,17 = **34 bajas**.
- Bayes: de quienes se van, el 47,1 % tenía satisfacción baja, el 44,1 % media y el 8,8 % alta.

**Pasos para resolver un ejercicio.**

1. Tabla con una fila por grupo y dos columnas de datos: P(grupo) y P(suceso | grupo).
2. Columna del camino: producto de las dos anteriores.
3. Probabilidad total: suma de la columna del camino.
4. Bayes: cada camino dividido entre la probabilidad total. Esta columna suma 1.

**En Excel.** P(grupo) en B2:B4 y P(deja | grupo) en C2:C4. Camino: `=B2*C2`. Total: `=SUMA(D2:D4)`. Bayes: `=D2/$D$5`. Si los datos vienen en cantidades (1000, 2250 y 300 expedientes), P(grupo) = `=A2/SUMA($A$2:$A$4)`.

::: {custom-style="Ojo"}
**⚠️ El denominador de Bayes es la probabilidad total**, no la probabilidad del grupo. Por eso los ejercicios suelen pedir primero la probabilidad total y después Bayes.
:::

## 5.8. Problemas con tres sucesos: el Venn paso a paso

**Qué es.** Cuando hay tres sucesos (A, B y C) con sus intersecciones, el método más fiable es rellenar las 8 zonas del diagrama de Venn.

**Pasos para resolver un ejercicio.** Siempre de dentro hacia fuera:

1. **Centro:** A ∩ B ∩ C.
2. **Zonas de dos sucesos:** por ejemplo, «A y B pero no C» = P(A ∩ B) − centro.
3. **Zonas de un solo suceso:** por ejemplo, «solo A» = P(A) − las dos zonas de dos que tocan A − centro.
4. **Fuera de los tres:** 1 (o 100 %) menos la suma de las siete zonas anteriores.

Las 8 zonas deben sumar 1 (o 100 %). Una zona negativa indica un error en alguna resta.

**Ejemplo (Ejercicio 8 del boletín).** Universitarios 62 %, fijos 92 %, de 40 a 50 años 11 %; universitarios y fijos 60 %; universitarios y de 40 a 50, 6 %; fijos y de 40 a 50, 11 %; las tres características, 6 %.

![Las 8 zonas del Ejercicio 8, en %](img/t5_venn3_ej8.svg){width=55%}

Con el diagrama completo, cada pregunta es una suma de zonas:

- Alguna característica: las siete zonas interiores = 94 %.
- Ninguna: la zona exterior = 6 %.
- Exactamente dos: 54 + 0 + 5 = 59 %.
- Solo una: 2 + 27 + 0 = 29 %.

**Comprobación.** La [calculadora de diagramas de Venn](assets/venn.html) rellena las zonas a partir de las probabilidades y marca la zona de cada pregunta. Sirve para comprobar el resultado hecho a mano; en el examen hay que hacerlo sin ella.

## ✔ Comprueba que sabes hacer (Tema 5)

- Traducir un enunciado a sucesos con letras y a operaciones (unión, intersección, complementario).
- Aplicar la regla del complementario y la de la adición.
- Rellenar un diagrama de Venn de dos o tres sucesos, de dentro hacia fuera.
- Calcular una probabilidad condicionada e interpretarla.
- Comprobar si dos sucesos son independientes y distinguirlo de incompatibles.
- Resolver un árbol: probabilidad total y teorema de Bayes.
- Hacer todo lo anterior a mano con calculadora y, en Excel, contar con CONTAR.SI y CONTAR.SI.CONJUNTO.

# Boletín del Tema 5, resuelto

**Cómo usar este boletín.** En todos los ejercicios el primer paso es el mismo: definir los sucesos con letras e identificar qué da el enunciado (una probabilidad simple, una intersección o una condicionada). Conviene intentar cada ejercicio en papel antes de leer la solución.

## Ejercicio 1. Minería y enfermedad

::: {custom-style="Enunciado"}
El 30 % de los habitantes de un pueblo trabaja en la minería (M) y el 3 % tiene una enfermedad (E). El 2 % trabaja en la minería y tiene la enfermedad. ¿Qué probabilidad hay de que una persona elegida al azar trabaje en la minería **o** tenga la enfermedad?
:::

Datos: P(M) = 0,30; P(E) = 0,03; P(M ∩ E) = 0,02. La pregunta usa «o», así que se pide la **unión**.

P(M ∪ E) = 0,30 + 0,03 − 0,02 = **0,31**.

**Resultado.** El 31 % de los habitantes trabaja en la minería, tiene la enfermedad o las dos cosas.

## Ejercicio 2. Promoción interna

::: {custom-style="Enunciado"}
El 40 % de los puestos se cubre por promoción interna (I) y, de ellos, el 70 % desempeña bien el puesto (B). De los candidatos externos (60 %), solo el 50 %. Si un trabajador hace bien su trabajo, ¿qué probabilidad hay de que haya entrado por promoción interna?
:::

Se conoce el resultado (hace bien su trabajo) y se pregunta por el grupo (promoción interna): es un ejercicio de **Bayes**.

1. Caminos: interna y bien = 0,4 · 0,7 = 0,28. Externa y bien = 0,6 · 0,5 = 0,30.
2. Probabilidad total de hacerlo bien: P(B) = 0,28 + 0,30 = 0,58.
3. Bayes: P(I | B) = 0,28 / 0,58 = **0,4828**.

**Resultado.** De los trabajadores que desempeñan bien el puesto, el 48,3 % entró por promoción interna.

**En Excel.** P(grupo) en B2:B3 (0,4 y 0,6) y P(bien | grupo) en C2:C3 (0,7 y 0,5): `=B2*C2/SUMAPRODUCTO(B2:B3;C2:C3)` → 0,4828. SUMAPRODUCTO calcula la probabilidad total en una sola operación.

## Ejercicio 3. Huelga y acuerdo salarial

::: {custom-style="Enunciado"}
El 70 % de las empresas llega a un acuerdo salarial y el 30 % no. Con acuerdo, la probabilidad de huelga es del 5 %; sin acuerdo, del 40 %. ¿Probabilidad de huelga en el sector?
:::

Hay dos vías para llegar a la huelga (con acuerdo y sin acuerdo): **probabilidad total**.

P(huelga) = 0,7 · 0,05 + 0,3 · 0,40 = 0,035 + 0,12 = **0,155**.

**Resultado.** La probabilidad de huelga en el sector es del 15,5 %.

## Ejercicio 4. Seguro de coche: dos grupos de riesgo

::: {custom-style="Enunciado"}
Dos grupos de riesgo: el primero es el 60 % de la población y el segundo el 40 %. La probabilidad de accidente es 0,03 en el primero y 0,09 en el segundo. a) Probabilidad de accidente. b) y c) Si ha tenido un accidente, probabilidad de que sea del primer grupo y del segundo. d) y e) Si **no** ha tenido accidente, probabilidad de que sea del primer grupo y del segundo.
:::

| Grupo | P(grupo) | P(acc. \| grupo) | Acc.: camino | Sin acc.: camino |
|:---|---:|---:|---:|---:|
| 1.º | 0,6 | 0,03 | 0,6 · 0,03 = 0,018 | 0,6 · 0,97 = 0,582 |
| 2.º | 0,4 | 0,09 | 0,4 · 0,09 = 0,036 | 0,4 · 0,91 = 0,364 |
| **Total** | 1 | | **0,054** | **0,946** |

- **a)** P(accidente) = **0,054** (5,4 %).
- **b)** P(1.º | accidente) = 0,018 / 0,054 = **0,3333**.
- **c)** P(2.º | accidente) = 0,036 / 0,054 = **0,6667**. (b + c = 1 ✔)
- **d)** P(1.º | sin accidente) = 0,582 / 0,946 = **0,6152**.
- **e)** P(2.º | sin accidente) = 0,364 / 0,946 = **0,3848**. (d + e = 1 ✔)

**Resultado.** Aunque el segundo grupo es más pequeño, dos de cada tres accidentes son de personas del segundo grupo, porque su riesgo es el triple.

**Sin accidente.** Es el complementario dentro de cada grupo: 1 − 0,03 = 0,97 y 1 − 0,09 = 0,91.

## Ejercicio 5. Conflictos en los equipos de trabajo

::: {custom-style="Enunciado"}
El 30 % de los equipos tiene problemas de comunicación pero no exceso de carga; el 20 % tiene exceso de carga pero no problemas de comunicación; y el 70 % tiene alguno de los dos problemas. La probabilidad de conflicto es del 50 % con solo comunicación, del 40 % con solo carga, del 80 % con los dos y del 10 % sin ninguno. ¿Probabilidad de conflicto? Dibuja la partición en un Venn.
:::

Sucesos: C = problemas de comunicación; K = exceso de carga.

**Paso 1: los cuatro grupos de la partición** (diagrama de Venn de dos círculos).

- Solo C: 0,30. Solo K: 0,20.
- Los dos: alguno (0,70) − solo C − solo K = 0,70 − 0,30 − 0,20 = **0,20**.
- Ninguno: 1 − 0,70 = **0,30**.

Suman 0,30 + 0,20 + 0,20 + 0,30 = 1 ✔.

**Paso 2: probabilidad total** con los cuatro grupos:

P(conflicto) = 0,30 · 0,5 + 0,20 · 0,4 + 0,20 · 0,8 + 0,30 · 0,1 = 0,15 + 0,08 + 0,16 + 0,03 = **0,42**.

**Resultado.** El 42 % de los equipos está en conflicto.

## Ejercicio 6. Abogados expertos y novatos

::: {custom-style="Enunciado"}
El 60 % de los casos los lleva un abogado experto, que gana el 90 % de las veces. Los novatos ganan el 50 %. a) Probabilidad de ganar un caso al azar. b) Si se ganó, probabilidad de que lo llevara un experto.
:::

- **a)** Total: 0,6 · 0,9 + 0,4 · 0,5 = 0,54 + 0,20 = **0,74**.
- **b)** Bayes: 0,54 / 0,74 = **0,7297**.

**Resultado.** Se gana el 74 % de los casos. De los casos ganados, el 73 % los llevó un experto.

## Ejercicio 7. La prueba forense

::: {custom-style="Enunciado"}
El 1 % de los acusados es culpable. Una prueba da positivo en el 99 % de los culpables y en el 5 % de los inocentes (falso positivo). Si un acusado da positivo, ¿qué probabilidad hay de que sea culpable?
:::

1. Positivo y culpable: 0,01 · 0,99 = 0,0099.
2. Positivo e inocente: 0,99 · 0,05 = 0,0495.
3. P(positivo) = 0,0099 + 0,0495 = 0,0594.
4. Bayes: P(culpable | positivo) = 0,0099 / 0,0594 = **0,1667**.

**Comprobación con recuentos.** Sobre 10 000 acusados: 100 culpables, de los que dan positivo 99; 9900 inocentes, de los que dan positivo el 5 %, 495. Hay 594 positivos y solo 99 son culpables → 99/594 = **0,1667**.

**Resultado.** Solo 1 de cada 6 positivos es culpable (16,7 %), aunque la prueba detecte al 99 % de los culpables. Como los inocentes son muchos más, sus falsos positivos son mayoría.

## Ejercicio 8. Tres características de la plantilla

::: {custom-style="Enunciado"}
A = formación universitaria (62 %), B = personal fijo (92 %), C = entre 40 y 50 años (11 %). A y B: 60 %. A y C: 6 %. B y C: 11 %. Las tres: 6 %. Probabilidad de: 1) alguna característica; 2) ninguna; 3) exactamente dos; 4) una sola. Resuélvelo con un diagrama de Venn.
:::

Se rellena el diagrama de dentro hacia fuera (en %):

1. Centro (las tres): **6**.
2. Zonas de dos: A y B sin C = 60 − 6 = **54**. A y C sin B = 6 − 6 = **0**. B y C sin A = 11 − 6 = **5**.
3. Zonas de uno: solo A = 62 − 54 − 0 − 6 = **2**. Solo B = 92 − 54 − 5 − 6 = **27**. Solo C = 11 − 0 − 5 − 6 = **0**.
4. Fuera: 100 − (6 + 54 + 0 + 5 + 2 + 27 + 0) = 100 − 94 = **6**.

![Venn del Ejercicio 8](img/t5_venn3_ej8.svg){width=55%}

- **1) Alguna:** 94 % → **0,94**. (Con la fórmula: 62 + 92 + 11 − 60 − 6 − 11 + 6 = 94 ✔.)
- **2) Ninguna:** **0,06**.
- **3) Exactamente dos:** 54 + 0 + 5 = 59 % → **0,59**.
- **4) Una sola:** 2 + 27 + 0 = 29 % → **0,29**.

Comprobación: ninguna + una + dos + tres = 6 + 29 + 59 + 6 = 100 ✔.

## Ejercicio 9. Productos tóxicos

::: {custom-style="Enunciado"}
De cada 1000 unidades: 15 tienen A, 17 B, 21 C, 10 A y B, 9 B y C, 7 A y C, y 970 ninguno. Probabilidad de: 1) sanción (tener alguno); 2) solo A; 3) A y no C; 4) A y B y no C; 5) a lo sumo uno; 6) más de uno.
:::

El enunciado **no da el centro** (las tres a la vez). Se obtiene con la regla de la adición, porque se sabe cuántas unidades tienen alguno: 1000 − 970 = 30.

30 = 15 + 17 + 21 − 10 − 9 − 7 + centro → 30 = 27 + centro → **centro = 3**.

A continuación, de dentro hacia fuera:

- Zonas de dos: A y B sin C = 10 − 3 = **7**. B y C sin A = 9 − 3 = **6**. A y C sin B = 7 − 3 = **4**.
- Zonas de uno: solo A = 15 − 7 − 4 − 3 = **1**. Solo B = 17 − 7 − 6 − 3 = **1**. Solo C = 21 − 4 − 6 − 3 = **8**.
- Fuera: **970**. Comprobación: 3 + 7 + 6 + 4 + 1 + 1 + 8 + 970 = 1000 ✔.

![Venn del Ejercicio 9](img/t5_venn3_ej9.svg){width=55%}

1. **Sanción** (alguno): 30/1000 = **0,03**.
2. **Solo A:** 1/1000 = **0,001**.
3. **A y no C:** solo A + (A y B sin C) = 1 + 7 = 8 → **0,008**.
4. **A y B y no C:** 7 → **0,007**.
5. **A lo sumo uno** (ninguno o exactamente uno): 970 + 1 + 1 + 8 = 980 → **0,98**.
6. **Más de uno:** 7 + 6 + 4 + 3 = 20 → **0,02**. (5 y 6 suman 1 ✔.)

«A lo sumo uno» significa ninguno o uno; «más de uno», dos o tres. Son sucesos complementarios: sus probabilidades suman 1.
