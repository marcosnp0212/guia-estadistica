# Tema 6. Variables aleatorias

::: {custom-style="Idea"}
**🧠 La idea del tema.** En el Tema 5 calculábamos la probabilidad de **sucesos** ("pasa la entrevista", "tiene formación"). Ahora contamos con **números**: cuántos candidatos aprueban, cuántas reclamaciones llegan en un mes, cuántos minutos tarda una solicitud. Ese número que depende del azar se llama **variable aleatoria**. La buena noticia: casi todos los ejercicios encajan en **unos pocos modelos** (binomial, hipergeométrica, geométrica, Poisson y normal). Cada uno tiene su fórmula. El trabajo es **reconocer el modelo** en el enunciado y meter los números.
:::

## 6.1. Qué es una variable aleatoria

Una **variable aleatoria** (v.a.) es una regla que convierte el resultado de un experimento aleatorio en **un número**. Se escribe con letra mayúscula: X, Y, T.

**Ejemplo.** Lanzamos un dado 4 veces y X = "número de seises". Hay muchísimas secuencias posibles (4-5-1-4, 3-6-1-6...), pero X solo puede valer 0, 1, 2, 3 o 4. Por ejemplo, con 3-6-1-6 sale X = 2.

Esa lista de valores posibles se llama **soporte**. Según cómo sea, la variable es de un tipo u otro:

| Tipo | Valores que puede tomar | Ejemplo |
|:---|:---|:---|
| **Discreta** (soporte finito) | Una lista que se acaba | Candidatos seleccionados entre 3 presentados: {0, 1, 2, 3} |
| **Discreta** (soporte infinito numerable) | 0, 1, 2, 3... sin un tope claro | Días que dura una huelga: {0, 1, 2, 3, ...} |
| **Continua** | Cualquier número de un intervalo, con decimales | Horas que tarda una negociación: de 0 en adelante |

::: {custom-style="Truco"}
**💡 La pregunta que lo decide.** ¿Se **cuenta** (personas, días, accidentes, reclamaciones)? → **discreta**. ¿Se **mide** (tiempo, edad, salario, duración)? → **continua**.
:::

**El ejercicio de los apuntes, resuelto.** Ausencias por enfermedad en un mes, empleados que aprueban un curso (de 20), conflictos en un trimestre, despidos en un año y candidatos entrevistados hasta contratar → **discretas** (se cuentan). La del curso tiene soporte {0, 1, ..., 20}; las demás, {0, 1, 2, ...}; la de los candidatos empieza en 1. Jornada real en horas, tiempo en completar una tarea, edad, duración de una negociación, tiempo de resolución de un conflicto, duración de un contrato temporal y salario → **continuas** (se miden; soporte: de 0 en adelante).

### Traducir las palabras a símbolos

Las preguntas de este tema siempre dicen "al menos", "como mucho", "más de"... Hay que pasarlo a símbolos **sin equivocarse**, porque cambiar un número cambia el resultado.

| Lo que dice el enunciado | Se escribe | Se lee | En palabras sencillas (con 2) |
|:---|:---|:---|:---|
| "al menos 2", "como mínimo 2", "2 o más" | P(X ≥ 2) | mayor o igual que 2 | 2, 3, 4... |
| "más de 2" | P(X > 2) | mayor que 2 | 3, 4, 5... (el 2 **no** entra) |
| "como mucho 2", "como máximo 2", "a lo sumo 2", "hasta 2" | P(X ≤ 2) | menor o igual que 2 | 0, 1 o 2 |
| "menos de 2" | P(X < 2) | menor que 2 | 0 o 1 (el 2 **no** entra) |
| "exactamente 2" | P(X = 2) | igual a 2 | solo el 2 |

::: {custom-style="Truco"}
**💡 Cómo leer los símbolos.** El símbolo **≥** se lee "mayor o igual que" y **≤**, "menor o igual que". Con rayita debajo, el número **entra**. Sin rayita (**>**, **<**), el número **se queda fuera**. Y la punta del símbolo siempre señala al lado **pequeño**: en X > 2, la punta va hacia el 2, así que X es la grande.
:::

::: {custom-style="Ojo"}
**⚠️ En las discretas, más de 10 es 11 o más.** Como no hay valores entre 10 y 11, P(X > 10) = P(X ≥ 11). Y "menos de 3" es "2 o menos": P(X < 3) = P(X ≤ 2). En las continuas da igual poner o no la rayita (te lo explico en el 6.3).
:::

## 6.2. Variables discretas: tabla, media y varianza

Una variable discreta se describe con una **tabla**: cada valor y su probabilidad. Esa tabla se llama **función de masa de probabilidad**. Las probabilidades tienen que **sumar 1**.

**Ejemplo de clase.** Una empresa quiere cubrir 3 vacantes. X = "número de candidatos que aprueban el proceso". Por experiencias anteriores:

| x | 0 | 1 | 2 | 3 |
|:---|---:|---:|---:|---:|
| P(X = x) | 0,2 | 0,4 | 0,3 | 0,1 |

![Gráfico de barras del ejemplo: cada barra mide la probabilidad de ese valor](img/t6_barras_ej5.svg){width=55%}

**a) Que aprueben al menos dos.** "Al menos 2" = 2 o 3: P(X ≥ 2) = 0,3 + 0,1 = **0,4**.

**b) La función de distribución en 2.** Se escribe **F(2)** y es la probabilidad **acumulada** hasta el 2: F(2) = P(X ≤ 2) = 0,2 + 0,4 + 0,3 = **0,9**. Es lo mismo que las frecuencias relativas acumuladas del Tema 1.

**c) La media.** Se multiplica cada valor por su probabilidad y se suma. Es la misma fórmula que la media del Tema 1, cambiando frecuencias por probabilidades:

$$\mu=E(X)=\sum x_i\,p_i = 0\cdot 0{,}2+1\cdot 0{,}4+2\cdot 0{,}3+3\cdot 0{,}1=\mathbf{1{,}3}$$

De media aprueban 1,3 candidatos. (A la media de una variable aleatoria también se le llama **esperanza**, E(X).)

**d) La varianza.** Primero la media de los cuadrados y luego se le resta la media al cuadrado:

$$\sum x_i^2\,p_i=0\cdot 0{,}2+1\cdot 0{,}4+4\cdot 0{,}3+9\cdot 0{,}1=2{,}5 \qquad \sigma^2=Var(X)=2{,}5-1{,}3^2=2{,}5-1{,}69=\mathbf{0{,}81}$$

La desviación típica es la raíz: σ = √0,81 = **0,9**.

::: {custom-style="Mano"}
**✍️ A mano: la tabla de tres filas.** Debajo de la tabla añade una fila con **x · p** y otra con **x² · p**. La suma de la primera es la media. La suma de la segunda, menos la media al cuadrado, es la varianza. Así no se te olvida ningún término.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** Valores en A2:A5 y probabilidades en B2:B5. Media: `=SUMAPRODUCTO(A2:A5;B2:B5)` → 1,3. Varianza: `=SUMAPRODUCTO(A2:A5^2;B2:B5)-1,3^2` → 0,81. Comprueba antes que `=SUMA(B2:B5)` da 1.
:::

## 6.3. Variables continuas: la probabilidad es un área

En una variable continua no hay tabla, porque hay infinitos valores. En su lugar hay una **curva**, la **función de densidad**. La regla es una sola:

**La probabilidad de un intervalo es el área bajo la curva en ese intervalo.** El área total bajo la curva vale 1.

La **función de distribución** F(a) = P(X ≤ a) es el área acumulada **desde la izquierda hasta a**. Y para un intervalo se restan dos acumuladas: P(a < X ≤ b) = F(b) − F(a).

::: {custom-style="Ojo"}
**⚠️ En las continuas, la probabilidad de un valor exacto es 0.** Un punto no tiene área. Por eso P(X < 2) y P(X ≤ 2) **son lo mismo** en una continua: la rayita no cambia nada. En las discretas sí cambia (6.1).
:::

### La uniforme: cuando todo es igual de probable

Si no sabemos nada y todos los valores de un intervalo (a, b) son igual de probables, la curva es un **rectángulo**. Como el área tiene que ser 1, su altura es 1/(b − a).

**Ejemplo de clase.** El retraso del profesor es uniforme entre 0 y 5 minutos. La altura del rectángulo es 1/5 = 0,2. ¿Probabilidad de que el retraso esté entre 0 y 2 minutos?

![Uniforme entre 0 y 5: la probabilidad es base por altura](img/t6_uniforme.svg){width=60%}

Es un rectángulo: base por altura. P(0 < X < 2) = 2 · 0,2 = **0,4**. En el 40 % de los días, el retraso es de 2 minutos como mucho.

**El ejercicio de los apuntes.** P(X ≤ 4) = 4 · 0,2 = **0,8** (el 80 % de los días se retrasa 4 minutos o menos). F(3,5) = P(X ≤ 3,5) = 3,5 · 0,2 = **0,7**.

::: {custom-style="Truco"}
**💡 La fórmula de bolsillo de la uniforme.** P(entre c y d) = (d − c) / (b − a): el trozo que te piden entre el total. Con el retraso: (2 − 0) / (5 − 0) = 0,4.
:::

## 6.4. Contar grupos: factorial y número combinatorio

Antes de los modelos discretos hacen falta dos herramientas para contar.

**Factorial.** n! (se lee "n factorial") es multiplicar desde n hasta 1: 4! = 4 · 3 · 2 · 1 = 24. Cuenta **de cuántas formas se pueden ordenar** n cosas. Por convenio, 0! = 1.

**Número combinatorio.** Se escribe con un paréntesis alto, $\binom{n}{k}$, y se lee "n sobre k". Cuenta **cuántos grupos de k** se pueden hacer con n personas, sin importar el orden:

$$\binom{n}{k}=\frac{n!}{k!\,(n-k)!}$$

**Ejemplo (el ejercicio de los apuntes).** ¿Cuántos grupos de 4 se pueden hacer con 10 personas?

$$\binom{10}{4}=\frac{10!}{4!\cdot 6!}=\frac{10\cdot 9\cdot 8\cdot 7}{4\cdot 3\cdot 2\cdot 1}=\frac{5040}{24}=\mathbf{210}$$

¿Y de cuántas formas se pueden ordenar las letras A, B, C, D? 4! = **24** (ABCD, ABDC, ACBD... hay 6 que empiezan por cada letra).

::: {custom-style="Mano"}
**✍️ A mano: tacha antes de multiplicar.** En 10!/(4! · 6!), el 6! de abajo se come el final del 10! de arriba. Te quedan arriba solo 4 números (10 · 9 · 8 · 7) y abajo 4! = 24. En la calculadora científica está la tecla **nCr**: 10 nCr 4 = 210.
:::

Dos números combinatorios que conviene ver sin calcular: $\binom{n}{0}=1$ y $\binom{n}{n}=1$ (solo hay una forma de no elegir a nadie y una de elegir a todos), y $\binom{n}{1}=n$.

::: {custom-style="Otra"}
El **triángulo de Pascal** tiene todos los combinatorios ordenados: cada número es la suma de los dos de encima. En la fila 4 están 1, 4, 6, 4, 1, que son $\binom{4}{0}$, $\binom{4}{1}$, $\binom{4}{2}$, $\binom{4}{3}$ y $\binom{4}{4}$. En la fila 10 está el 210 en la quinta posición.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=COMBINAT(10;4)` → 210. `=FACT(4)` → 24.
:::

## 6.5. Bernoulli y binomial

### Bernoulli: una sola prueba con dos resultados

Una **prueba de Bernoulli** tiene dos resultados: **éxito** (vale 1) o **fracaso** (vale 0). La probabilidad de éxito es **p** y la de fracaso, **q = 1 − p**. Ejemplos: un candidato supera o no la entrevista; un convenio se aprueba o no.

**Ejemplo.** La probabilidad de superar una promoción interna es p = 0,7. Entonces P(X = 1) = 0,7 y P(X = 0) = 0,3. Media: **μ = p = 0,7**. Varianza: **σ² = p · q = 0,7 · 0,3 = 0,21**.

### Binomial: contar éxitos en n pruebas

La **binomial** cuenta **cuántos éxitos** hay en **n** pruebas de Bernoulli **independientes**, todas con la misma p. Se escribe **X ~ Bi(n, p)** (el símbolo ~ se lee "sigue una").

$$P(X=x)=\binom{n}{x}\,p^x\,(1-p)^{\,n-x} \qquad \mu=n\cdot p \qquad \sigma^2=n\cdot p\cdot(1-p)$$

La fórmula tiene tres trozos con sentido: $\binom{n}{x}$ cuenta **en qué pruebas** caen los éxitos, $p^x$ son los **x éxitos** y $(1-p)^{n-x}$ son los **fracasos** que quedan.

**Ejemplo de clase.** Se presentan 10 trabajadores a una promoción interna y cada uno la supera con p = 0,7. X = "número de trabajadores que la superan" → X ~ Bi(10; 0,7).

**a) Media y varianza.** μ = 10 · 0,7 = **7**. σ² = 10 · 0,7 · 0,3 = **2,1**.

**b) Que la superen al menos 8.** "Al menos 8" = 8, 9 o 10:

- P(X = 8) = $\binom{10}{8}$ · 0,7⁸ · 0,3² = 45 · 0,0576 · 0,09 = 0,2335
- P(X = 9) = $\binom{10}{9}$ · 0,7⁹ · 0,3 = 10 · 0,0404 · 0,3 = 0,1211
- P(X = 10) = 0,7¹⁰ = 0,0282

P(X ≥ 8) = 0,2335 + 0,1211 + 0,0282 = **0,383** (en los apuntes, 0,382, por redondear antes de sumar).

::: {custom-style="Truco"}
**💡 Al menos uno: casi siempre se hace al revés.** P(X ≥ 1) = 1 − P(X = 0). Y P(X = 0) en una binomial es muy fácil: todos fracasan, **(1 − p)ⁿ**. Lo mismo con "al menos 2": 1 − P(0) − P(1). Haz siempre la cuenta **más corta**.
:::

::: {custom-style="Ojo"}
**⚠️ Para que sea binomial tienen que cumplirse tres cosas:** n pruebas fijas, solo dos resultados, y **la misma p en todas** (pruebas independientes, o con reemplazamiento). Si se elige gente de un grupo pequeño **sin devolverla**, la p cambia en cada elección: entonces es **hipergeométrica** (6.6).
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=DISTR.BINOM.N(x;n;p;FALSO)` da P(X = x). Con VERDADERO da la acumulada P(X ≤ x).

- P(X = 8): `=DISTR.BINOM.N(8;10;0,7;FALSO)` → 0,2335.
- P(X ≥ 8) = 1 − P(X ≤ 7): `=1-DISTR.BINOM.N(7;10;0,7;VERDADERO)` → 0,3828.
:::

## 6.6. Hipergeométrica: elegir sin devolver

La **hipergeométrica** cuenta los éxitos en una muestra sacada **sin reemplazamiento** (sin devolver) de una población **pequeña**. Ejemplo típico: de 20 empleados, se eligen 5 para un proyecto; ¿cuántos de los 5 son indefinidos?

Hacen falta tres números: **N** (tamaño de la población), **n** (tamaño de la muestra) y **D** (cuántos de la población tienen la característica). La proporción es p = D/N.

$$P(X=x)=\frac{\binom{D}{x}\binom{N-D}{n-x}}{\binom{N}{n}}$$

Se lee así: **arriba**, de cuántas formas eliges x de los D "buenos" y el resto (n − x) de los N − D "otros". **Abajo**, de cuántas formas eliges n de todos. Es la regla de Laplace (casos favorables entre casos posibles) contada con combinatorios.

Media: μ = n · p. Varianza: σ² = n · p · q · (N − n)/(N − 1). El último trozo es menor que 1: sin devolver, hay **menos** variabilidad que en la binomial.

**Ejemplo de clase.** Bolsa con 20 bolas: 8 rojas y 12 negras. Sacamos 5 sin devolver. ¿Probabilidad de exactamente 2 rojas?

$$P(X=2)=\frac{\binom{8}{2}\binom{12}{3}}{\binom{20}{5}}=\frac{28\cdot 220}{15\,504}=\frac{6160}{15\,504}=\mathbf{0{,}397}$$

::: {custom-style="Mano"}
**✍️ A mano: comprueba que cuadran.** Los números de arriba tienen que sumar lo de abajo. En $\binom{8}{2}\binom{12}{3}$: 8 + 12 = 20 (la población) y 2 + 3 = 5 (la muestra). Si no te cuadra, has puesto mal algún número.
:::

### Cuándo la hipergeométrica se parece a la binomial

Si la población es **grande** comparada con la muestra, sacar a una persona casi no cambia la proporción, y se puede usar la binomial (que es más fácil). La condición:

**N ≥ 50 y N ≥ 10 · n** → H(N, n, p) ≈ Bi(n, p).

**Ejemplo de clase.** Bolsa con 100 bolas, 20 rojas. Sacamos 5. ¿Probabilidad de menos de 3 rojas? N = 100 es mayor o igual que 50 y que 10 · 5 = 50 → se puede aproximar por Bi(5; 0,2). "Menos de 3" = 0, 1 o 2: P(X ≤ 2) ≈ 0,3277 + 0,4096 + 0,2048 = **0,942**.

::: {custom-style="Excel"}
**🖥️ En Excel.** `=DISTR.HIPERGEOM.N(x;n;D;N;FALSO)`. Ojo con el orden: **éxitos de la muestra, tamaño de la muestra, éxitos de la población, tamaño de la población**. Bolas: `=DISTR.HIPERGEOM.N(2;5;8;20;FALSO)` → 0,3973.
:::

## 6.7. Geométrica: fracasos hasta el primer éxito

La **geométrica** cuenta cuántos **fracasos** hay **antes del primer éxito**. Las pruebas son independientes y todas tienen la misma p. Se escribe X ~ G(p).

$$P(X=x)=q^x\cdot p \qquad \mu=\frac{q}{p} \qquad \sigma^2=\frac{q}{p^2}$$

La fórmula se entiende sola: x fracasos seguidos (q · q · ... · q) y luego un éxito (p).

**Ejemplo de clase.** La probabilidad de aprobar el examen de conducir es 0,4. X = "número de suspensos antes de aprobar".

- Aprobar **a la primera**: 0 fracasos → P(X = 0) = 0,4.
- Aprobar **a la segunda**: 1 fracaso → P(X = 1) = 0,6 · 0,4 = 0,24.
- Aprobar **a la tercera**: 2 fracasos → P(X = 2) = 0,6² · 0,4 = 0,144.

**Necesitar como mucho 3 intentos** = aprobar a la 1.ª, 2.ª o 3.ª: 0,4 + 0,24 + 0,144 = **0,784**. (En los apuntes este ejemplo dice "a partir del Ejemplo 10", pero los datos son los del Ejemplo 11, el del carné de conducir.)

::: {custom-style="Ojo"}
**⚠️ Intentos no es lo mismo que fracasos.** "Aprueba **en el cuarto intento**" son **3 fracasos** y luego el éxito: P(X = 3) = q³ · p. Siempre: **fracasos = intentos − 1**. Es el error más típico de este modelo.
:::

**Ejemplo de clase.** ¿Probabilidad de tener que lanzar un dado 4 veces para sacar el primer 6? p = 1/6. Cuatro lanzamientos = 3 fracasos: (5/6)³ · 1/6 = **0,096**.

::: {custom-style="Truco"}
**💡 Necesitar más de k intentos.** Es fallar los k primeros: **qᵏ**. Por ejemplo, con p = 0,4, necesitar más de 3 intentos = 0,6³ = 0,216. Es lo mismo que 1 − 0,784.
:::

::: {custom-style="Excel"}
**🖥️ En Excel** no hace falta función: `=(1-0,4)^3*0,4` → 0,0384 (aprobar en el cuarto intento).
:::

## 6.8. Poisson: sucesos en un intervalo de tiempo

La **Poisson** cuenta cuántas veces pasa algo **en un intervalo fijo** (un minuto, una semana, un mes): pedidos, accidentes, reclamaciones. Solo necesita un número: **λ** (se lee "lambda"), la **media** de sucesos en ese intervalo. Se escribe X ~ Poisson(λ).

$$P(X=x)=e^{-\lambda}\,\frac{\lambda^x}{x!} \qquad \mu=\lambda \qquad \sigma^2=\lambda$$

En la Poisson, **la media y la varianza son iguales**: las dos valen λ. (La e es un número fijo, 2,718...; en la calculadora es la tecla **eˣ**.)

**Ejemplo de clase.** Se reciben, de media, 3 pedidos por minuto. X = "pedidos en 1 minuto" ~ Poisson(3).

| x | 0 | 1 | 2 | 3 | 4 |
|:---|---:|---:|---:|---:|---:|
| P(X = x) | 0,0498 | 0,1494 | 0,2240 | 0,2240 | 0,1680 |

- **Ningún pedido:** P(X = 0) = e⁻³ = **0,0498**.
- **Exactamente 2:** P(X = 2) = e⁻³ · 9/2 = **0,2240**.
- **5 o más:** 1 − P(X ≤ 4) = 1 − (0,0498 + 0,1494 + 0,2240 + 0,2240 + 0,1680) = 1 − 0,8152 = **0,1848**.

::: {custom-style="Ojo"}
**⚠️ Si cambia el intervalo, cambia λ.** λ es la media **en el intervalo que te preguntan**. Con 3 pedidos por minuto, en **3 minutos** la media es 9: Y ~ Poisson(9), y P(Y = 10) = e⁻⁹ · 9¹⁰/10! = **0,1186**. Multiplica λ por cuántas veces cabe el intervalo nuevo en el viejo.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=POISSON.DIST(x;λ;FALSO)` da P(X = x); con VERDADERO, la acumulada. Cinco o más: `=1-POISSON.DIST(4;3;VERDADERO)` → 0,1847.
:::

## 6.9. ¿Qué modelo uso? La pregunta clave

En el examen, lo difícil no es la cuenta: es **saber qué modelo es**. Haz estas preguntas en orden:

| Si el enunciado... | Modelo | Lo que necesitas |
|:---|:---|:---|
| Da una tabla de valores con sus probabilidades | **Discreta general** (6.2) | La tabla |
| Habla de un número de pruebas **fijo** (n personas, n nóminas) y la misma probabilidad para todas | **Binomial** | n y p |
| Elige n personas **de un grupo pequeño** que dice cuántos tienen la característica ("de 20, 12 son indefinidos") | **Hipergeométrica** | N, n y D |
| Pregunta "en qué intento", "hasta conseguirlo", "a la primera" | **Geométrica** | p (y recuerda: fracasos = intentos − 1) |
| Da una **media por unidad de tiempo** ("3 al mes", "2 por semana") | **Poisson** | λ en el intervalo que preguntan |
| Habla de algo **que se mide** con media y desviación típica | **Normal** (6.10) | μ y σ |
| Todos los valores de un intervalo son igual de probables | **Uniforme** (6.3) | a y b |

::: {custom-style="Truco"}
**💡 Binomial o hipergeométrica.** La pista es si te dicen **cuántos hay en la población**. "El 10 % de los empleados..." (solo un porcentaje) → binomial. "De 30 empleados, 18 cumplen..." (cantidades de un grupo concreto, y se eligen sin devolver) → hipergeométrica. Si el grupo es enorme (N ≥ 50 y N ≥ 10 · n), puedes usar la binomial igualmente.
:::

## 6.10. La distribución normal

La **normal** (o campana de Gauss) es el modelo más importante de las continuas. Tiene forma de **campana simétrica**: la mayoría de los valores está cerca de la media y cuanto más te alejas, menos hay. Se escribe **X ~ N(μ, σ)**: media y **desviación típica**.

- **μ** dice **dónde está el centro**. Si cambia la media, la campana se mueve a izquierda o derecha sin cambiar de forma.
- **σ** dice **cómo de ancha** es. Con más desviación, la campana es más baja y más ancha (los datos están más repartidos).

![Tres normales con la misma media y distinta desviación típica](img/t6_tres_sigmas.svg){width=60%}

::: {custom-style="Ojo"}
**⚠️ Mira si te dan σ o σ².** En estos apuntes N(160, 12) quiere decir desviación típica 12. Si un enunciado te da la **varianza**, haz la raíz antes de nada.
:::

### Tipificar: pasar cualquier normal a la N(0, 1)

Hay infinitas normales, pero solo hay **una tabla**: la de la **normal estándar**, Z ~ N(0, 1), con media 0 y desviación típica 1. Para usarla, se **tipifica**: a cada valor se le resta la media y se divide entre la desviación típica.

$$Z=\frac{X-\mu}{\sigma}$$

Z dice **a cuántas desviaciones típicas** está el valor de la media. Z = 1 es "una σ por encima"; Z = −2, "dos σ por debajo".

**Ejemplo de clase.** X ~ N(160, 12). ¿P(150 < X < 170)?

$$P(150<X<170)=P\Big(\frac{150-160}{12}<Z<\frac{170-160}{12}\Big)=P(-0{,}83<Z<0{,}83)$$

![Al tipificar, el área no cambia: solo cambia la escala de abajo](img/t6_tipificar.svg){width=60%}

## 6.11. La tabla de la normal, paso a paso

La tabla da siempre lo mismo: **el área a la izquierda** de z, es decir, **P(Z ≤ z)**. La fila es el número con un decimal (1,5) y la columna, el segundo decimal (0,04). Así, P(Z ≤ 1,54) está en la fila 1,5 y la columna 0,04: **0,9382**.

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

Con esa tabla salen **todos** los casos. Solo hay que recordar dos cosas: el área total es 1 y la campana es **simétrica** respecto al 0.

### Caso 1. A la izquierda de un z positivo: directo

P(Z ≤ 1,5) = **0,9332** (fila 1,5, columna 0,00). Y P(Z ≤ 0) = **0,5**: justo la mitad.

![Área a la izquierda: se lee directamente](img/t6_z_izq.svg){width=50%}

### Caso 2. A la derecha: 1 menos la tabla

P(Z ≥ 1,5) = 1 − P(Z ≤ 1,5) = 1 − 0,9332 = **0,0668**.

![Área a la derecha: el complementario](img/t6_z_der.svg){width=50%}

### Caso 3. Un z negativo: date la vuelta

La tabla no tiene negativos. Por simetría, la cola de la izquierda de −1,6 es igual que la cola de la derecha de 1,6:

P(Z ≤ −1,6) = P(Z ≥ 1,6) = 1 − 0,9452 = **0,0548**.

![Las dos colas son iguales](img/t6_z_neg.svg){width=50%}

### Caso 4. Entre dos valores: resta de acumuladas

P(−1,3 < Z ≤ 0,2) = P(Z ≤ 0,2) − P(Z ≤ −1,3) = 0,5793 − (1 − 0,9032) = 0,5793 − 0,0968 = **0,4825**.

![Entre dos valores: la acumulada grande menos la pequeña](img/t6_z_entre.svg){width=50%}

::: {custom-style="Truco"}
**💡 Dibuja siempre la campana.** Antes de mirar la tabla, haz una campana de un segundo, marca el z y sombrea lo que te piden. Si sombreas a la derecha, sabes que toca "1 menos". Si el resultado no se parece a lo que has sombreado (más de 0,5 para una cola pequeña, por ejemplo), hay un error.
:::

### Caso 5. Al revés: te dan la probabilidad y buscas el valor

A veces te dan el porcentaje y piden el **valor** (un cuantil). Se busca la probabilidad **dentro** de la tabla y se lee el z en el borde.

- **¿Qué z deja a su izquierda el 74,22 %?** Busco 0,7422 dentro de la tabla: está en la fila 0,6 y la columna 0,05 → **z = 0,65**.
- **¿Qué a cumple P(0 < Z < a) = 0,2881?** La tabla da áreas desde la izquierda del todo, así que le sumo la mitad izquierda: 0,5 + 0,2881 = 0,7881 → **a = 0,80**.

Si la probabilidad no está exacta, coge la más cercana. Hay tres que salen tanto que conviene sabérselas:

| Área a la izquierda | z |
|:---|---:|
| 0,90 | 1,28 |
| 0,95 | **1,645** (está justo entre 0,9495 y 0,9505) |
| 0,99 | 2,33 |

Para colas de la izquierda, el mismo número en negativo: el 5 % más bajo empieza en z = −1,645.

Después, para volver a la escala de X, se **destipifica**: **x = μ + z · σ**.

### Normales que no son la estándar

**Ejemplo de clase.** X ~ N(3, 1). Tipificar y mirar la tabla:

- P(X ≤ 5) = P(Z ≤ (5 − 3)/1) = P(Z ≤ 2) = **0,9772**.
- P(4 ≤ X ≤ 5) = P(1 ≤ Z ≤ 2) = 0,9772 − 0,8413 = **0,1359**.

::: {custom-style="Ojo"}
**⚠️ Errata de los apuntes.** En este ejemplo pone P(Z ≤ 2) = 0,9722. En la tabla es **0,9772** (fila 2,0, columna 0,00). El segundo resultado de los apuntes, 0,1359, ya usa el valor bueno.
:::

### La regla del 95 y del 99,7

Para cualquier normal:

- Entre **μ − 2σ y μ + 2σ** está el **95,45 %** de los datos. Fuera, el 4,55 %.
- Entre **μ − 3σ y μ + 3σ** está el **99,73 %**. Fuera, solo el 0,27 %.

![La regla de las dos y tres desviaciones típicas](img/t6_regla.svg){width=65%}

Por ejemplo, si las alturas son N(160, 12), el 95,45 % mide entre 160 − 24 = 136 y 160 + 24 = 184 cm.

::: {custom-style="Excel"}
**🖥️ En Excel.**

- P(X ≤ x): `=DISTR.NORM.N(x;μ;σ;VERDADERO)`. Por ejemplo, `=DISTR.NORM.N(5;3;1;VERDADERO)` → 0,9772.
- Con la estándar: `=DISTR.NORM.ESTAND.N(z;VERDADERO)`. Por ejemplo, `=DISTR.NORM.ESTAND.N(1,5;VERDADERO)` → 0,9332.
- Al revés, el valor que deja una probabilidad a la izquierda: `=INV.NORM(prob;μ;σ)` o `=INV.NORM.ESTAND(prob)`. Por ejemplo, `=INV.NORM.ESTAND(0,95)` → 1,645.

Excel no redondea z a dos decimales, así que a veces sale una milésima distinta que con la tabla. Las dos respuestas están bien.
:::

## 6.12. Otras distribuciones que verás en el Tema 7

En el tema siguiente aparecen tres distribuciones más. De momento basta con **reconocerlas**:

| Distribución | Forma | Para qué se usa |
|:---|:---|:---|
| **t de Student** | Como la normal estándar, pero con las colas más gruesas | Intervalos de confianza para la media con muestras pequeñas |
| **Chi-cuadrado (χ²)** | Asimétrica, solo valores positivos; depende de los grados de libertad | Contrastes sobre la varianza |
| **F de Fisher-Snedecor** | Asimétrica; depende de dos grados de libertad (numerador y denominador) | Comparar varianzas y ANOVA |

"Grados de libertad" (en inglés, *df*) es el número que cambia la forma de la curva. Lo verás con calma en el Tema 7.

## 6.13. Teorema central del límite y aproximaciones a la normal

**El teorema central del límite (TCL)** dice: si sacas muestras **grandes** de cualquier población, la **media de la muestra** sigue, aproximadamente, una normal. Su media es la de la población, μ, y su desviación típica es σ/√n. Da igual la forma de la población original.

Por eso la normal aparece en todas partes. Y por eso se puede usar para **aproximar** otros modelos cuando los números son grandes:

| Modelo | Cuándo | Se aproxima por |
|:---|:---|:---|
| Binomial Bi(n, p) | n > 30 | N(n · p, √(n · p · q)) |
| Poisson(λ) | λ > 10 | N(λ, √λ) |

Fíjate en que la normal se construye con **la media y la desviación típica del modelo original**.

**Ejemplo de clase (binomial).** X ~ Bi(50; 0,6). ¿P(X > 40)? n = 50 es mayor que 30. Media: 50 · 0,6 = 30. Desviación típica: √(50 · 0,6 · 0,4) = √12 = 3,46.

$$P(X>40)\approx P\Big(Z>\frac{40-30}{3{,}46}\Big)=P(Z>2{,}89)=1-0{,}9981=\mathbf{0{,}002}$$

(En los apuntes redondean z a 2,88 y sale 1 − 0,998 = 0,002: lo mismo.)

**Ejemplo de clase (Poisson).** Llegan 3 pedidos por minuto. ¿Probabilidad de más de 200 en una hora? En una hora, λ = 3 · 60 = 180, que es mayor que 10 → N(180, √180) = N(180; 13,42).

$$P(X>200)\approx P\Big(Z>\frac{200-180}{13{,}42}\Big)=P(Z>1{,}49)=1-0{,}9319=\mathbf{0{,}0681}$$

::: {custom-style="Mano"}
**✍️ A mano: los tres pasos de toda aproximación.** 1) Comprueba la condición (n > 30 o λ > 10). 2) Calcula la media y la desviación típica del modelo original. 3) Tipifica con ellas y usa la tabla. En este curso no se usa la corrección de continuidad: no le sumes ni restes 0,5.
:::

## ✔ Comprueba que sabes hacer (Tema 6)

- Decir si una variable es discreta o continua y escribir su soporte.
- Pasar "al menos", "como mucho", "más de" y "menos de" a símbolos sin equivocarte con el número que entra.
- Con una tabla de probabilidades: calcular una probabilidad, la función de distribución, la media y la varianza.
- Calcular probabilidades en una uniforme como base por altura.
- Calcular un número combinatorio a mano y con la tecla nCr.
- Reconocer el modelo (binomial, hipergeométrica, geométrica o Poisson) y aplicar su fórmula, su media y su varianza.
- Tipificar, usar la tabla de la normal en los cinco casos y destipificar para encontrar un valor.
- Aproximar una binomial o una Poisson por la normal cuando toca.

# Boletín del Tema 6, resuelto

::: {custom-style="Idea"}
**🧠 Cómo usar este boletín.** En todos los ejercicios el primer paso es el mismo: **escribir qué cuenta la variable** ("X = número de empleados que...") y **decir qué modelo sigue**, con sus números: Bi(10; 0,6), Poisson(3), N(20, 5). Con eso, la mitad del ejercicio está hecha. Inténtalo primero en papel y luego mira la solución.
:::

## Ejercicio 1. Cursos de formación

::: {custom-style="Enunciado"}
X = número de cursos de formación que hace un trabajador en un año: P(X = 0) = 0,2; P(X = 1) = 0,5; P(X = 2) = 0,3. a) Representa el gráfico de barras. b) Probabilidad de hacer como mínimo un curso. c) Media, varianza y desviación típica.
:::

Es una **discreta con tabla** (6.2).

a) Tres barras, en 0, 1 y 2, de alturas 0,2, 0,5 y 0,3. La más alta, la del 1.

b) "Como mínimo uno" = 1 o 2: P(X ≥ 1) = 0,5 + 0,3 = **0,8**. (O al revés: 1 − P(X = 0) = 1 − 0,2.)

c) Media: 0 · 0,2 + 1 · 0,5 + 2 · 0,3 = **1,1** cursos. Media de los cuadrados: 0 + 1 · 0,5 + 4 · 0,3 = 1,7. Varianza: 1,7 − 1,1² = 1,7 − 1,21 = **0,49**. Desviación típica: √0,49 = **0,7** cursos.

::: {custom-style="Resultado"}
**✅** El 80 % de los trabajadores hace al menos un curso al año. De media hacen 1,1 cursos, con una desviación típica de 0,7.
:::

## Ejercicio 2. Contratos indefinidos

::: {custom-style="Enunciado"}
La probabilidad de que un trabajador tenga contrato indefinido es del 60 %. De una población de 200 trabajadores se eligen 10 al azar. a) Probabilidad de que exactamente 7 tengan contrato indefinido. ¿Y de que menos de 2 lo tengan? b) Media y desviación típica. c) Probabilidad de que menos de 2 **no** tengan contrato indefinido.
:::

Se eligen 10 de 200 sin devolver: en rigor es hipergeométrica. Pero N = 200 es mayor o igual que 50 y que 10 · 10 = 100 → se puede usar la **binomial**. X = "número de indefinidos entre los 10" ~ Bi(10; 0,6).

a) P(X = 7) = $\binom{10}{7}$ · 0,6⁷ · 0,4³ = 120 · 0,0280 · 0,064 = **0,2150**.

"Menos de 2" = 0 o 1: P(X = 0) = 0,4¹⁰ = 0,0001 y P(X = 1) = 10 · 0,6 · 0,4⁹ = 0,0016. Total: **0,0017**.

b) Media: 10 · 0,6 = **6**. Desviación típica: √(10 · 0,6 · 0,4) = √2,4 = **1,549**.

c) Ahora cuenta los que **no** son indefinidos: Y ~ Bi(10; 0,4). "Menos de 2" = 0 o 1: 0,6¹⁰ + 10 · 0,4 · 0,6⁹ = 0,0060 + 0,0403 = **0,0464**. (Es lo mismo que P(X ≥ 9): 9 o 10 indefinidos.)

::: {custom-style="Resultado"}
**✅** P(7 indefinidos) = 0,215; P(menos de 2) = 0,0017; media 6 y desviación típica 1,55; P(menos de 2 sin indefinido) = 0,046.
:::

::: {custom-style="Otra"}
Si lo haces con la hipergeométrica exacta, H(200, 10, 0,6), sale P(X = 7) = 0,2177. Es muy parecido: por eso la aproximación está permitida.
:::

## Ejercicio 3. Reclamaciones laborales

::: {custom-style="Enunciado"}
El 10 % de los empleados de un sector presenta alguna reclamación al año. En una empresa de 20 empleados: a) probabilidad de que exactamente 3 presenten reclamación; b) probabilidad de que no haya ninguna.
:::

Solo dan un porcentaje y un número de pruebas → **binomial**: X ~ Bi(20; 0,1).

a) P(X = 3) = $\binom{20}{3}$ · 0,1³ · 0,9¹⁷ = 1140 · 0,001 · 0,1668 = **0,1901**.

b) P(X = 0) = 0,9²⁰ = **0,1216**.

::: {custom-style="Resultado"}
**✅** Hay un 19 % de probabilidad de que reclamen exactamente 3 y un 12,2 % de que no reclame nadie.
:::

## Ejercicio 4. Nóminas con retraso

::: {custom-style="Enunciado"}
La probabilidad de que una nómina se procese con retraso es del 5 %. Se gestionan 40 nóminas. ¿Probabilidad de que al menos 2 se retrasen? Media y varianza.
:::

X = "nóminas con retraso" ~ Bi(40; 0,05). "Al menos 2" → al revés: 1 − P(0) − P(1).

- P(X = 0) = 0,95⁴⁰ = 0,1285
- P(X = 1) = 40 · 0,05 · 0,95³⁹ = 0,2706

P(X ≥ 2) = 1 − 0,1285 − 0,2706 = **0,6009**. Media: 40 · 0,05 = **2**. Varianza: 40 · 0,05 · 0,95 = **1,9**.

::: {custom-style="Resultado"}
**✅** Hay un 60 % de probabilidad de que al menos 2 de las 40 nóminas se retrasen. De media se retrasan 2.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=1-DISTR.BINOM.N(1;40;0,05;VERDADERO)` → 0,6009.
:::

## Ejercicio 5. Accidentes en una fábrica

::: {custom-style="Enunciado"}
Cada trabajador tiene una probabilidad del 2 % de sufrir un accidente en un mes. La fábrica tiene 50 trabajadores. ¿Probabilidad de que no haya ningún accidente en un mes?
:::

X ~ Bi(50; 0,02). Ninguno = todos sin accidente: P(X = 0) = 0,98⁵⁰ = **0,3642**.

::: {custom-style="Resultado"}
**✅** Solo hay un 36,4 % de probabilidad de pasar un mes sin ningún accidente.
:::

## Ejercicio 6. Binomial o hipergeométrica

::: {custom-style="Enunciado"}
¿Cuál es la diferencia entre la binomial y la hipergeométrica? ¿A qué tipo de muestreo va asociada cada una? ¿Cuándo se puede aproximar la hipergeométrica por la binomial?
:::

Las dos cuentan **éxitos en una muestra de tamaño n**. La diferencia está en cómo se elige:

- **Binomial:** muestreo **con reemplazamiento** (o pruebas independientes). La probabilidad de éxito, p, es **la misma** en cada prueba.
- **Hipergeométrica:** muestreo **sin reemplazamiento** de una población finita. Cada vez que sacas a alguien, la proporción del resto **cambia**.

Se puede aproximar la hipergeométrica por la binomial cuando la población es grande: **N ≥ 50 y N ≥ 10 · n**. Entonces sacar a una persona casi no cambia la proporción.

## Ejercicio 7. Proyecto especial

::: {custom-style="Enunciado"}
En una empresa hay 20 empleados: 12 con contrato indefinido y 8 temporales. Se eligen 5 al azar sin reemplazamiento. ¿Probabilidad de que exactamente 3 sean indefinidos?
:::

Grupo pequeño, sin devolver, dan las cantidades → **hipergeométrica**: N = 20, n = 5, D = 12.

$$P(X=3)=\frac{\binom{12}{3}\binom{8}{2}}{\binom{20}{5}}=\frac{220\cdot 28}{15\,504}=\frac{6160}{15\,504}=\mathbf{0{,}3973}$$

Comprobación: 12 + 8 = 20 y 3 + 2 = 5. ✔

::: {custom-style="Resultado"}
**✅** Hay un 39,7 % de probabilidad de que 3 de los 5 elegidos sean indefinidos.
:::

## Ejercicio 8. Inspección de seguridad

::: {custom-style="Enunciado"}
15 trabajadores han hecho un curso de seguridad y 10 no. Una inspección elige al azar 6. ¿Probabilidad de que exactamente 4 hayan hecho el curso?
:::

Hipergeométrica: N = 25, n = 6, D = 15.

$$P(X=4)=\frac{\binom{15}{4}\binom{10}{2}}{\binom{25}{6}}=\frac{1365\cdot 45}{177\,100}=\frac{61\,425}{177\,100}=\mathbf{0{,}3468}$$

::: {custom-style="Resultado"}
**✅** Hay un 34,7 % de probabilidad de que 4 de los 6 inspeccionados hayan hecho el curso.
:::

## Ejercicio 9. Programa de incentivos

::: {custom-style="Enunciado"}
En un departamento de 30 empleados, 18 cumplen los objetivos y 12 no. Se elige al azar un equipo de 7. ¿Probabilidad de que al menos 6 cumplan los objetivos?
:::

Hipergeométrica: N = 30, n = 7, D = 18. "Al menos 6" = 6 o 7.

- P(X = 6) = $\binom{18}{6}\binom{12}{1}$ / $\binom{30}{7}$ = 18 564 · 12 / 2 035 800 = 0,1094
- P(X = 7) = $\binom{18}{7}\binom{12}{0}$ / $\binom{30}{7}$ = 31 824 / 2 035 800 = 0,0156

P(X ≥ 6) = 0,1094 + 0,0156 = **0,1251**.

::: {custom-style="Resultado"}
**✅** Hay un 12,5 % de probabilidad de que al menos 6 de los 7 cumplan los objetivos.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=DISTR.HIPERGEOM.N(6;7;18;30;FALSO)+DISTR.HIPERGEOM.N(7;7;18;30;FALSO)` → 0,1251.
:::

## Ejercicio 10. Reclamaciones por mes

::: {custom-style="Enunciado"}
De media se reciben 3 reclamaciones al mes. a) Probabilidad de recibir exactamente 5 en un mes. b) Probabilidad de recibir exactamente 10 en dos meses.
:::

Media por unidad de tiempo → **Poisson**.

a) X ~ Poisson(3): P(X = 5) = e⁻³ · 3⁵/5! = 0,0498 · 243/120 = **0,1008**.

b) En **dos** meses la media es 6: Y ~ Poisson(6). P(Y = 10) = e⁻⁶ · 6¹⁰/10! = **0,0413**.

::: {custom-style="Resultado"}
**✅** P(5 en un mes) = 0,10; P(10 en dos meses) = 0,041.
:::

## Ejercicio 11. Accidentes por semana

::: {custom-style="Enunciado"}
En una fábrica hay de media 2 accidentes por semana. a) Probabilidad de ninguno en una semana. b) De más de uno en una semana. c) De ninguno en un mes.
:::

X ~ Poisson(2).

a) P(X = 0) = e⁻² = **0,1353**.

b) "Más de uno" = 2 o más = 1 − P(0) − P(1) = 1 − 0,1353 − 0,2707 = **0,5940**.

c) Un mes son **4 semanas** → λ = 2 · 4 = 8. P(ninguno) = e⁻⁸ = **0,0003**.

::: {custom-style="Resultado"}
**✅** Una semana sin accidentes tiene un 13,5 % de probabilidad; un mes entero sin accidentes, un 0,03 %.
:::

## Ejercicio 12. Examen de certificación

::: {custom-style="Enunciado"}
La probabilidad de aprobar un examen interno en un intento es 0,7. ¿Probabilidad de aprobar en el segundo intento? ¿Y en el cuarto?
:::

"En qué intento" → **geométrica** con p = 0,7 y q = 0,3. Fracasos = intentos − 1.

- Segundo intento = 1 fracaso: 0,3 · 0,7 = **0,21**.
- Cuarto intento = 3 fracasos: 0,3³ · 0,7 = **0,0189**.

::: {custom-style="Resultado"}
**✅** Aprobar a la segunda: 21 %. A la cuarta: 1,9 %.
:::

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

La gráfica son barras que **bajan** muy deprisa: la más alta es la del primer intento y cada una es el 40 % de la anterior.

::: {custom-style="Resultado"}
**✅** Aprobar en el cuarto intento: 3,84 %. Necesitar más de seis: 0,41 %.
:::

## Ejercicio 14. Tiempo de las solicitudes

::: {custom-style="Enunciado"}
El tiempo (en minutos) que tarda RRHH en procesar una solicitud es normal con μ = 20 y σ = 5. a) Probabilidad de menos de 15 minutos. b) De entre 18 y 25. c) Tiempo mínimo para estar en el 5 % de solicitudes que más tardan.
:::

X ~ N(20, 5).

a) P(X < 15) = P(Z < (15 − 20)/5) = P(Z < −1) = 1 − 0,8413 = **0,1587**.

b) P(18 < X < 25) = P(−0,4 < Z < 1) = 0,8413 − (1 − 0,6554) = 0,8413 − 0,3446 = **0,4967**.

c) El 5 % que **más** tarda está a la derecha. Busco el z que deja el 95 % a la izquierda: **1,645**. Destipifico: x = 20 + 1,645 · 5 = **28,2** minutos.

::: {custom-style="Resultado"}
**✅** El 15,9 % se procesa en menos de 15 minutos y el 49,7 % tarda entre 18 y 25. Una solicitud que tarda 28,2 minutos o más está entre el 5 % más lento.
:::

## Ejercicio 15. Prueba de selección

::: {custom-style="Enunciado"}
Las puntuaciones de una prueba de selección son normales con media 8,50 y desviación típica 1,25. a) Porcentaje con al menos 10 puntos. b) Puntuación que solo supera al 5 % más bajo. c) Entre qué puntuaciones está el 70 % central.
:::

X ~ N(8,5; 1,25).

a) P(X ≥ 10) = P(Z ≥ 1,2) = 1 − 0,8849 = **0,1151** → el **11,51 %**.

b) El 5 % más bajo está a la izquierda: z = −1,645. x = 8,5 − 1,645 · 1,25 = **6,44** puntos.

c) Si el 70 % está en el centro, quedan 15 % a cada lado. El valor de arriba deja el 85 % a su izquierda: en la tabla, lo más cercano a 0,85 es 0,8508 → z = 1,04. Entonces 8,5 ± 1,04 · 1,25 = 8,5 ± 1,3 → entre **7,2 y 9,8** puntos.

::: {custom-style="Resultado"}
**✅** El 11,5 % saca 10 o más. Solo el 5 % saca menos de 6,44. El 70 % central está entre 7,2 y 9,8.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** a) `=1-DISTR.NORM.N(10;8,5;1,25;VERDADERO)` → 0,1151. b) `=INV.NORM(0,05;8,5;1,25)` → 6,44. c) `=INV.NORM(0,15;8,5;1,25)` y `=INV.NORM(0,85;8,5;1,25)` → 7,20 y 9,80.
:::

## Ejercicio 16. Horas trabajadas

::: {custom-style="Enunciado"}
Las horas semanales en un área administrativa son normales con media 40 y desviación típica 5. a) Porcentaje que trabaja al menos 45 horas. b) Horas que hay que trabajar para que solo el 10 % trabaje menos. c) Entre qué horas está el 60 % central.
:::

X ~ N(40, 5).

a) P(X ≥ 45) = P(Z ≥ 1) = 1 − 0,8413 = **0,1587** → el **15,87 %**.

b) El 10 % más bajo: el z que deja el 90 % a la izquierda es 1,28; a la izquierda, −1,28. x = 40 − 1,28 · 5 = **33,6** horas.

c) 60 % central → 20 % a cada lado → busco 0,80 en la tabla: z = 0,84. 40 ± 0,84 · 5 = 40 ± 4,2 → entre **35,8 y 44,2** horas.

::: {custom-style="Resultado"}
**✅** El 15,9 % trabaja 45 horas o más; el 10 % trabaja menos de 33,6 horas; el 60 % central, entre 35,8 y 44,2.
:::

## Ejercicio 17. El tirador de triples

::: {custom-style="Enunciado"}
Un jugador acierta el 80 % de sus triples. ¿Probabilidad de que en un partido meta su primer triple al quinto intento? ¿Y al segundo?
:::

Geométrica con p = 0,8 y q = 0,2.

- Quinto intento = 4 fallos y un acierto: 0,2⁴ · 0,8 = **0,0013**.
- Segundo intento = 1 fallo y un acierto: 0,2 · 0,8 = **0,16**.

::: {custom-style="Resultado"}
**✅** Que tarde hasta el quinto intento es casi imposible (0,13 %). Al segundo: 16 %.
:::

## Ejercicio 18. Grupos de 4

::: {custom-style="Enunciado"}
Con 10 personas, ¿cuántos grupos de 4 se pueden formar?
:::

$$\binom{10}{4}=\frac{10\cdot 9\cdot 8\cdot 7}{4\cdot 3\cdot 2\cdot 1}=\mathbf{210}$$

## Ejercicio 19. Existencias en el almacén

::: {custom-style="Enunciado"}
La demanda semanal de un artículo es normal con media 100 y desviación típica 20. ¿Qué existencias hay que tener al principio de la semana para cubrir la demanda con una probabilidad del 95 %? ¿Y del 99 %?
:::

Hay que tener una cantidad x que la demanda **no supere** con probabilidad 0,95: P(X ≤ x) = 0,95.

- 95 %: z = 1,645 → x = 100 + 1,645 · 20 = 132,9 → **133** unidades.
- 99 %: z = 2,33 → x = 100 + 2,33 · 20 = 146,6 → **147** unidades.

::: {custom-style="Resultado"}
**✅** Con 133 unidades se cubre la demanda el 95 % de las semanas; con 147, el 99 %.
:::

::: {custom-style="Ojo"}
**⚠️ Redondea hacia arriba.** Son unidades enteras: si te quedas en 132, ya no llegas al 95 %.
:::

## Ejercicio 20. Votos del candidato A

::: {custom-style="Enunciado"}
El 40 % de los votantes prefiere al candidato A. En una población de 1600 votantes, ¿probabilidad de que A obtenga una proporción de votos de 0,4 como máximo?
:::

X = votos de A ~ Bi(1600; 0,4). Una proporción de 0,4 como máximo son, como mucho, 0,4 · 1600 = 640 votos. n es mucho mayor que 30 → aproximo por la normal:

- Media: 1600 · 0,4 = 640.
- Desviación típica: √(1600 · 0,4 · 0,6) = √384 = 19,6.

P(X ≤ 640) ≈ P(Z ≤ (640 − 640)/19,6) = P(Z ≤ 0) = **0,5**.

::: {custom-style="Resultado"}
**✅** La probabilidad es 0,5: 640 es justo la media, y la normal deja la mitad a cada lado.
:::

## Ejercicio 21. Huelgas en una fábrica

::: {custom-style="Enunciado"}
El número de huelgas al año sigue una Poisson de media 0,6. a) Probabilidad de al menos una huelga en un año. b) Probabilidad de al menos una huelga **cada año** durante 10 años. c) Probabilidad de que en la mitad de los años haya al menos una huelga.
:::

X ~ Poisson(0,6).

a) P(X ≥ 1) = 1 − P(X = 0) = 1 − e⁻⁰'⁶ = 1 − 0,5488 = **0,4512**.

b) Los años son independientes: hay que multiplicar diez veces. 0,4512¹⁰ = **0,00035**.

c) Ahora cada año es una prueba de Bernoulli con éxito "hay huelga" (p = 0,4512). Y = "años con huelga, de 10" ~ Bi(10; 0,4512). "La mitad" = 5:

P(Y = 5) = $\binom{10}{5}$ · 0,4512⁵ · 0,5488⁵ = 252 · 0,0187 · 0,0497 = **0,2346**.

::: {custom-style="Resultado"}
**✅** Un año con alguna huelga: 45 %. Huelga los diez años: casi imposible (0,035 %). Exactamente cinco años de diez: 23,5 %.
:::

::: {custom-style="Truco"}
**💡 Un modelo dentro de otro.** Este ejercicio junta dos: la Poisson da la p de cada año y la binomial cuenta cuántos años. Pasa a menudo: primero sacas una probabilidad y luego la usas como p de una binomial.
:::

## Ejercicio 22. Cotización en bolsa (uniforme)

::: {custom-style="Enunciado"}
La cotización de cierre de unas acciones es uniforme entre 12 y 15 euros. a) Probabilidad de que sea mayor que 13,82. b) De que esté entre 12,92 y 14,42.
:::

Uniforme en (12, 15): la anchura total es 3. Se divide el trozo que piden entre 3.

a) P(X > 13,82) = (15 − 13,82)/3 = 1,18/3 = **0,3933**.

b) P(12,92 < X < 14,42) = (14,42 − 12,92)/3 = 1,5/3 = **0,5**.

::: {custom-style="Resultado"}
**✅** Un 39,3 % de los días cierra por encima de 13,82 €; la mitad de los días, entre 12,92 y 14,42 €.
:::

## Ejercicio 23. Contestar un test al azar

::: {custom-style="Enunciado"}
Un test de 10 preguntas con 4 opciones cada una. Alguien contesta al azar. a) Probabilidad de acertar una pregunta concreta. b) De no acertar ninguna. c) De acertar alguna. d) De acertar al menos la mitad.
:::

a) Una de cuatro: **0,25**.

X = "aciertos" ~ Bi(10; 0,25).

b) P(X = 0) = 0,75¹⁰ = **0,0563**.

c) "Alguna" = al menos una = 1 − 0,0563 = **0,9437**.

d) "Al menos la mitad" = 5 o más: P(X ≥ 5) = P(5) + ... + P(10) = 0,0584 + 0,0162 + 0,0031 + 0,0004 + 0,0000 + 0,0000 = **0,0781**.

::: {custom-style="Resultado"}
**✅** Contestando al azar, solo hay un 7,8 % de probabilidad de acertar 5 o más de 10.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** d) `=1-DISTR.BINOM.N(4;10;0,25;VERDADERO)` → 0,0781.
:::

## Ejercicio 24. Graduarse en la universidad

::: {custom-style="Enunciado"}
La probabilidad de que un estudiante que entra en la universidad se gradúe es 0,6. Entre 5 alumnos elegidos al azar, probabilidad de que: a) ninguno se gradúe; b) al menos uno se gradúe; c) todos se gradúen.
:::

X ~ Bi(5; 0,6).

a) P(X = 0) = 0,4⁵ = **0,0102**.

b) P(X ≥ 1) = 1 − 0,0102 = **0,9898**.

c) P(X = 5) = 0,6⁵ = **0,0778**.

::: {custom-style="Resultado"}
**✅** Que no se gradúe ninguno: 1 %. Que se gradúe alguno: 99 %. Que se gradúen los cinco: 7,8 %.
:::

## Ejercicio 25. El inversor

::: {custom-style="Enunciado"}
El índice diario de unas acciones es normal con media 500 y desviación típica 25. Un inversor invierte si el índice está entre 525 y 575. a) Probabilidad de que un día invierta. b) Probabilidad de que, en 200 días, invierta como mucho 31 días.
:::

a) X ~ N(500, 25). P(525 < X < 575) = P(1 < Z < 3) = 0,9987 − 0,8413 = **0,1574**.

b) Cada día es una prueba con p = 0,1574. Y = "días que invierte, de 200" ~ Bi(200; 0,1574). n = 200 es mayor que 30 → aproximo por la normal:

- Media: 200 · 0,1574 = 31,48.
- Desviación típica: √(200 · 0,1574 · 0,8426) = √26,52 = 5,15.

P(Y ≤ 31) ≈ P(Z ≤ (31 − 31,48)/5,15) = P(Z ≤ −0,09) = 1 − 0,5359 = **0,4641**.

::: {custom-style="Resultado"}
**✅** Un día cualquiera invierte con probabilidad 0,157. En 200 días, invierte 31 días o menos con probabilidad 0,46 (con la aproximación normal).
:::

::: {custom-style="Otra"}
Con Excel, sin aproximar (`=DISTR.BINOM.N(31;200;0,1574;VERDADERO)`), sale 0,51. La diferencia viene de no usar la corrección de continuidad, que en este curso no se usa. En el examen, da el resultado con la normal, como en clase.
:::
