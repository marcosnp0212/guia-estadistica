# Tema 5. Introducción al cálculo de probabilidades

::: {custom-style="Idea"}
**🧠 La idea del tema.** Hasta ahora describíamos datos que **ya teníamos**. Ahora damos un paso más: medir **cómo de posible** es que pase algo. Por ejemplo, que un empleado elegido al azar tenga formación en liderazgo, o que un candidato pase la entrevista. Ese número se llama **probabilidad** y siempre está entre 0 (imposible) y 1 (seguro). Casi todo el tema son **sumas, restas, multiplicaciones y divisiones** de probabilidades, con dos dibujos que lo ordenan todo: el **diagrama de Venn** y el **árbol**.
:::

## 5.1. Experimentos aleatorios y sucesos

**Experimento aleatorio.** Algo que se puede repetir y del que **no sabemos el resultado antes** de hacerlo: lanzar un dado, elegir un empleado al azar, mirar si un expediente tiene irregularidades. Lo contrario es un experimento **determinista**: siempre da lo mismo (soltar una piedra: siempre cae).

**Espacio muestral (Ω).** La lista de **todos** los resultados posibles. Al lanzar un dado: Ω = {1, 2, 3, 4, 5, 6}.

**Suceso.** Cualquier grupo de resultados que nos interese. Se nombra con una letra mayúscula.

- A = "salir par" = {2, 4, 6}.
- B = "salir múltiplo de 3" = {3, 6}.

Tres sucesos con nombre propio:

| Suceso | Qué es | Ejemplo con el dado |
|:---|:---|:---|
| **Elemental** | Un solo resultado | "Sale un 4" |
| **Seguro** (Ω) | Pasa siempre | "Sale un número del 1 al 6" |
| **Imposible** (∅) | No puede pasar nunca | "Sale un 7" |

::: {custom-style="Truco"}
**💡 Para el examen.** Antes de calcular nada, **escribe los sucesos con letras y en palabras**: "A = el empleado tiene formación en liderazgo". La mitad de los fallos de este tema vienen de no tener claro qué es cada letra.
:::

## 5.2. Operaciones con sucesos y diagramas de Venn

Un **diagrama de Venn** es un rectángulo (todo Ω) con un círculo por cada suceso. Sirve para **ver** las operaciones.

| Operación | Se escribe | Se lee | En el dado (A = par, B = múltiplo de 3) |
|:---|:---|:---|:---|
| **Unión** | A ∪ B | A **o** B (o los dos) | {2, 3, 4, 6} |
| **Intersección** | A ∩ B | A **y** B a la vez | {6} |
| **Complementario** | Ā (o Aᶜ) | **no** A | {1, 3, 5} |
| **Diferencia** | A \\ B | A **pero no** B | {2, 4} |

![Unión](img/t5_venn_union.svg){width=45%} ![Intersección](img/t5_venn_inter.svg){width=45%}

![Complementario](img/t5_venn_comp.svg){width=45%} ![Diferencia](img/t5_venn_dif.svg){width=45%}

::: {custom-style="Truco"}
**💡 Traducir el enunciado.** "o", "alguno", "al menos uno" → **∪**. "y", "a la vez", "los dos" → **∩**. "no", "ninguno" → **complementario**. "solo A", "A pero no B" → **diferencia**.
:::

**Incompatibles.** Dos sucesos son incompatibles si **no pueden pasar a la vez**: A ∩ B = ∅. En el dibujo, los círculos no se tocan. Ejemplo: "salir par" y "salir impar".

**Partir la unión en trozos.** A ∪ B se puede dividir en tres trozos que no se pisan: **solo A**, **A y B**, **solo B**. Esta es la idea que se usa en todos los ejercicios de Venn: **rellenar cada trozo con su número**.

### Las leyes de De Morgan

Dos igualdades que sirven para pasar de "ninguno" a "alguno" y al revés:

- **No (A o B) = (no A) y (no B).** En símbolos: el complementario de A ∪ B es Ā ∩ B̄. Es decir: "**ninguno** de los dos" es lo contrario de "**alguno**".
- **No (A y B) = (no A) o (no B).** El complementario de A ∩ B es Ā ∪ B̄: "no los dos a la vez" es lo contrario de "los dos".

::: {custom-style="Ojo"}
**⚠️ La que más se usa.** P(ninguno) = 1 − P(alguno), es decir, P(Ā ∩ B̄) = 1 − P(A ∪ B). Sale en casi todos los ejercicios.
:::

::: {custom-style="Otra"}
Piensa en una fiesta. "No vino ni Ana ni Luis" es lo mismo que "Ana no vino **y** Luis no vino". Y es justo lo contrario de "vino alguno de los dos". De Morgan solo dice eso, con símbolos.
:::

## 5.3. La probabilidad y sus reglas básicas

**Probabilidad.** Un número entre **0 y 1** que mide cómo de posible es un suceso. 0 = imposible; 1 = seguro. Se puede dar en % (0,25 = 25 %).

### La regla de Laplace

Si todos los resultados tienen la misma posibilidad (un dado no trucado, un empleado elegido al azar):

$$P(A)=\frac{\text{casos favorables}}{\text{casos posibles}}$$

**Ejemplo.** Salir impar con un dado: 3 casos favorables de 6 → P = 3/6 = **0,5**. Múltiplo de 3: 2 de 6 → P = **0,333**.

### Las reglas que hay que saberse

| Regla | Fórmula | En palabras |
|:---|:---|:---|
| Límites | 0 ≤ P(A) ≤ 1 | Nunca negativa, nunca más de 1 |
| Seguro e imposible | P(Ω) = 1 · P(∅) = 0 | |
| **Complementario** | **P(Ā) = 1 − P(A)** | Lo que no es A es "el resto hasta 1" |
| Incompatibles | P(A ∪ B) = P(A) + P(B) | Si no se pisan, se suman |
| **Regla de la adición** | **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)** | Se resta la parte común porque se ha contado dos veces |

**Con tres sucesos** la regla de la adición es más larga, pero sigue la misma idea (sumar los tres, restar las parejas y volver a sumar el trozo de los tres):

$$P(A\cup B\cup C)=P(A)+P(B)+P(C)-P(A\cap B)-P(A\cap C)-P(B\cap C)+P(A\cap B\cap C)$$

En los ejercicios con tres sucesos es más fácil **rellenar el diagrama de Venn** (apartado 5.8) que usar esta fórmula.

### Ejemplo de clase: formación de 20 empleados

20 empleados. 8 tienen formación en liderazgo (A), 6 en negociación colectiva (B) y 3 tienen las dos. Elegimos uno al azar.

**¿Probabilidad de que tenga alguna de las dos formaciones?** "Alguna" = unión:

P(A ∪ B) = 8/20 + 6/20 − 3/20 = 11/20 = **0,55**.

**¿Y de que no tenga ninguna?** "Ninguna" = lo contrario de "alguna" (De Morgan):

P(Ā ∩ B̄) = 1 − 0,55 = **0,45**.

![Los 20 empleados repartidos: 5 solo liderazgo, 3 las dos, 3 solo negociación, 9 ninguna](img/t5_venn_form.svg){width=50%}

::: {custom-style="Mano"}
**✍️ A mano: rellena el Venn con personas, no con fórmulas.** Empieza **por el centro**: 3 tienen las dos. Solo liderazgo: 8 − 3 = 5. Solo negociación: 6 − 3 = 3. Fuera de los círculos: 20 − 5 − 3 − 3 = 9. Ahora cualquier pregunta es contar: "alguna" = 5 + 3 + 3 = 11 de 20 = 0,55.
:::

::: {custom-style="Excel"}
**🖥️ En Excel** (hoja de clase *Datos_Tema_5*: liderazgo en B2:B21 y negociación en C2:C21, con SI o NO).

- P(A): `=CONTAR.SI(B2:B21;"SI")/CONTARA(B2:B21)` → 0,4.
- P(A ∩ B): `=CONTAR.SI.CONJUNTO(B2:B21;"SI";C2:C21;"SI")/CONTARA(B2:B21)` → 0,15.
- P(A ∪ B): con la regla de la adición, `=B24+B25-B26` (las tres celdas anteriores) → 0,55.

CONTAR.SI cuenta las celdas que cumplen **una** condición; CONTAR.SI.CONJUNTO, las que cumplen **varias a la vez** (es la intersección). CONTARA cuenta las celdas no vacías: el total.
:::

## 5.4. Probabilidad condicionada

**Qué es.** La probabilidad de A **sabiendo que ya ha pasado B**. Se escribe **P(A | B)** y se lee "A condicionado a B" o "A sabiendo B".

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$$

La idea es la misma que en el Tema 2: **hacer zoom en un grupo**. Saber que ha pasado B quiere decir que ya **solo miramos a los de B**, y nos preguntamos qué parte de ellos tiene también A.

**Ejemplo (los 20 empleados).**

- **P(A | B)**: de los 6 que tienen negociación, ¿cuántos tienen también liderazgo? 3 de 6 → **0,5**. Con la fórmula: 0,15 / 0,30 = 0,5.
- **P(B | A)**: de los 8 que tienen liderazgo, ¿cuántos tienen también negociación? 3 de 8 → **0,375**.

**Interpretación:** el 50 % de quienes tienen formación en negociación tiene también liderazgo, y el 37,5 % de quienes tienen liderazgo tiene también negociación.

::: {custom-style="Ojo"}
**⚠️ P(A | B) y P(B | A) no son lo mismo.** Lo que va **detrás de la barra** es el grupo en el que haces zoom, y su probabilidad es la que va **abajo** en la división. (En los apuntes, las dos frases que explican P(B|A) y P(A|B) en este ejemplo aparecen intercambiadas; la conclusión final, la de arriba, es la correcta.)
:::

**Regla del producto.** Si despejas de la fórmula:

$$P(A\cap B)=P(A)\cdot P(B\mid A)=P(B)\cdot P(A\mid B)$$

Sirve cuando te dan una condicionada y quieres la intersección. Ejemplo: el 30 % viaja en verano y, de esos, el 40 % viaja también en Semana Santa → los que viajan en las dos son 0,3 · 0,4 = **0,12**.

**El complementario dentro del grupo.** P(Ā | B) = 1 − P(A | B). Si el 50 % de los de negociación tiene liderazgo, el otro 50 % no lo tiene. El grupo (B) no cambia.

## 5.5. Sucesos independientes

**Qué es.** A y B son independientes si **saber uno no cambia nada** la probabilidad del otro: P(A | B) = P(A). Es lo mismo que en el Tema 2: el grupo no da ninguna pista.

La forma práctica de comprobarlo:

$$A \text{ y } B \text{ independientes} \iff P(A\cap B)=P(A)\cdot P(B)$$

**Ejemplo.** ¿Son independientes las dos formaciones de los 20 empleados? P(A) · P(B) = 0,4 · 0,3 = 0,12, pero P(A ∩ B) = 0,15. **No coinciden → no son independientes.** Tener una formación hace un poco más probable tener la otra.

::: {custom-style="Ojo"}
**⚠️ Independientes no es lo mismo que incompatibles.** Es la trampa clásica del test.

- **Incompatibles:** no pueden pasar a la vez → P(A ∩ B) = 0.
- **Independientes:** pueden pasar a la vez, pero uno no influye en el otro → P(A ∩ B) = P(A) · P(B).

Si dos sucesos con probabilidad positiva son incompatibles, **no** son independientes: saber que pasó uno te dice que el otro seguro que no pasó.
:::

## 5.6. Teorema de la probabilidad total

**Para qué sirve.** Para calcular la probabilidad de algo que puede pasar **por varios caminos**. Ejemplo: un candidato puede pasar la entrevista teniendo experiencia o sin tenerla.

**Ejemplo de clase.** El 60 % de los candidatos tiene experiencia (E). De los que tienen experiencia, el 80 % pasa la entrevista. De los que no, solo el 30 %. ¿Qué probabilidad hay de que un candidato cualquiera pase?

La herramienta es el **árbol**: primero las ramas de los grupos y después las del suceso que nos interesa.

![Árbol de la entrevista: se multiplica a lo largo de cada camino](img/t5_arbol_entrevista.svg){width=80%}

Dos reglas para usar el árbol:

1. **A lo largo de un camino, se multiplica.** Tener experiencia y pasar: 0,6 · 0,8 = 0,48.
2. **Entre caminos que llevan al mismo final, se suma.** Pasar: 0,48 + 0,12 = **0,60**.

Esa suma es el teorema de la probabilidad total:

$$P(A)=P(E)\cdot P(A\mid E)+P(\bar E)\cdot P(A\mid \bar E)=0{,}6\cdot 0{,}8+0{,}4\cdot 0{,}3=0{,}60$$

Con más grupos se hace igual, con una rama más por grupo. Lo importante es que los grupos **no se pisen y lo cubran todo** (que sus probabilidades sumen 1). A eso se le llama una **partición**.

::: {custom-style="Mano"}
**✍️ A mano: el truco de las 1000 personas.** Si las probabilidades te lían, imagina 1000 candidatos. 600 tienen experiencia y de ellos pasan el 80 %: 480. 400 no tienen experiencia y pasan el 30 %: 120. Pasan 480 + 120 = 600 de 1000 → **0,60**. Son las mismas cuentas, pero con personas.
:::

## 5.7. Teorema de Bayes

**Para qué sirve.** Para darle la vuelta a la pregunta. El árbol va de grupo a resultado (de "tiene experiencia" a "pasa"). Bayes va **del resultado al grupo**: "si **ha pasado** la entrevista, ¿qué probabilidad hay de que **tuviera experiencia**?".

$$P(E\mid A)=\frac{P(E)\cdot P(A\mid E)}{P(A)}=\frac{\text{el camino que te interesa}}{\text{la suma de todos los caminos que acaban igual}}$$

**Ejemplo.** P(E | pasa) = 0,48 / 0,60 = **0,80**. De los que pasan la entrevista, el 80 % tenía experiencia.

El denominador es el resultado de la probabilidad total. Por eso los ejercicios suelen pedir las dos cosas seguidas: primero la total y después Bayes.

::: {custom-style="Mano"}
**✍️ A mano, con las 1000 personas.** Pasan 600: 480 con experiencia y 120 sin ella. De los 600 que pasan, 480 tenían experiencia → 480/600 = **0,80**.
:::

::: {custom-style="Ojo"}
**⚠️ Las probabilidades del principio se llaman "a priori"** (antes de saber nada: el 60 % tiene experiencia). Las que calcula Bayes, **"a posteriori"** (después de saber que pasó la entrevista: el 80 %). Saber el resultado **cambia** la probabilidad del grupo.
:::

### Ejemplo de clase con tres grupos: bajas en una empresa

Satisfacción baja (20 %), media (50 %) y alta (30 %). La probabilidad de dejar la empresa en un año es 0,40, 0,15 y 0,05, según el grupo.

| Grupo | P(grupo) | P(deja \| grupo) | Camino: P(grupo) · P(deja \| grupo) | Bayes: camino / 0,17 |
|:---|---:|---:|---:|---:|
| Baja | 0,20 | 0,40 | 0,080 | **0,471** |
| Media | 0,50 | 0,15 | 0,075 | **0,441** |
| Alta | 0,30 | 0,05 | 0,015 | **0,088** |
| **Total** | 1 | | **P(deja) = 0,17** | 1 |

- **Probabilidad total:** el 17 % de la plantilla se va en un año. Con 200 empleados, se esperan 200 · 0,17 = **34 bajas**.
- **Bayes:** de los que se van, el 47,1 % tenía satisfacción baja, el 44,1 % media y el 8,8 % alta. Las tres suman 1.

::: {custom-style="Truco"}
**💡 La tabla lo hace todo.** Una fila por grupo y cuatro columnas: P(grupo), P(suceso | grupo), su producto y el producto dividido entre el total. La suma de la tercera columna es la **probabilidad total**; la cuarta columna son los **Bayes**, y siempre suma 1.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** P(grupo) en B2:B4 y P(deja | grupo) en C2:C4. Camino en D2: `=B2*C2` (arrastra). Total: `=SUMA(D2:D4)` en D5. Bayes en E2: `=D2/$D$5` (arrastra). Si te dan cantidades en vez de porcentajes (1000, 2250 y 300 expedientes), la P(grupo) es cada cantidad entre el total: `=A2/SUMA($A$2:$A$4)`.
:::

## 5.8. Problemas con tres sucesos: el Venn paso a paso

Cuando te dan tres sucesos (A, B y C) con sus intersecciones, lo más seguro es **rellenar los 8 trozos del diagrama**, siempre en este orden, **de dentro afuera**:

1. **El centro:** A ∩ B ∩ C.
2. **Las tres zonas de dos:** por ejemplo, "A y B pero no C" = P(A ∩ B) − centro.
3. **Las tres zonas de uno solo:** por ejemplo, "solo A" = P(A) − (las dos zonas de dos que tocan A) − centro.
4. **Fuera de todo:** 1 (o 100 %) menos la suma de los siete trozos.

Comprueba que **los 8 trozos suman 1 (o 100 %)**. Si te sale un número negativo, te has equivocado en una resta.

**Ejemplo (Ejercicio 8 del boletín).** Universitarios 62 %, fijos 92 %, de 40 a 50 años 11 %; universitarios y fijos 60 %; universitarios y de 40 a 50, 6 %; fijos y de 40 a 50, 11 %; las tres cosas, 6 %.

![Los 8 trozos del Ejercicio 8, en %](img/t5_venn3_ej8.svg){width=55%}

Con el dibujo relleno, cualquier pregunta es sumar trozos:

- **Alguna característica:** todos los trozos de dentro = 94 %.
- **Ninguna:** el de fuera = 6 %.
- **Exactamente dos:** las tres zonas de dos = 54 + 0 + 5 = 59 %.
- **Solo una:** las tres zonas de uno = 2 + 27 + 0 = 29 %.

::: {custom-style="Truco"}
**💡 Calculadora de diagramas de Venn.** En **[esta calculadora](assets/venn.html)** escribes las probabilidades de los sucesos y de sus intersecciones y te rellena los trozos, comprueba que suman el total y marca en el dibujo la zona de cada pregunta ("alguno", "exactamente dos", "solo A"...). Úsala para **comprobar** lo que hayas hecho a mano, no para saltarte el paso: en el examen la tienes que hacer tú.
:::

## ✔ Comprueba que sabes hacer (Tema 5)

- Traducir un enunciado a sucesos con letras y a operaciones (unión, intersección, complementario).
- Usar la regla del complementario y la de la adición.
- Rellenar un diagrama de Venn de dos o tres sucesos, de dentro afuera.
- Calcular una probabilidad condicionada e interpretarla.
- Comprobar si dos sucesos son independientes y distinguirlo de incompatibles.
- Hacer un árbol: probabilidad total y teorema de Bayes.
- Hacer todo lo anterior **a mano con calculadora** y, en Excel, contar con CONTAR.SI y CONTAR.SI.CONJUNTO.

# Boletín del Tema 5, resuelto

::: {custom-style="Idea"}
**🧠 Cómo usar este boletín.** En todos los ejercicios el primer paso es el mismo: **escribir los sucesos con letras** y apuntar qué te dan (¿es una probabilidad normal, una intersección o una condicionada?). Con eso, la mitad del ejercicio está hecha. Inténtalo primero en papel y luego abre la solución.
:::

## Ejercicio 1. Minería y enfermedad

::: {custom-style="Enunciado"}
El 30 % de los habitantes de un pueblo trabaja en la minería (M) y el 3 % tiene una enfermedad (E). El 2 % trabaja en la minería y tiene la enfermedad. ¿Qué probabilidad hay de que una persona elegida al azar trabaje en la minería **o** tenga la enfermedad?
:::

Datos: P(M) = 0,30; P(E) = 0,03; P(M ∩ E) = 0,02. Nos piden "o" → **unión**.

P(M ∪ E) = 0,30 + 0,03 − 0,02 = **0,31**.

::: {custom-style="Resultado"}
**✅** El 31 % de los habitantes trabaja en la minería, tiene la enfermedad o las dos cosas.
:::

## Ejercicio 2. Promoción interna

::: {custom-style="Enunciado"}
El 40 % de los puestos se cubre por promoción interna (I) y, de ellos, el 70 % desempeña bien el puesto (B). De los candidatos externos (60 %), solo el 50 %. Si un trabajador hace bien su trabajo, ¿qué probabilidad hay de que haya entrado por promoción interna?
:::

"Si hace bien su trabajo, ¿qué probabilidad hay de que venga de dentro?" → del resultado al grupo → **Bayes**.

1. Caminos: interna y bien = 0,4 · 0,7 = 0,28. Externa y bien = 0,6 · 0,5 = 0,30.
2. Probabilidad total de hacerlo bien: P(B) = 0,28 + 0,30 = 0,58.
3. Bayes: P(I | B) = 0,28 / 0,58 = **0,4828**.

::: {custom-style="Resultado"}
**✅** De los trabajadores que desempeñan bien el puesto, el 48,3 % entró por promoción interna.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** P(grupo) en B2:B3 (0,4 y 0,6), P(bien | grupo) en C2:C3 (0,7 y 0,5). `=B2*C2/SUMAPRODUCTO(B2:B3;C2:C3)` → 0,4828. SUMAPRODUCTO hace de un golpe la probabilidad total.
:::

## Ejercicio 3. Huelga y acuerdo salarial

::: {custom-style="Enunciado"}
El 70 % de las empresas llega a un acuerdo salarial y el 30 % no. Con acuerdo, la probabilidad de huelga es del 5 %; sin acuerdo, del 40 %. ¿Probabilidad de huelga en el sector?
:::

Dos caminos para llegar a huelga → **probabilidad total**.

P(huelga) = 0,7 · 0,05 + 0,3 · 0,40 = 0,035 + 0,12 = **0,155**.

::: {custom-style="Resultado"}
**✅** La probabilidad de huelga en el sector es del 15,5 %.
:::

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

::: {custom-style="Resultado"}
**✅** Aunque el segundo grupo es más pequeño, dos de cada tres accidentes son de personas del segundo grupo, porque su riesgo es el triple.
:::

::: {custom-style="Ojo"}
**⚠️ Sin accidente** es el complementario **dentro de cada grupo**: 1 − 0,03 = 0,97 y 1 − 0,09 = 0,91. No es 1 − 0,054 repartido a ojo.
:::

## Ejercicio 5. Conflictos en los equipos de trabajo

::: {custom-style="Enunciado"}
El 30 % de los equipos tiene problemas de comunicación pero no exceso de carga; el 20 % tiene exceso de carga pero no problemas de comunicación; y el 70 % tiene alguno de los dos problemas. La probabilidad de conflicto es del 50 % con solo comunicación, del 40 % con solo carga, del 80 % con los dos y del 10 % sin ninguno. ¿Probabilidad de conflicto? Dibuja la partición en un Venn.
:::

Sucesos: C = problemas de comunicación; K = exceso de carga.

**Paso 1: los cuatro grupos de la partición** (con el Venn de dos círculos).

- Solo C: 0,30. Solo K: 0,20.
- Los dos: alguno (0,70) − solo C − solo K = 0,70 − 0,30 − 0,20 = **0,20**.
- Ninguno: 1 − 0,70 = **0,30**.

Suman 0,30 + 0,20 + 0,20 + 0,30 = 1 ✔.

**Paso 2: probabilidad total**, con los cuatro grupos:

P(conflicto) = 0,30 · 0,5 + 0,20 · 0,4 + 0,20 · 0,8 + 0,30 · 0,1 = 0,15 + 0,08 + 0,16 + 0,03 = **0,42**.

::: {custom-style="Resultado"}
**✅** El 42 % de los equipos está en conflicto.
:::

## Ejercicio 6. Abogados expertos y novatos

::: {custom-style="Enunciado"}
El 60 % de los casos los lleva un abogado experto, que gana el 90 % de las veces. Los novatos ganan el 50 %. a) Probabilidad de ganar un caso al azar. b) Si se ganó, probabilidad de que lo llevara un experto.
:::

- **a)** Total: 0,6 · 0,9 + 0,4 · 0,5 = 0,54 + 0,20 = **0,74**.
- **b)** Bayes: 0,54 / 0,74 = **0,7297**.

::: {custom-style="Resultado"}
**✅** Se gana el 74 % de los casos. De los casos ganados, el 73 % los llevó un experto.
:::

## Ejercicio 7. La prueba forense

::: {custom-style="Enunciado"}
El 1 % de los acusados es culpable. Una prueba da positivo en el 99 % de los culpables y en el 5 % de los inocentes (falso positivo). Si un acusado da positivo, ¿qué probabilidad hay de que sea culpable?
:::

1. Positivo y culpable: 0,01 · 0,99 = 0,0099.
2. Positivo e inocente: 0,99 · 0,05 = 0,0495.
3. P(positivo) = 0,0099 + 0,0495 = 0,0594.
4. Bayes: P(culpable | positivo) = 0,0099 / 0,0594 = **0,1667**.

::: {custom-style="Mano"}
**✍️ Con 10 000 acusados se ve clarísimo.** 100 culpables: dan positivo 99. 9900 inocentes: dan positivo el 5 %, 495. Positivos en total: 594, y de ellos solo 99 son culpables → 99/594 = **0,1667**.
:::

::: {custom-style="Resultado"}
**✅** Solo 1 de cada 6 positivos es culpable de verdad (16,7 %), aunque la prueba acierte el 99 % con los culpables. Como hay muchísimos más inocentes, sus falsos positivos son mayoría.
:::

## Ejercicio 8. Tres características de la plantilla

::: {custom-style="Enunciado"}
A = formación universitaria (62 %), B = personal fijo (92 %), C = entre 40 y 50 años (11 %). A y B: 60 %. A y C: 6 %. B y C: 11 %. Las tres: 6 %. Probabilidad de: 1) alguna característica; 2) ninguna; 3) exactamente dos; 4) una sola. Resuélvelo con un diagrama de Venn.
:::

Rellenamos de dentro afuera (en %):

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

Aquí **no nos dan el centro** (las tres a la vez). Se saca de la regla de la adición, porque sí sabemos cuántas tienen alguno: 1000 − 970 = 30.

30 = 15 + 17 + 21 − 10 − 9 − 7 + centro → 30 = 27 + centro → **centro = 3**.

Ahora, de dentro afuera:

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

::: {custom-style="Truco"}
**💡 "A lo sumo uno"** = como mucho uno = ninguno o uno. **"Más de uno"** = dos o tres. Son complementarios: suman 1.
:::
