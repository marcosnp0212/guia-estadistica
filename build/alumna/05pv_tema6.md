# Tema 6. Variables aleatorias

::: {.video data-v="t6"}
:::

**De qué trata el tema.** En el Tema 5 se calculaban probabilidades de sucesos («supera la entrevista»). En este tema se trabaja con **números que dependen del azar**: cuántos candidatos aprueban, cuántas reclamaciones llegan en un mes, cuántos minutos tarda una solicitud. Casi todos los ejercicios corresponden a uno de cinco modelos (binomial, hipergeométrico, geométrico, Poisson y normal). El trabajo consiste en reconocer el modelo en el enunciado y aplicar su fórmula.

## 6.1. Qué es una variable aleatoria

**Qué es.** Una variable aleatoria asigna un número a cada resultado de un experimento aleatorio. Se escribe con mayúscula: X, Y, T.

**Ejemplo.** Se lanza un dado 4 veces y X = «número de seises». Hay muchas secuencias posibles (4-5-1-4, 3-6-1-6…), pero X solo puede valer 0, 1, 2, 3 o 4. Con la secuencia 3-6-1-6, X = 2.

**Soporte.** Conjunto de valores que puede tomar la variable. Según cómo sea, la variable es de un tipo u otro:

| Tipo | Valores posibles | Ejemplo |
|:---|:---|:---|
| **Discreta** (soporte finito) | Una lista con final | Candidatos seleccionados de 3: {0, 1, 2, 3} |
| **Discreta** (soporte infinito numerable) | 0, 1, 2, 3… sin tope | Días que dura una huelga: {0, 1, 2, …} |
| **Continua** | Cualquier valor de un intervalo | Horas que dura una negociación |

**Cómo distinguirlas.** Si la variable **se cuenta** (personas, días, reclamaciones), es discreta. Si **se mide** (tiempo, edad, salario), es continua.

**Ejercicio de los apuntes, resuelto.** Ausencias por enfermedad en un mes, empleados que aprueban un curso (de 20), conflictos en un trimestre, despidos en un año y candidatos entrevistados hasta contratar → **discretas**. La del curso tiene soporte {0, 1, …, 20}; las demás, {0, 1, 2, …}; la de los candidatos empieza en 1. Jornada real en horas, tiempo en completar una tarea, edad, duración de una negociación, tiempo de resolución de un conflicto, duración de un contrato temporal y salario → **continuas** (soporte: de 0 en adelante).

### Traducir las palabras a símbolos

Los enunciados de este tema usan expresiones como «al menos», «como mucho» o «más de». Cada una corresponde a un símbolo, y confundirlos cambia el resultado.

| El enunciado dice | Valores incluidos (con el 2) | Se escribe | Se lee |
|:---|:---|:---|:---|
| «al menos 2», «como mínimo 2», «2 o más» | 2, 3, 4… | P(X ≥ 2) | mayor o igual que 2 |
| «más de 2» | 3, 4, 5… (el 2 no se incluye) | P(X > 2) | mayor que 2 |
| «como mucho 2», «como máximo 2», «a lo sumo 2», «hasta 2» | 0, 1 o 2 | P(X ≤ 2) | menor o igual que 2 |
| «menos de 2» | 0 o 1 (el 2 no se incluye) | P(X < 2) | menor que 2 |
| «exactamente 2» | solo el 2 | P(X = 2) | igual a 2 |

**Cómo leer los símbolos.** El símbolo con una raya debajo (≥, ≤) incluye el número; sin raya (>, <), lo excluye. La parte abierta del símbolo queda del lado del valor mayor.

::: {custom-style="Ojo"}
**⚠️ En una variable discreta, «más de 10» equivale a «11 o más»**, porque no hay valores intermedios. Del mismo modo, «menos de 3» equivale a «2 o menos». En las continuas esta distinción no importa (apartado 6.3).
:::

## 6.2. Variables discretas: tabla, media y varianza

**Qué es.** Una variable discreta se describe con una tabla que asigna a cada valor su probabilidad: la **función de masa de probabilidad**. Las probabilidades suman 1.

**Ejemplo.** Una empresa cubre 3 vacantes. X = «número de candidatos que superan el proceso»:

| x | 0 | 1 | 2 | 3 |
|:---|---:|---:|---:|---:|
| P(X = x) | 0,2 | 0,4 | 0,3 | 0,1 |

![Gráfico de barras: cada barra mide la probabilidad de ese valor](img/t6_barras_ej5.svg){width=55%}

- **Al menos dos** (2 o 3): 0,3 + 0,1 = **0,4**.
- **Función de distribución en 2.** F(2) es la probabilidad acumulada hasta el 2: 0,2 + 0,4 + 0,3 = **0,9**. Es el equivalente de la frecuencia relativa acumulada del Tema 1.

**Media.** Se multiplica cada valor por su probabilidad y se suman los productos. Es la media ponderada del Tema 1 con probabilidades en lugar de frecuencias. También se llama **esperanza**, E(X).

$$\mu=E(X)=\sum x_i\,p_i = 0\cdot 0{,}2+1\cdot 0{,}4+2\cdot 0{,}3+3\cdot 0{,}1=\mathbf{1{,}3}$$

**Varianza.** Media de los cuadrados menos el cuadrado de la media:

$$\sum x_i^2\,p_i=0+0{,}4+1{,}2+0{,}9=2{,}5 \qquad \sigma^2=2{,}5-1{,}3^2=2{,}5-1{,}69=\mathbf{0{,}81}$$

La desviación típica es la raíz: σ = √0,81 = **0,9**.

**Pasos para resolver un ejercicio.**

1. Comprobar que las probabilidades suman 1.
2. Añadir a la tabla una fila con x · p y otra con x² · p.
3. Media: suma de la fila x · p.
4. Varianza: suma de la fila x² · p menos la media al cuadrado.

**En Excel.** Valores en A2:A5 y probabilidades en B2:B5. Media: `=SUMAPRODUCTO(A2:A5;B2:B5)` → 1,3. Varianza: `=SUMAPRODUCTO(A2:A5^2;B2:B5)-1,3^2` → 0,81.

## 6.3. Variables continuas: la probabilidad es un área

**Qué es.** Una variable continua no se describe con una tabla, sino con una curva: la **función de densidad**. La probabilidad de un intervalo es el **área bajo la curva** en ese intervalo. El área total vale 1.

**Función de distribución.** F(a) es el área acumulada desde la izquierda hasta a. La probabilidad de un intervalo es la diferencia de dos acumuladas: P(entre a y b) = F(b) − F(a).

**Idea clave.** Un punto no tiene área, así que la probabilidad de un valor exacto es 0. Por eso, en una continua, «menos de 2» y «2 o menos» dan el mismo resultado.

### La uniforme: cuando todo es igual de probable

**Qué es.** Si todos los valores de un intervalo (a, b) son igual de probables, la densidad es un **rectángulo** de altura 1/(b − a), para que el área total sea 1.

**Ejemplo.** El retraso del profesor es uniforme entre 0 y 5 minutos. La altura es 1/5 = 0,2. Probabilidad de que el retraso esté entre 0 y 2 minutos:

![Uniforme entre 0 y 5: la probabilidad es base por altura](img/t6_uniforme.svg){width=60%}

Base por altura: 2 · 0,2 = **0,4**.

**Ejercicio de los apuntes.** Retraso de 4 minutos o menos: 4 · 0,2 = **0,8**. F(3,5) = 3,5 · 0,2 = **0,7**.

**Fórmula.** P(entre c y d) = (d − c)/(b − a): longitud del tramo pedido entre longitud total. En el ejemplo: (2 − 0)/(5 − 0) = 0,4.

## 6.4. Contar grupos: factorial y número combinatorio

**Factorial.** n! («n factorial») es el producto de n por todos los números enteros menores hasta 1: 4! = 4 · 3 · 2 · 1 = 24. Cuenta **de cuántas formas se pueden ordenar** n elementos. Por convenio, 0! = 1.

**Número combinatorio.** $\binom{n}{k}$ («n sobre k») cuenta **cuántos grupos de k elementos** se pueden formar con n, sin importar el orden:

$$\binom{n}{k}=\frac{n!}{k!\,(n-k)!}$$

**Ejemplo.** Grupos de 4 personas con 10 personas:

$$\binom{10}{4}=\frac{10!}{4!\cdot 6!}=\frac{10\cdot 9\cdot 8\cdot 7}{4\cdot 3\cdot 2\cdot 1}=\frac{5040}{24}=\mathbf{210}$$

Formas de ordenar las letras A, B, C, D: 4! = **24**.

**Cálculo a mano.** En 10!/(4! · 6!), el 6! del denominador se simplifica con la parte final de 10!. Quedan 4 factores en el numerador (10 · 9 · 8 · 7) y 4! = 24 en el denominador. En la calculadora científica: tecla **nCr** (10 nCr 4 = 210).

**Valores que conviene recordar.** $\binom{n}{0}=\binom{n}{n}=1$ y $\binom{n}{1}=n$.

**En Excel.** `=COMBINAT(10;4)` → 210. `=FACT(4)` → 24.

## 6.5. Bernoulli y binomial

### Bernoulli: una sola prueba con dos resultados

**Qué es.** Una prueba con dos resultados: **éxito** (vale 1) o **fracaso** (vale 0). La probabilidad de éxito es **p**, y la de fracaso, **q = 1 − p**.

**Ejemplo.** La probabilidad de superar una promoción interna es p = 0,7. Media: μ = p = **0,7**. Varianza: σ² = p · q = 0,7 · 0,3 = **0,21**.

### Binomial: contar éxitos en n pruebas

**Qué es.** La binomial cuenta **cuántos éxitos** hay en **n pruebas independientes** con la misma probabilidad de éxito p. Se escribe X ~ Bi(n, p) («X sigue una binomial de parámetros n y p»).

**Fórmula.**

$$P(X=x)=\binom{n}{x}\,p^x\,(1-p)^{\,n-x} \qquad \mu=n\cdot p \qquad \sigma^2=n\cdot p\cdot(1-p)$$

El combinatorio cuenta en qué pruebas pueden caer los x éxitos; $p^x$ corresponde a los éxitos y $(1-p)^{n-x}$, a los fracasos.

**Ejemplo.** 10 trabajadores se presentan a una promoción y cada uno la supera con p = 0,7. X ~ Bi(10; 0,7).

- Media: 10 · 0,7 = **7**. Varianza: 10 · 0,7 · 0,3 = **2,1**.
- Al menos 8 (8, 9 o 10):
  - P(X = 8) = $\binom{10}{8}$ · 0,7⁸ · 0,3² = 45 · 0,0576 · 0,09 = 0,2335
  - P(X = 9) = $\binom{10}{9}$ · 0,7⁹ · 0,3 = 0,1211
  - P(X = 10) = 0,7¹⁰ = 0,0282
  - Total: **0,383** (en los apuntes, 0,382, por redondear antes de sumar).

**Pasos para resolver un ejercicio.**

1. Comprobar que es binomial: número fijo de pruebas, dos resultados y la misma p en todas.
2. Escribir el modelo: X ~ Bi(n, p).
3. Traducir la pregunta a valores de X (apartado 6.1).
4. Si la pregunta es «al menos uno», calcular 1 − P(X = 0) = 1 − (1 − p)ⁿ. En general, elegir la cuenta con menos términos.

**En Excel.** `=DISTR.BINOM.N(x;n;p;FALSO)` da P(X = x); con VERDADERO da la acumulada hasta x. Al menos 8: `=1-DISTR.BINOM.N(7;10;0,7;VERDADERO)` → 0,3828.

::: {custom-style="Ojo"}
**⚠️ Sin reemplazamiento en un grupo pequeño no es binomial.** Si se eligen personas de un grupo reducido sin devolverlas, la probabilidad cambia en cada elección: el modelo es la hipergeométrica (6.6).
:::

## 6.6. Hipergeométrica: elegir sin devolver

**Qué es.** Cuenta los éxitos en una muestra extraída **sin reemplazamiento** de una población pequeña. Se necesitan tres datos: **N** (tamaño de la población), **n** (tamaño de la muestra) y **D** (elementos de la población con la característica). La proporción es p = D/N.

**Fórmula.**

$$P(X=x)=\frac{\binom{D}{x}\binom{N-D}{n-x}}{\binom{N}{n}}$$

El numerador cuenta las formas de elegir x elementos con la característica y n − x sin ella; el denominador, las formas de elegir n elementos cualesquiera. Es la regla de Laplace aplicada con combinatorios.

Media: μ = n · p. Varianza: σ² = n · p · q · (N − n)/(N − 1). El último factor es menor que 1: sin reemplazamiento hay menos variabilidad que en la binomial.

**Ejemplo.** Una bolsa con 20 bolas: 8 rojas y 12 negras. Se sacan 5 sin devolver. Probabilidad de exactamente 2 rojas:

$$P(X=2)=\frac{\binom{8}{2}\binom{12}{3}}{\binom{20}{5}}=\frac{28\cdot 220}{15\,504}=\mathbf{0{,}397}$$

**Comprobación.** Los números de los combinatorios del numerador deben sumar los del denominador: 8 + 12 = 20 (población) y 2 + 3 = 5 (muestra).

**Aproximación por la binomial.** Si la población **N es al menos 50 y al menos diez veces la muestra** (N ≥ 50 y N ≥ 10 · n), extraer un elemento apenas cambia la proporción y puede usarse Bi(n, p).

**Ejemplo.** Bolsa con 100 bolas, 20 rojas; se sacan 5. Como 100 cumple las dos condiciones, se aproxima por Bi(5; 0,2). Menos de 3 rojas (0, 1 o 2): 0,3277 + 0,4096 + 0,2048 = **0,942**.

**En Excel.** `=DISTR.HIPERGEOM.N(x;n;D;N;FALSO)`. El orden de los argumentos es: éxitos de la muestra, tamaño de la muestra, éxitos de la población, tamaño de la población. Bolas: `=DISTR.HIPERGEOM.N(2;5;8;20;FALSO)` → 0,3973.

## 6.7. Geométrica: fracasos hasta el primer éxito

**Qué es.** Cuenta el número de **fracasos antes del primer éxito**, en pruebas independientes con la misma p. Se escribe X ~ G(p).

**Fórmula.**

$$P(X=x)=q^x\cdot p \qquad \mu=\frac{q}{p} \qquad \sigma^2=\frac{q}{p^2}$$

x fracasos consecutivos (q · q · … · q) seguidos de un éxito (p).

**Ejemplo.** La probabilidad de aprobar el examen de conducir es 0,4. X = «suspensos antes de aprobar».

- Aprobar en el primer intento (0 fracasos): **0,4**.
- En el segundo (1 fracaso): 0,6 · 0,4 = **0,24**.
- En el tercero (2 fracasos): 0,6² · 0,4 = **0,144**.
- Necesitar como mucho 3 intentos: 0,4 + 0,24 + 0,144 = **0,784**.

(En los apuntes este ejemplo remite al «Ejemplo 10», pero los datos son los del Ejemplo 11.)

**Necesitar más de k intentos** equivale a fallar los k primeros: **qᵏ**. Con p = 0,4, más de 3 intentos: 0,6³ = 0,216 (= 1 − 0,784).

**Otro ejemplo.** Probabilidad de que el primer 6 de un dado salga en el cuarto lanzamiento (3 fracasos): (5/6)³ · 1/6 = **0,096**.

**En Excel.** No hace falta una función específica: `=(1-0,4)^3*0,4` → 0,0384.

::: {custom-style="Ojo"}
**⚠️ Número de fracasos = número de intentos − 1.** Aprobar en el cuarto intento son 3 fracasos: q³ · p. Es el error más frecuente con este modelo.
:::

## 6.8. Poisson: sucesos en un intervalo de tiempo

**Qué es.** Cuenta cuántas veces ocurre un suceso en un intervalo fijo (un minuto, una semana, un mes). Su único parámetro es **λ** (lambda), el número medio de sucesos en ese intervalo. Se escribe X ~ Poisson(λ).

**Fórmula.**

$$P(X=x)=e^{-\lambda}\,\frac{\lambda^x}{x!} \qquad \mu=\lambda \qquad \sigma^2=\lambda$$

En la Poisson, la media y la varianza coinciden. El número e vale 2,718…; en la calculadora es la tecla **eˣ**.

**Ejemplo.** Se reciben de media 3 pedidos por minuto. X = «pedidos en un minuto» ~ Poisson(3).

| x | 0 | 1 | 2 | 3 | 4 |
|:---|---:|---:|---:|---:|---:|
| P(X = x) | 0,0498 | 0,1494 | 0,2240 | 0,2240 | 0,1680 |

- Ningún pedido: e⁻³ = **0,0498**.
- Exactamente 2: e⁻³ · 9/2 = **0,2240**.
- 5 o más: 1 − (0,0498 + 0,1494 + 0,2240 + 0,2240 + 0,1680) = 1 − 0,8152 = **0,1848**.

**Cambio de intervalo.** λ es la media en el intervalo de la pregunta. Con 3 pedidos por minuto, en 3 minutos la media es 9: P(Y = 10) = e⁻⁹ · 9¹⁰/10! = **0,1186**.

**En Excel.** `=POISSON.DIST(x;λ;FALSO)` da P(X = x); con VERDADERO, la acumulada. 5 o más: `=1-POISSON.DIST(4;3;VERDADERO)` → 0,1847.

::: {custom-style="Ojo"}
**⚠️ Si cambia el intervalo, cambia λ.** Se multiplica λ por el número de veces que el intervalo original cabe en el nuevo.
:::

## 6.9. ¿Qué modelo uso? La pregunta clave

**Idea clave.** En el examen, la dificultad no está en la cuenta, sino en identificar el modelo.

| Si el enunciado… | Modelo | Datos necesarios |
|:---|:---|:---|
| Da una tabla de valores con sus probabilidades | Discreta general (6.2) | La tabla |
| Habla de un número fijo de pruebas con la misma probabilidad | **Binomial** | n y p |
| Elige n elementos de un grupo pequeño e indica cuántos tienen la característica («de 20, 12 son indefinidos») | **Hipergeométrica** | N, n y D |
| Pregunta en qué intento se consigue algo por primera vez | **Geométrica** | p |
| Da una media por unidad de tiempo («3 al mes») | **Poisson** | λ en el intervalo de la pregunta |
| Habla de una magnitud que se mide, con media y desviación típica | **Normal** (6.10) | μ y σ |
| Todos los valores de un intervalo son igual de probables | **Uniforme** (6.3) | a y b |

**Binomial o hipergeométrica.** Si el enunciado solo da un porcentaje («el 10 % de los empleados…»), es binomial. Si da cantidades de un grupo concreto y se elige sin devolver («de 30 empleados, 18 cumplen…»), es hipergeométrica. Si la población es grande (N ≥ 50 y N ≥ 10 · n), puede usarse la binomial igualmente.

## 6.10. La distribución normal

**Qué es.** El modelo continuo más importante. Tiene forma de **campana simétrica**: la mayoría de los valores están cerca de la media y son menos frecuentes cuanto más se alejan. Se escribe X ~ N(μ, σ), con la media y la **desviación típica**.

- **μ** indica dónde está el centro. Si cambia, la campana se desplaza sin cambiar de forma.
- **σ** indica la anchura. Con más desviación, la campana es más baja y más ancha.

![Tres normales con la misma media y distinta desviación típica](img/t6_tres_sigmas.svg){width=60%}

**Tipificación.** Solo existe una tabla, la de la **normal estándar** Z ~ N(0, 1). Para usarla con cualquier normal se **tipifica**: se resta la media y se divide entre la desviación típica.

$$Z=\frac{X-\mu}{\sigma}$$

Z indica **a cuántas desviaciones típicas** de la media está el valor. Z = 1 es una desviación típica por encima; Z = −2, dos por debajo.

**Ejemplo.** X ~ N(160, 12). Probabilidad de que X esté entre 150 y 170:

$$P(150<X<170)=P\Big(\frac{150-160}{12}<Z<\frac{170-160}{12}\Big)=P(-0{,}83<Z<0{,}83)$$

![Al tipificar, el área no cambia: solo cambia la escala](img/t6_tipificar.svg){width=60%}

::: {custom-style="Ojo"}
**⚠️ Comprobar si el dato es σ o σ².** En estos apuntes, N(160, 12) significa desviación típica 12. Si el enunciado da la varianza, hay que calcular su raíz antes de tipificar.
:::

## 6.11. La tabla de la normal, paso a paso

**Qué da la tabla.** Siempre el **área a la izquierda** de z, es decir, la probabilidad de que Z sea menor o igual que z: P(Z ≤ z). La fila indica el entero y el primer decimal (1,5); la columna, el segundo decimal (0,04). Por ejemplo, P(Z ≤ 1,54) está en la fila 1,5 y la columna 0,04: **0,9382**.

::: {.ztable}
| z | 0,00 | 0,01 | 0,02 | 0,03 | 0,04 | 0,05 | 0,06 | 0,07 | 0,08 | 0,09 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **0,0** | 0,5000 | 0,5040 | 0,5080 | 0,5120 | 0,5160 | 0,5199 | 0,5239 | 0,5279 | 0,5319 | 0,5359 |
| **0,1** | 0,5398 | 0,5438 | 0,5478 | 0,5517 | 0,5557 | 0,5596 | 0,5636 | 0,5675 | 0,5714 | 0,5753 |
| **0,2** | 0,5793 | 0,5832 | 0,5871 | 0,5910 | 0,5948 | 0,5987 | 0,6026 | 0,6064 | 0,6103 | 0,6141 |
| **0,3** | 0,6179 | 0,6217 | 0,6255 | 0,6293 | 0,6331 | 0,6368 | 0,6406 | 0,6443 | 0,6480 | 0,6517 |
| **0,4** | 0,6554 | 0,6591 | 0,6628 | 0,6664 | 0,6700 | 0,6736 | 0,6772 | 0,6808 | 0,6844 | 0,6879 |
| **0,5** | 0,6915 | 0,6950 | 0,6985 | 0,7019 | 0,7054 | 0,7088 | 0,7123 | 0,7157 | 0,7190 | 0,7224 |
| **0,6** | 0,7257 | 0,7291 | 0,7324 | 0,7357 | 0,7389 | 0,7422 | 0,7454 | 0,7486 | 0,7517 | 0,7549 |
| **0,7** | 0,7580 | 0,7611 | 0,7642 | 0,7673 | 0,7704 | 0,7734 | 0,7764 | 0,7794 | 0,7823 | 0,7852 |
| **0,8** | 0,7881 | 0,7910 | 0,7939 | 0,7967 | 0,7995 | 0,8023 | 0,8051 | 0,8078 | 0,8106 | 0,8133 |
| **0,9** | 0,8159 | 0,8186 | 0,8212 | 0,8238 | 0,8264 | 0,8289 | 0,8315 | 0,8340 | 0,8365 | 0,8389 |
| **1,0** | 0,8413 | 0,8438 | 0,8461 | 0,8485 | 0,8508 | 0,8531 | 0,8554 | 0,8577 | 0,8599 | 0,8621 |
| **1,1** | 0,8643 | 0,8665 | 0,8686 | 0,8708 | 0,8729 | 0,8749 | 0,8770 | 0,8790 | 0,8810 | 0,8830 |
| **1,2** | 0,8849 | 0,8869 | 0,8888 | 0,8907 | 0,8925 | 0,8944 | 0,8962 | 0,8980 | 0,8997 | 0,9015 |
| **1,3** | 0,9032 | 0,9049 | 0,9066 | 0,9082 | 0,9099 | 0,9115 | 0,9131 | 0,9147 | 0,9162 | 0,9177 |
| **1,4** | 0,9192 | 0,9207 | 0,9222 | 0,9236 | 0,9251 | 0,9265 | 0,9279 | 0,9292 | 0,9306 | 0,9319 |
| **1,5** | 0,9332 | 0,9345 | 0,9357 | 0,9370 | 0,9382 | 0,9394 | 0,9406 | 0,9418 | 0,9429 | 0,9441 |
| **1,6** | 0,9452 | 0,9463 | 0,9474 | 0,9484 | 0,9495 | 0,9505 | 0,9515 | 0,9525 | 0,9535 | 0,9545 |
| **1,7** | 0,9554 | 0,9564 | 0,9573 | 0,9582 | 0,9591 | 0,9599 | 0,9608 | 0,9616 | 0,9625 | 0,9633 |
| **1,8** | 0,9641 | 0,9649 | 0,9656 | 0,9664 | 0,9671 | 0,9678 | 0,9686 | 0,9693 | 0,9699 | 0,9706 |
| **1,9** | 0,9713 | 0,9719 | 0,9726 | 0,9732 | 0,9738 | 0,9744 | 0,9750 | 0,9756 | 0,9761 | 0,9767 |
| **2,0** | 0,9772 | 0,9778 | 0,9783 | 0,9788 | 0,9793 | 0,9798 | 0,9803 | 0,9808 | 0,9812 | 0,9817 |
| **2,1** | 0,9821 | 0,9826 | 0,9830 | 0,9834 | 0,9838 | 0,9842 | 0,9846 | 0,9850 | 0,9854 | 0,9857 |
| **2,2** | 0,9861 | 0,9864 | 0,9868 | 0,9871 | 0,9875 | 0,9878 | 0,9881 | 0,9884 | 0,9887 | 0,9890 |
| **2,3** | 0,9893 | 0,9896 | 0,9898 | 0,9901 | 0,9904 | 0,9906 | 0,9909 | 0,9911 | 0,9913 | 0,9916 |
| **2,4** | 0,9918 | 0,9920 | 0,9922 | 0,9925 | 0,9927 | 0,9929 | 0,9931 | 0,9932 | 0,9934 | 0,9936 |
| **2,5** | 0,9938 | 0,9940 | 0,9941 | 0,9943 | 0,9945 | 0,9946 | 0,9948 | 0,9949 | 0,9951 | 0,9952 |
| **2,6** | 0,9953 | 0,9955 | 0,9956 | 0,9957 | 0,9959 | 0,9960 | 0,9961 | 0,9962 | 0,9963 | 0,9964 |
| **2,7** | 0,9965 | 0,9966 | 0,9967 | 0,9968 | 0,9969 | 0,9970 | 0,9971 | 0,9972 | 0,9973 | 0,9974 |
| **2,8** | 0,9974 | 0,9975 | 0,9976 | 0,9977 | 0,9977 | 0,9978 | 0,9979 | 0,9979 | 0,9980 | 0,9981 |
| **2,9** | 0,9981 | 0,9982 | 0,9982 | 0,9983 | 0,9984 | 0,9984 | 0,9985 | 0,9985 | 0,9986 | 0,9986 |
| **3,0** | 0,9987 | 0,9987 | 0,9987 | 0,9988 | 0,9988 | 0,9989 | 0,9989 | 0,9989 | 0,9990 | 0,9990 |
:::

Con la tabla se resuelven todos los casos usando dos propiedades: el área total es 1 y la campana es simétrica respecto al 0.

### Caso 1. Área a la izquierda de un z positivo

Lectura directa. Área a la izquierda de 1,5: **0,9332**. Área a la izquierda de 0: **0,5**.

![Área a la izquierda: lectura directa](img/t6_z_izq.svg){width=50%}

### Caso 2. Área a la derecha

Uno menos la tabla. Área a la derecha de 1,5: 1 − 0,9332 = **0,0668**.

![Área a la derecha: complementario](img/t6_z_der.svg){width=50%}

### Caso 3. z negativo

La tabla no incluye negativos. Por simetría, el área a la izquierda de −1,6 es igual al área a la derecha de 1,6: 1 − 0,9452 = **0,0548**.

![Las dos colas son iguales](img/t6_z_neg.svg){width=50%}

### Caso 4. Área entre dos valores

Diferencia de áreas acumuladas. Entre −1,3 y 0,2: 0,5793 − (1 − 0,9032) = 0,5793 − 0,0968 = **0,4825**.

![Entre dos valores: área acumulada mayor menos la menor](img/t6_z_entre.svg){width=50%}

### Caso 5. Valor a partir de una probabilidad

Se busca la probabilidad **dentro** de la tabla y se lee el z correspondiente en los márgenes.

- z que deja a su izquierda el 74,22 %: 0,7422 está en la fila 0,6 y la columna 0,05 → **z = 0,65**.
- Valor a tal que el área entre 0 y a sea 0,2881: como la tabla da áreas desde la izquierda, se suma la mitad izquierda: 0,5 + 0,2881 = 0,7881 → **a = 0,80**.

Si la probabilidad no aparece exacta, se toma la más próxima. Tres valores muy frecuentes:

| Área a la izquierda | z |
|:---|---:|
| 0,90 | 1,28 |
| 0,95 | **1,645** (punto medio entre 0,9495 y 0,9505) |
| 0,99 | 2,33 |

Para colas izquierdas se usa el mismo valor con signo negativo: el 5 % inferior empieza en z = −1,645.

Para volver a la escala de X se **destipifica**: **x = μ + z · σ**.

### Normales distintas de la estándar

**Ejemplo.** X ~ N(3, 1).

- X hasta 5: z = (5 − 3)/1 = 2 → área a la izquierda de 2: **0,9772**.
- X entre 4 y 5: z entre 1 y 2 → 0,9772 − 0,8413 = **0,1359**.

(En los apuntes aparece 0,9722 para z = 2; el valor de la tabla es 0,9772. El segundo resultado de los apuntes ya usa el valor correcto.)

### Regla del 95,45 % y del 99,73 %

En cualquier normal:

- Entre μ − 2σ y μ + 2σ está el **95,45 %** de los datos.
- Entre μ − 3σ y μ + 3σ está el **99,73 %**.

![Regla de las dos y tres desviaciones típicas](img/t6_regla.svg){width=65%}

Si las alturas son N(160, 12), el 95,45 % mide entre 136 y 184 cm.

**Pasos para resolver un ejercicio.**

1. Tipificar cada valor: z = (x − μ)/σ, redondeado a dos decimales.
2. Dibujar la campana y sombrear el área pedida.
3. Elegir el caso (izquierda, derecha, negativo, entre dos) y leer la tabla.
4. Si se pide un valor, buscar la probabilidad en la tabla y destipificar.

**En Excel.** Área a la izquierda de x: `=DISTR.NORM.N(x;μ;σ;VERDADERO)`; por ejemplo, `=DISTR.NORM.N(5;3;1;VERDADERO)` → 0,9772. Con la estándar: `=DISTR.NORM.ESTAND.N(z;VERDADERO)`. Valor a partir de una probabilidad: `=INV.NORM(prob;μ;σ)` o `=INV.NORM.ESTAND(prob)`; por ejemplo, `=INV.NORM.ESTAND(0,95)` → 1,645. Excel no redondea z, así que puede diferir de la tabla en la tercera o cuarta cifra decimal.

## 6.12. Otras distribuciones que verás en el Tema 7

En el Tema 7 aparecen tres distribuciones más. Por ahora basta con reconocerlas:

| Distribución | Forma | Uso |
|:---|:---|:---|
| **t de Student** | Como la normal estándar, con colas más gruesas | Intervalos para la media con muestras pequeñas |
| **Chi-cuadrado (χ²)** | Asimétrica, solo valores positivos | Contrastes sobre la varianza |
| **F de Fisher-Snedecor** | Asimétrica, con dos grados de libertad | Comparar varianzas y ANOVA |

Los **grados de libertad** son el parámetro que determina la forma de estas curvas.

## 6.13. Teorema central del límite y aproximaciones a la normal

**Qué dice el teorema.** Si se extraen muestras **grandes** de cualquier población, la **media muestral** sigue aproximadamente una normal, con media μ y desviación típica σ/√n, sea cual sea la forma de la población original.

**Consecuencia: aproximaciones.** Con valores grandes, la binomial y la Poisson se pueden aproximar por una normal con su misma media y su misma desviación típica:

| Modelo | Condición | Se aproxima por |
|:---|:---|:---|
| Binomial Bi(n, p) | n mayor que 30 | N(n · p, √(n · p · q)) |
| Poisson(λ) | λ mayor que 10 | N(λ, √λ) |

**Ejemplo (binomial).** X ~ Bi(50; 0,6). Probabilidad de más de 40. Media: 50 · 0,6 = 30. Desviación típica: √(50 · 0,6 · 0,4) = √12 = 3,46.

$$P(X>40)\approx P\Big(Z>\frac{40-30}{3{,}46}\Big)=P(Z>2{,}89)=1-0{,}9981=\mathbf{0{,}002}$$

(Los apuntes redondean z a 2,88 y obtienen el mismo resultado.)

**Ejemplo (Poisson).** 3 pedidos por minuto. Probabilidad de más de 200 en una hora: λ = 3 · 60 = 180 → N(180; √180) = N(180; 13,42).

$$P(X>200)\approx P\Big(Z>\frac{200-180}{13{,}42}\Big)=P(Z>1{,}49)=1-0{,}9319=\mathbf{0{,}0681}$$

**Pasos para resolver un ejercicio.**

1. Comprobar la condición (n mayor que 30 o λ mayor que 10).
2. Calcular la media y la desviación típica del modelo original.
3. Tipificar con ellas y usar la tabla. En este curso no se aplica la corrección de continuidad.

## ✔ Comprueba que sabes hacer (Tema 6)

- Clasificar una variable como discreta o continua y escribir su soporte.
- Traducir «al menos», «como mucho», «más de» y «menos de» sin errores en el valor límite.
- Con una tabla de probabilidades: calcular una probabilidad, la función de distribución, la media y la varianza.
- Calcular probabilidades en una uniforme como base por altura.
- Calcular un número combinatorio a mano y con la tecla nCr.
- Identificar el modelo (binomial, hipergeométrica, geométrica o Poisson) y aplicar su fórmula, su media y su varianza.
- Tipificar, usar la tabla de la normal en los cinco casos y destipificar.
- Aproximar una binomial o una Poisson por la normal cuando corresponde.

# Boletín del Tema 6, resuelto

**Cómo usar este boletín.** En todos los ejercicios el primer paso es el mismo: **escribir qué cuenta la variable** ("X = número de empleados que...") y **decir qué modelo sigue**, con sus números: Bi(10; 0,6), Poisson(3), N(20, 5). Conviene intentar cada ejercicio en papel antes de leer la solución.

## Ejercicio 1. Cursos de formación

::: {custom-style="Enunciado"}
X = número de cursos de formación que hace un trabajador en un año: P(X = 0) = 0,2; P(X = 1) = 0,5; P(X = 2) = 0,3. a) Representa el gráfico de barras. b) Probabilidad de hacer como mínimo un curso. c) Media, varianza y desviación típica.
:::

Es una **discreta con tabla** (6.2).

a) Tres barras, en 0, 1 y 2, de alturas 0,2, 0,5 y 0,3. La más alta, la del 1.

b) "Como mínimo uno" = 1 o 2: P(X = 1) + P(X = 2) = 0,5 + 0,3 = **0,8**. (O al revés: 1 − P(X = 0) = 1 − 0,2.)

c) Media: 0 · 0,2 + 1 · 0,5 + 2 · 0,3 = **1,1** cursos. Media de los cuadrados: 0 + 1 · 0,5 + 4 · 0,3 = 1,7. Varianza: 1,7 − 1,1² = 1,7 − 1,21 = **0,49**. Desviación típica: √0,49 = **0,7** cursos.

**Resultado.** El 80 % de los trabajadores hace al menos un curso al año. De media hacen 1,1 cursos, con una desviación típica de 0,7.

## Ejercicio 2. Contratos indefinidos

::: {custom-style="Enunciado"}
La probabilidad de que un trabajador tenga contrato indefinido es del 60 %. De una población de 200 trabajadores se eligen 10 al azar. a) Probabilidad de que exactamente 7 tengan contrato indefinido. ¿Y de que menos de 2 lo tengan? b) Media y desviación típica. c) Probabilidad de que menos de 2 **no** tengan contrato indefinido.
:::

Se eligen 10 de 200 sin devolver: en rigor es hipergeométrica. Como N = 200 es al menos 50 y al menos 10 · 10 = 100, se puede aproximar por la **binomial**. X = "número de indefinidos entre los 10" ~ Bi(10; 0,6).

a) P(X = 7) = $\binom{10}{7}$ · 0,6⁷ · 0,4³ = 120 · 0,0280 · 0,064 = **0,2150**.

"Menos de 2" = 0 o 1: P(X = 0) = 0,4¹⁰ = 0,0001 y P(X = 1) = 10 · 0,6 · 0,4⁹ = 0,0016. Total: **0,0017**.

b) Media: 10 · 0,6 = **6**. Desviación típica: √(10 · 0,6 · 0,4) = √2,4 = **1,549**.

c) La variable pasa a contar los que **no** tienen contrato indefinido: Y ~ Bi(10; 0,4). "Menos de 2" = 0 o 1: 0,6¹⁰ + 10 · 0,4 · 0,6⁹ = 0,0060 + 0,0403 = **0,0464**. (Equivale a que 9 o 10 tengan contrato indefinido.)

**Resultado.** P(7 indefinidos) = 0,215; P(menos de 2) = 0,0017; media 6 y desviación típica 1,55; P(menos de 2 sin indefinido) = 0,046.

**Nota.** Con la hipergeométrica exacta, H(200, 10, 0,6), P(X = 7) = 0,2177. La diferencia es pequeña, lo que justifica la aproximación.

## Ejercicio 3. Reclamaciones laborales

::: {custom-style="Enunciado"}
El 10 % de los empleados de un sector presenta alguna reclamación al año. En una empresa de 20 empleados: a) probabilidad de que exactamente 3 presenten reclamación; b) probabilidad de que no haya ninguna.
:::

El enunciado da un porcentaje y un número fijo de pruebas: **binomial**, X ~ Bi(20; 0,1).

a) P(X = 3) = $\binom{20}{3}$ · 0,1³ · 0,9¹⁷ = 1140 · 0,001 · 0,1668 = **0,1901**.

b) P(X = 0) = 0,9²⁰ = **0,1216**.

**Resultado.** Hay un 19 % de probabilidad de que reclamen exactamente 3 y un 12,2 % de que no reclame nadie.

## Ejercicio 4. Nóminas con retraso

::: {custom-style="Enunciado"}
La probabilidad de que una nómina se procese con retraso es del 5 %. Se gestionan 40 nóminas. ¿Probabilidad de que al menos 2 se retrasen? Media y varianza.
:::

X = "nóminas con retraso" ~ Bi(40; 0,05). «Al menos 2» se calcula por el complementario: 1 − P(0) − P(1).

- P(X = 0) = 0,95⁴⁰ = 0,1285
- P(X = 1) = 40 · 0,05 · 0,95³⁹ = 0,2706

P(al menos 2) = 1 − 0,1285 − 0,2706 = **0,6009**. Media: 40 · 0,05 = **2**. Varianza: 40 · 0,05 · 0,95 = **1,9**.

**Resultado.** Hay un 60 % de probabilidad de que al menos 2 de las 40 nóminas se retrasen. De media se retrasan 2.

**En Excel.** `=1-DISTR.BINOM.N(1;40;0,05;VERDADERO)` → 0,6009.

## Ejercicio 5. Accidentes en una fábrica

::: {custom-style="Enunciado"}
Cada trabajador tiene una probabilidad del 2 % de sufrir un accidente en un mes. La fábrica tiene 50 trabajadores. ¿Probabilidad de que no haya ningún accidente en un mes?
:::

X ~ Bi(50; 0,02). Ninguno = todos sin accidente: P(X = 0) = 0,98⁵⁰ = **0,3642**.

**Resultado.** Solo hay un 36,4 % de probabilidad de pasar un mes sin ningún accidente.

## Ejercicio 6. Binomial o hipergeométrica

::: {custom-style="Enunciado"}
¿Cuál es la diferencia entre la binomial y la hipergeométrica? ¿A qué tipo de muestreo va asociada cada una? ¿Cuándo se puede aproximar la hipergeométrica por la binomial?
:::

Las dos cuentan **éxitos en una muestra de tamaño n**. La diferencia está en cómo se elige:

- **Binomial:** muestreo **con reemplazamiento** (o pruebas independientes). La probabilidad de éxito, p, es **la misma** en cada prueba.
- **Hipergeométrica:** muestreo **sin reemplazamiento** de una población finita. Cada extracción **cambia** la proporción de los que quedan.

Se puede aproximar la hipergeométrica por la binomial cuando la población es grande: **N de al menos 50 y al menos 10 veces n**. En ese caso, extraer un elemento apenas cambia la proporción.

## Ejercicio 7. Proyecto especial

::: {custom-style="Enunciado"}
En una empresa hay 20 empleados: 12 con contrato indefinido y 8 temporales. Se eligen 5 al azar sin reemplazamiento. ¿Probabilidad de que exactamente 3 sean indefinidos?
:::

Grupo pequeño, elección sin reemplazamiento y cantidades conocidas: **hipergeométrica**, con N = 20, n = 5, D = 12.

$$P(X=3)=\frac{\binom{12}{3}\binom{8}{2}}{\binom{20}{5}}=\frac{220\cdot 28}{15\,504}=\frac{6160}{15\,504}=\mathbf{0{,}3973}$$

Comprobación: 12 + 8 = 20 y 3 + 2 = 5. ✔

**Resultado.** Hay un 39,7 % de probabilidad de que 3 de los 5 elegidos sean indefinidos.

## Ejercicio 8. Inspección de seguridad

::: {custom-style="Enunciado"}
15 trabajadores han hecho un curso de seguridad y 10 no. Una inspección elige al azar 6. ¿Probabilidad de que exactamente 4 hayan hecho el curso?
:::

Hipergeométrica: N = 25, n = 6, D = 15.

$$P(X=4)=\frac{\binom{15}{4}\binom{10}{2}}{\binom{25}{6}}=\frac{1365\cdot 45}{177\,100}=\frac{61\,425}{177\,100}=\mathbf{0{,}3468}$$

**Resultado.** Hay un 34,7 % de probabilidad de que 4 de los 6 inspeccionados hayan hecho el curso.

## Ejercicio 9. Programa de incentivos

::: {custom-style="Enunciado"}
En un departamento de 30 empleados, 18 cumplen los objetivos y 12 no. Se elige al azar un equipo de 7. ¿Probabilidad de que al menos 6 cumplan los objetivos?
:::

Hipergeométrica: N = 30, n = 7, D = 18. "Al menos 6" = 6 o 7.

- P(X = 6) = $\binom{18}{6}\binom{12}{1}$ / $\binom{30}{7}$ = 18 564 · 12 / 2 035 800 = 0,1094
- P(X = 7) = $\binom{18}{7}\binom{12}{0}$ / $\binom{30}{7}$ = 31 824 / 2 035 800 = 0,0156

P(6 o 7) = 0,1094 + 0,0156 = **0,1251**.

**Resultado.** Hay un 12,5 % de probabilidad de que al menos 6 de los 7 cumplan los objetivos.

**En Excel.** `=DISTR.HIPERGEOM.N(6;7;18;30;FALSO)+DISTR.HIPERGEOM.N(7;7;18;30;FALSO)` → 0,1251.

## Ejercicio 10. Reclamaciones por mes

::: {custom-style="Enunciado"}
De media se reciben 3 reclamaciones al mes. a) Probabilidad de recibir exactamente 5 en un mes. b) Probabilidad de recibir exactamente 10 en dos meses.
:::

El enunciado da una media por unidad de tiempo: **Poisson**.

a) X ~ Poisson(3): P(X = 5) = e⁻³ · 3⁵/5! = 0,0498 · 243/120 = **0,1008**.

b) En **dos** meses la media es 6: Y ~ Poisson(6). P(Y = 10) = e⁻⁶ · 6¹⁰/10! = **0,0413**.

**Resultado.** P(5 en un mes) = 0,10; P(10 en dos meses) = 0,041.

## Ejercicio 11. Accidentes por semana

::: {custom-style="Enunciado"}
En una fábrica hay de media 2 accidentes por semana. a) Probabilidad de ninguno en una semana. b) De más de uno en una semana. c) De ninguno en un mes.
:::

X ~ Poisson(2).

a) P(X = 0) = e⁻² = **0,1353**.

b) "Más de uno" = 2 o más = 1 − P(0) − P(1) = 1 − 0,1353 − 0,2707 = **0,5940**.

c) Un mes son **4 semanas** → λ = 2 · 4 = 8. P(ninguno) = e⁻⁸ = **0,0003**.

**Resultado.** Una semana sin accidentes tiene un 13,5 % de probabilidad; un mes entero sin accidentes, un 0,03 %.

## Ejercicio 12. Examen de certificación

::: {custom-style="Enunciado"}
La probabilidad de aprobar un examen interno en un intento es 0,7. ¿Probabilidad de aprobar en el segundo intento? ¿Y en el cuarto?
:::

La pregunta es en qué intento se aprueba: **geométrica**, con p = 0,7 y q = 0,3. Número de fracasos = intentos − 1.

- Segundo intento = 1 fracaso: 0,3 · 0,7 = **0,21**.
- Cuarto intento = 3 fracasos: 0,3³ · 0,7 = **0,0189**.

**Resultado.** Aprobar a la segunda: 21 %. A la cuarta: 1,9 %.

## Ejercicio 13. Examen de conducir

::: {custom-style="Enunciado"}
La probabilidad de aprobar el examen de conducir en un intento es 0,6. Probabilidad de aprobar en el primer, segundo, tercero, cuarto y quinto intento, y de necesitar más de seis intentos. Representa la distribución.
:::

Geométrica con p = 0,6 y q = 0,4. Cada intento más multiplica por 0,4:

| Intento | 1.º | 2.º | 3.º | 4.º | 5.º |
|:---|---:|---:|---:|---:|---:|
| Fracasos antes | 0 | 1 | 2 | 3 | 4 |
| Probabilidad | 0,6 | 0,24 | 0,096 | **0,0384** | 0,0154 |

**Más de seis intentos** = suspender los seis primeros: 0,4⁶ = **0,0041**.

La gráfica es un diagrama de barras **decreciente**: la barra más alta corresponde al primer intento y cada una es el 40 % de la anterior.

**Resultado.** Aprobar en el cuarto intento: 3,84 %. Necesitar más de seis: 0,41 %.

## Ejercicio 14. Tiempo de las solicitudes

::: {custom-style="Enunciado"}
El tiempo (en minutos) que tarda RRHH en procesar una solicitud es normal con μ = 20 y σ = 5. a) Probabilidad de menos de 15 minutos. b) De entre 18 y 25. c) Tiempo mínimo para estar en el 5 % de solicitudes que más tardan.
:::

X ~ N(20, 5).

a) Menos de 15 minutos: z = (15 − 20)/5 = −1. Área a la izquierda de −1 = 1 − 0,8413 = **0,1587**.

b) Entre 18 y 25 minutos: z entre −0,4 y 1 → 0,8413 − (1 − 0,6554) = 0,8413 − 0,3446 = **0,4967**.

c) El 5 % que **más** tarda está a la derecha. El z que deja el 95 % a la izquierda es **1,645**. Destipificando: x = 20 + 1,645 · 5 = **28,2** minutos.

**Resultado.** El 15,9 % se procesa en menos de 15 minutos y el 49,7 % tarda entre 18 y 25. Una solicitud que tarda 28,2 minutos o más está entre el 5 % más lento.

## Ejercicio 15. Prueba de selección

::: {custom-style="Enunciado"}
Las puntuaciones de una prueba de selección son normales con media 8,50 y desviación típica 1,25. a) Porcentaje con al menos 10 puntos. b) Puntuación que solo supera al 5 % más bajo. c) Entre qué puntuaciones está el 70 % central.
:::

X ~ N(8,5; 1,25).

a) 10 puntos o más: z = (10 − 8,5)/1,25 = 1,2. Área a la derecha de 1,2 = 1 − 0,8849 = **0,1151** → el **11,51 %**.

b) El 5 % más bajo está a la izquierda: z = −1,645. x = 8,5 − 1,645 · 1,25 = **6,44** puntos.

c) Si el 70 % está en el centro, quedan 15 % a cada lado. El valor superior deja el 85 % a su izquierda: en la tabla, lo más cercano a 0,85 es 0,8508 → z = 1,04. Entonces 8,5 ± 1,04 · 1,25 = 8,5 ± 1,3 → entre **7,2 y 9,8** puntos.

**Resultado.** El 11,5 % saca 10 o más. Solo el 5 % saca menos de 6,44. El 70 % central está entre 7,2 y 9,8.

**En Excel.** a) `=1-DISTR.NORM.N(10;8,5;1,25;VERDADERO)` → 0,1151. b) `=INV.NORM(0,05;8,5;1,25)` → 6,44. c) `=INV.NORM(0,15;8,5;1,25)` y `=INV.NORM(0,85;8,5;1,25)` → 7,20 y 9,80.

## Ejercicio 16. Horas trabajadas

::: {custom-style="Enunciado"}
Las horas semanales en un área administrativa son normales con media 40 y desviación típica 5. a) Porcentaje que trabaja al menos 45 horas. b) Horas que hay que trabajar para que solo el 10 % trabaje menos. c) Entre qué horas está el 60 % central.
:::

X ~ N(40, 5).

a) 45 horas o más: z = (45 − 40)/5 = 1. Área a la derecha de 1 = 1 − 0,8413 = **0,1587** → el **15,87 %**.

b) El 10 % más bajo: el z que deja el 90 % a la izquierda es 1,28; a la izquierda, −1,28. x = 40 − 1,28 · 5 = **33,6** horas.

c) 60 % central → 20 % a cada lado → se busca 0,80 en la tabla: z = 0,84. 40 ± 0,84 · 5 = 40 ± 4,2 → entre **35,8 y 44,2** horas.

**Resultado.** El 15,9 % trabaja 45 horas o más; el 10 % trabaja menos de 33,6 horas; el 60 % central, entre 35,8 y 44,2.

## Ejercicio 17. El tirador de triples

::: {custom-style="Enunciado"}
Un jugador acierta el 80 % de sus triples. ¿Probabilidad de que en un partido meta su primer triple al quinto intento? ¿Y al segundo?
:::

Geométrica con p = 0,8 y q = 0,2.

- Quinto intento = 4 fallos y un acierto: 0,2⁴ · 0,8 = **0,0013**.
- Segundo intento = 1 fallo y un acierto: 0,2 · 0,8 = **0,16**.

**Resultado.** Que el primer acierto llegue en el quinto intento es muy improbable (0,13 %). Al segundo: 16 %.

## Ejercicio 18. Grupos de 4

::: {custom-style="Enunciado"}
Con 10 personas, ¿cuántos grupos de 4 se pueden formar?
:::

$$\binom{10}{4}=\frac{10\cdot 9\cdot 8\cdot 7}{4\cdot 3\cdot 2\cdot 1}=\mathbf{210}$$

## Ejercicio 19. Existencias en el almacén

::: {custom-style="Enunciado"}
La demanda semanal de un artículo es normal con media 100 y desviación típica 20. ¿Qué existencias hay que tener al principio de la semana para cubrir la demanda con una probabilidad del 95 %? ¿Y del 99 %?
:::

Hay que tener una cantidad x que la demanda **no supere** con probabilidad 0,95: el área a la izquierda de x tiene que ser 0,95.

- 95 %: z = 1,645 → x = 100 + 1,645 · 20 = 132,9 → **133** unidades.
- 99 %: z = 2,33 → x = 100 + 2,33 · 20 = 146,6 → **147** unidades.

**Resultado.** Con 133 unidades se cubre la demanda el 95 % de las semanas; con 147, el 99 %.

**Redondeo hacia arriba.** Las unidades son enteras: con 132 no se alcanza el 95 %.

## Ejercicio 20. Votos del candidato A

::: {custom-style="Enunciado"}
El 40 % de los votantes prefiere al candidato A. En una población de 1600 votantes, ¿probabilidad de que A obtenga una proporción de votos de 0,4 como máximo?
:::

X = votos de A ~ Bi(1600; 0,4). Una proporción de 0,4 como máximo son, como mucho, 0,4 · 1600 = 640 votos. Como n es mucho mayor que 30, se aproxima por la normal:

- Media: 1600 · 0,4 = 640.
- Desviación típica: √(1600 · 0,4 · 0,6) = √384 = 19,6.

Como mucho 640 votos: z = (640 − 640)/19,6 = 0 → área a la izquierda de 0 = **0,5**.

**Resultado.** La probabilidad es 0,5: 640 es justo la media, y la normal deja la mitad a cada lado.

## Ejercicio 21. Huelgas en una fábrica

::: {custom-style="Enunciado"}
El número de huelgas al año sigue una Poisson de media 0,6. a) Probabilidad de al menos una huelga en un año. b) Probabilidad de al menos una huelga **cada año** durante 10 años. c) Probabilidad de que en la mitad de los años haya al menos una huelga.
:::

X ~ Poisson(0,6).

a) Al menos una huelga: 1 − P(X = 0) = 1 − e⁻⁰'⁶ = 1 − 0,5488 = **0,4512**.

b) Los años son independientes, así que se multiplica la probabilidad diez veces: 0,4512¹⁰ = **0,00035**.

c) Cada año es una prueba de Bernoulli con éxito "hay huelga" (p = 0,4512). Y = "años con huelga, de 10" ~ Bi(10; 0,4512). "La mitad" = 5:

P(Y = 5) = $\binom{10}{5}$ · 0,4512⁵ · 0,5488⁵ = 252 · 0,0187 · 0,0497 = **0,2346**.

**Resultado.** Un año con alguna huelga: 45 %. Huelga los diez años: muy improbable (0,035 %). Exactamente cinco años de diez: 23,5 %.

**Dos modelos combinados.** La Poisson da la probabilidad de cada año, que después se usa como p de una binomial que cuenta los años.

## Ejercicio 22. Cotización en bolsa (uniforme)

::: {custom-style="Enunciado"}
La cotización de cierre de unas acciones es uniforme entre 12 y 15 euros. a) Probabilidad de que sea mayor que 13,82. b) De que esté entre 12,92 y 14,42.
:::

Uniforme en (12, 15): la anchura total es 3. Se divide la longitud del tramo pedido entre 3.

a) Más de 13,82 €: (15 − 13,82)/3 = 1,18/3 = **0,3933**.

b) Entre 12,92 y 14,42 €: (14,42 − 12,92)/3 = 1,5/3 = **0,5**.

**Resultado.** Un 39,3 % de los días cierra por encima de 13,82 €; la mitad de los días, entre 12,92 y 14,42 €.

## Ejercicio 23. Contestar un test al azar

::: {custom-style="Enunciado"}
Un test de 10 preguntas con 4 opciones cada una. Alguien contesta al azar. a) Probabilidad de acertar una pregunta concreta. b) De no acertar ninguna. c) De acertar alguna. d) De acertar al menos la mitad.
:::

a) Una de cuatro: **0,25**.

X = "aciertos" ~ Bi(10; 0,25).

b) P(X = 0) = 0,75¹⁰ = **0,0563**.

c) "Alguna" = al menos una = 1 − 0,0563 = **0,9437**.

d) "Al menos la mitad" = 5 o más: P(X = 5) + … + P(X = 10) = 0,0584 + 0,0162 + 0,0031 + 0,0004 + 0,0000 + 0,0000 = **0,0781**.

**Resultado.** Contestando al azar, solo hay un 7,8 % de probabilidad de acertar 5 o más de 10.

**En Excel.** d) `=1-DISTR.BINOM.N(4;10;0,25;VERDADERO)` → 0,0781.

## Ejercicio 24. Graduarse en la universidad

::: {custom-style="Enunciado"}
La probabilidad de que un estudiante que entra en la universidad se gradúe es 0,6. Entre 5 alumnos elegidos al azar, probabilidad de que: a) ninguno se gradúe; b) al menos uno se gradúe; c) todos se gradúen.
:::

X ~ Bi(5; 0,6).

a) P(X = 0) = 0,4⁵ = **0,0102**.

b) Al menos uno: 1 − 0,0102 = **0,9898**.

c) P(X = 5) = 0,6⁵ = **0,0778**.

**Resultado.** Que no se gradúe ninguno: 1 %. Que se gradúe alguno: 99 %. Que se gradúen los cinco: 7,8 %.

## Ejercicio 25. El inversor

::: {custom-style="Enunciado"}
El índice diario de unas acciones es normal con media 500 y desviación típica 25. Un inversor invierte si el índice está entre 525 y 575. a) Probabilidad de que un día invierta. b) Probabilidad de que, en 200 días, invierta como mucho 31 días.
:::

a) X ~ N(500, 25). Entre 525 y 575: z entre 1 y 3 → 0,9987 − 0,8413 = **0,1574**.

b) Cada día es una prueba con p = 0,1574. Y = "días que invierte, de 200" ~ Bi(200; 0,1574). Como n = 200 es mayor que 30, se aproxima por la normal:

- Media: 200 · 0,1574 = 31,48.
- Desviación típica: √(200 · 0,1574 · 0,8426) = √26,52 = 5,15.

Como mucho 31 días: z = (31 − 31,48)/5,15 = −0,09 → área a la izquierda de −0,09 = 1 − 0,5359 = **0,4641**.

**Resultado.** Un día cualquiera invierte con probabilidad 0,157. En 200 días, invierte 31 días o menos con probabilidad 0,46 (con la aproximación normal).

**Nota.** Con Excel, sin aproximar (`=DISTR.BINOM.N(31;200;0,1574;VERDADERO)`), sale 0,51. La diferencia viene de no usar la corrección de continuidad, que en este curso no se usa. En el examen se da el resultado con la normal, como en clase.
