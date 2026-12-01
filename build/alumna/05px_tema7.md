# Tema 7. Introducción a la inferencia estadística

::: {custom-style="Idea"}
**🧠 La idea del tema.** Casi nunca se puede preguntar a **toda** la población (todos los empleados de un sector, todos los votantes). Se pregunta a una **muestra** y, con lo que sale, se dice algo de la población. Eso es la **inferencia**. Este tema tiene dos herramientas: el **intervalo de confianza** ("la media está, casi seguro, entre 7,2 y 8,1") y el **contraste de hipótesis** ("¿hay pruebas de que los salarios de Ventas son más altos?"). Todo se apoya en lo que ya sabes del Tema 6: la normal, su tabla y la t de Student.
:::

## 7.1. De la muestra a la población

Hasta ahora teníamos los datos y los resumíamos (Temas 1 a 4) o conocíamos el modelo y calculábamos probabilidades (Temas 5 y 6). Ahora es al revés: **tenemos una muestra y queremos saber cómo es la población**.

Lo que queremos conocer de la población se llama **parámetro** y no lo sabemos: la media μ, la varianza σ², la proporción p. Lo que calculamos con la muestra se llama **estimación**: la media de la muestra, x̄, o la proporción de la muestra, p̂ (se lee "p gorro").

Hay tres formas de usar la muestra:

| Herramienta | Qué da | Ejemplo |
|:---|:---|:---|
| **Estimación puntual** | Un solo número | "La proporción de votantes del partido es 0,5" |
| **Intervalo de confianza** | Un intervalo y lo seguros que estamos | "Está entre 0,4 y 0,6, con un 95 % de confianza" |
| **Contraste de hipótesis** | Una decisión: rechazar o no una afirmación | "Hay pruebas de que más del 40 % votará al candidato" |

**Ejemplo de clase.** Preguntamos a 12 personas si votarán a un partido (1 = sí, 0 = no): 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0. Hay 6 síes, así que la estimación puntual es p̂ = 6/12 = **0,5**. Si añadimos un margen de error y nos sale el intervalo (0,4; 0,6) al 95 %, decimos: con un 95 % de confianza, entre el 40 % y el 60 % de la población votará al partido.

## 7.2. Estimadores puntuales: media, varianza y proporción

Un **estimador** es la cuenta que hacemos con la muestra para aproximar el parámetro. Si cambiamos de muestra, cambia el resultado: por eso un estimador es una **variable aleatoria**.

| Lo que queremos saber (parámetro) | Lo calculamos con (estimador) |
|:---|:---|
| Media de la población, **μ** | Media de la muestra: x̄ = Σxᵢ / n |
| Varianza de la población, **σ²** | Varianza de la muestra: S² = Σ(xᵢ − x̄)² / **n** |
| | **Cuasivarianza** de la muestra: s² = Σ(xᵢ − x̄)² / **(n − 1)** |
| Proporción de la población, **p** | Proporción de la muestra: p̂ = número de "sí" / n |

**Ejemplo de clase.** Muestra de 10 valores: 521, 742, 593, 635, 788, 717, 606, 639, 666, 624. Se suman y se divide entre 10: x̄ = 6531 / 10 = **653,1**. Es nuestra estimación de la media de la población.

::: {custom-style="Ojo"}
**⚠️ Varianza o cuasivarianza: mira el de abajo.** Las dos se calculan igual, pero la **cuasivarianza divide entre n − 1**. En este tema, cuando no se conoce σ, se usa siempre la **cuasi**: su raíz, s, es la "cuasidesviación típica". Las letras cambian según el libro (S y s, o s y ŝ): fíjate en si divide entre n o entre n − 1.
:::

**Ejemplo con números pequeños.** Datos 2, 4, 6. Media 4. Desviaciones al cuadrado: 4, 0, 4, que suman 8. Varianza: 8/3 = 2,67. Cuasivarianza: 8/2 = **4**, y s = 2.

::: {custom-style="Excel"}
**🖥️ En Excel.** Media: `=PROMEDIO(A2:A11)`. Cuasivarianza: `=VAR.S(A2:A11)`; cuasidesviación típica: `=DESVEST.M(A2:A11)`. Varianza (dividiendo entre n): `=VAR.P(A2:A11)` y `=DESVEST.P(A2:A11)`. Truco para recordarlo: **M de muestra = cuasi** (n − 1).
:::

::: {custom-style="Mano"}
**✍️ Con la calculadora.** En el modo estadístico (STAT), la calculadora da dos desviaciones: **σx** (divide entre n) y **sx** (divide entre n − 1). Para este tema, casi siempre **sx**.
:::

## 7.3. Qué es un intervalo de confianza

Un solo número casi nunca acierta exacto. Un **intervalo de confianza** (IC) da un rango y dice **cómo de seguros** estamos de que el valor de la población está dentro. Esa seguridad es el **nivel de confianza**, 1 − α: normalmente 90 %, 95 % o 99 %.

Todos los intervalos de este tema tienen la misma forma:

$$\text{estimación} \;\pm\; \text{(valor de la tabla)} \times \text{(error típico)}$$

Lo que va detrás del ± es el **margen de error**. El intervalo va desde la estimación menos el margen (**límite inferior**, o "estimación por defecto") hasta la estimación más el margen (**límite superior**, o "estimación por exceso").

### Qué significa "95 % de confianza"

Si sacáramos muchas muestras y con cada una hiciéramos su intervalo, **el 95 % de esos intervalos atraparía el valor real**. El nuestro es uno de ellos. No sabemos si es de los que aciertan, pero sabemos que acierta el 95 % de las veces.

![Veinte muestras, veinte intervalos: casi todos contienen el valor real](img/t7_intervalos.svg){width=60%}

### Qué hace que el intervalo sea más ancho o más estrecho

- **Más confianza → más ancho.** Para estar más seguros, hay que abarcar más. Un 99 % es más ancho que un 95 %.
- **Muestra más grande → más estrecho.** Con más datos, más precisión (n va dividiendo en el margen).
- **Menos variabilidad (σ más pequeña) → más estrecho.**

### α, α/2 y 1 − α/2: de dónde sale el número de la tabla

La confianza 1 − α va **en el centro** de la campana. Lo que sobra, α, se reparte **a partes iguales en las dos colas**: α/2 en cada una. El valor de la tabla es el que deja **1 − α/2** a su izquierda.

![El 95 % en el centro y el 2,5 % en cada cola](img/t7_alfa.svg){width=60%}

| Confianza (1 − α) | α | α/2 | Buscas en la tabla | z |
|:---|---:|---:|---:|---:|
| 90 % | 0,10 | 0,05 | 0,95 | **1,645** |
| 95 % | 0,05 | 0,025 | 0,975 | **1,96** |
| 99 % | 0,01 | 0,005 | 0,995 | **2,575** |

::: {custom-style="Truco"}
**💡 Apréndete esta tabla de memoria.** Son tres números: **1,645, 1,96 y 2,575**. Salen en casi todos los ejercicios con la normal. (Con la tabla de la normal, 0,995 queda entre 2,57 y 2,58; los apuntes usan 2,575 y Excel da 2,576. Las dos valen.)
:::

## 7.4. La tabla de la t de Student

Cuando **no conocemos σ** y usamos la de la muestra, s, el valor de la tabla no sale de la normal sino de la **t de Student** (Tema 6). Es una campana parecida a la normal pero con las colas más gruesas, y su forma depende de los **grados de libertad**.

La tabla tiene una **fila por cada grado de libertad** (n en la tabla) y una **columna por cada probabilidad a la izquierda** (α en la tabla). Por ejemplo, con 9 grados de libertad y 0,975: fila 9, columna 0,975 → **2,262**.

::: {.ttable}
| g.l. | 0,90 | 0,95 | 0,975 | 0,99 | 0,995 |
|:---|---:|---:|---:|---:|---:|
| **1** | 3,078 | 6,314 | 12,706 | 31,821 | 63,657 |
| **2** | 1,886 | 2,920 | 4,303 | 6,965 | 9,925 |
| **3** | 1,638 | 2,353 | 3,182 | 4,541 | 5,841 |
| **4** | 1,533 | 2,132 | 2,776 | 3,747 | 4,604 |
| **5** | 1,476 | 2,015 | 2,571 | 3,365 | 4,032 |
| **6** | 1,440 | 1,943 | 2,447 | 3,143 | 3,707 |
| **7** | 1,415 | 1,895 | 2,365 | 2,998 | 3,499 |
| **8** | 1,397 | 1,860 | 2,306 | 2,896 | 3,355 |
| **9** | 1,383 | 1,833 | 2,262 | 2,821 | 3,250 |
| **10** | 1,372 | 1,812 | 2,228 | 2,764 | 3,169 |
| **11** | 1,363 | 1,796 | 2,201 | 2,718 | 3,106 |
| **12** | 1,356 | 1,782 | 2,179 | 2,681 | 3,055 |
| **13** | 1,350 | 1,771 | 2,160 | 2,650 | 3,012 |
| **14** | 1,345 | 1,761 | 2,145 | 2,624 | 2,977 |
| **15** | 1,341 | 1,753 | 2,131 | 2,602 | 2,947 |
| **16** | 1,337 | 1,746 | 2,120 | 2,583 | 2,921 |
| **17** | 1,333 | 1,740 | 2,110 | 2,567 | 2,898 |
| **18** | 1,330 | 1,734 | 2,101 | 2,552 | 2,878 |
| **19** | 1,328 | 1,729 | 2,093 | 2,539 | 2,861 |
| **20** | 1,325 | 1,725 | 2,086 | 2,528 | 2,845 |
| **21** | 1,323 | 1,721 | 2,080 | 2,518 | 2,831 |
| **22** | 1,321 | 1,717 | 2,074 | 2,508 | 2,819 |
| **23** | 1,319 | 1,714 | 2,069 | 2,500 | 2,807 |
| **24** | 1,318 | 1,711 | 2,064 | 2,492 | 2,797 |
| **25** | 1,316 | 1,708 | 2,060 | 2,485 | 2,787 |
| **26** | 1,315 | 1,706 | 2,056 | 2,479 | 2,779 |
| **27** | 1,314 | 1,703 | 2,052 | 2,473 | 2,771 |
| **28** | 1,313 | 1,701 | 2,048 | 2,467 | 2,763 |
| **29** | 1,311 | 1,699 | 2,045 | 2,462 | 2,756 |
| **30** | 1,310 | 1,697 | 2,042 | 2,457 | 2,750 |
| **∞** | 1,282 | 1,645 | 1,960 | 2,326 | 2,576 |
:::

::: {custom-style="Ojo"}
**⚠️ Los grados de libertad no son n.** Para una media son **n − 1**: con 10 datos, se mira la fila 9. Para dos medias con varianzas iguales son **n₁ + n₂ − 2**.
:::

**El ejercicio de los apuntes.** La última fila (Inf, infinitos grados de libertad) coincide con la normal: 1,282; 1,645; 1,960; 2,326; 2,576. Compruébalo en la tabla de la normal (6.11): 0,8997 está en z = 1,28; 0,95 entre 1,64 y 1,65; 0,975 en 1,96; 0,99 en 2,33; 0,995 entre 2,57 y 2,58. Con muestras muy grandes, la t y la normal son lo mismo.

::: {custom-style="Excel"}
**🖥️ En Excel.** `=INV.T(0,975;9)` → 2,262. Para la normal: `=INV.NORM.ESTAND(0,975)` → 1,96. En el archivo de clase sale `NORMSINV`, que es el nombre antiguo de la misma función.
:::

## 7.5. Intervalo para la media con σ conocida

Si la desviación típica de la población, σ, **se conoce** (por ejemplo, porque es "histórica"), y la variable es normal:

$$IC_{1-\alpha}(\mu)=\left(\bar{x}\;\pm\; z_{1-\alpha/2}\cdot\frac{\sigma}{\sqrt{n}}\right)$$

El trozo σ/√n se llama **error típico** de la media: cuánto se mueve x̄ de una muestra a otra.

**Ejemplo de clase.** Las horas extra mensuales son normales con σ = 3 horas. En una muestra de n = 50 empleados, x̄ = 8,4 horas. Intervalos al 90 %, 95 % y 99 %.

Primero el error típico, que es el mismo para los tres: 3 / √50 = 3 / 7,071 = **0,4243**.

| Confianza | z | Margen = z · 0,4243 | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,645 | 0,6979 | (8,4 − 0,6979; 8,4 + 0,6979) = **(7,70; 9,10)** |
| 95 % | 1,96 | 0,8316 | **(7,57; 9,23)** |
| 99 % | 2,575 | 1,0925 | **(7,31; 9,49)** |

![Los tres intervalos del ejemplo: cada uno contiene al anterior](img/t7_tres_ic.svg){width=60%}

Con un 95 % de confianza, la media de horas extra de toda la plantilla está entre 7,57 y 9,23 horas al mes.

::: {custom-style="Ojo"}
**⚠️ Errata de los apuntes.** En el intervalo del 95 % pone (7,5684; 9,0979). El límite de arriba está copiado del 90 %: el bueno es 8,4 + 0,8316 = **9,2316**. Se ve enseguida porque el intervalo tiene que ser simétrico alrededor de 8,4.
:::

::: {custom-style="Mano"}
**✍️ A mano: tres pasos siempre iguales.** 1) Calcula el error típico (σ/√n). 2) Multiplícalo por el valor de la tabla: ese es el margen. 3) Súmalo y réstalo a la media. Comprueba al final que la media queda **justo en el centro**.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** El margen sale directo con `=INTERVALO.CONFIANZA.NORM(α;σ;n)`: `=INTERVALO.CONFIANZA.NORM(0,05;3;50)` → 0,8315. Luego `=8,4-margen` y `=8,4+margen`.
:::

### ¿Cuántos datos necesito? El tamaño de muestra

Si queremos que el margen de error no pase de una cantidad E, se despeja n de "margen = z · σ/√n":

$$n \;\geq\; \left(\frac{z_{1-\alpha/2}\cdot\sigma}{E}\right)^2$$

y se **redondea siempre hacia arriba** (n son personas o botellas: no puede ser 95,7).

**Ejemplo.** σ = 3 horas. ¿Cuántos empleados hacen falta para que, al 95 %, el margen sea como mucho 0,5 horas? (1,96 · 3 / 0,5)² = 11,76² = 138,3 → **139 empleados**.

## 7.6. Intervalo para la media con σ desconocida

Lo normal es **no conocer σ**. Entonces se usa la cuasidesviación típica de la muestra, s, y el valor de la **t de Student con n − 1 grados de libertad**:

$$IC_{1-\alpha}(\mu)=\left(\bar{x}\;\pm\; t_{n-1,\;1-\alpha/2}\cdot\frac{s}{\sqrt{n}}\right)$$

Es la misma fórmula de antes cambiando σ por s y z por t.

**Ejemplo de clase.** Satisfacción laboral (de 0 a 10) de 10 empleados: 7,8; 8,5; 6,9; 7,2; 8,1; 7,6; 7,9; 6,8; 8,3; 7,4.

- Media: 76,5 / 10 = **7,65**.
- Cuasidesviación típica: s = **0,576** (con la calculadora, sx; en Excel, `=DESVEST.M`).
- Error típico: 0,576 / √10 = 0,576 / 3,162 = **0,1821**.
- Grados de libertad: 10 − 1 = 9.

| Confianza | t con 9 g.l. | Margen = t · 0,1821 | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,833 | 0,3339 | **(7,32; 7,98)** |
| 95 % | 2,262 | 0,4120 | **(7,24; 8,06)** |
| 99 % | 3,250 | 0,5920 | **(7,06; 8,24)** |

Con un 95 % de confianza, la satisfacción media de toda la plantilla está entre 7,24 y 8,06 puntos.

::: {custom-style="Truco"}
**💡 ¿z o t? Una sola pregunta.** ¿Te dan la desviación típica **de la población** ("histórica", "se sabe que", "σ")? → **z**. ¿Solo tienes los datos de la muestra o te dan s ("cuasidesviación", "desviación de la muestra")? → **t**, con n − 1 grados de libertad.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=INTERVALO.CONFIANZA.T(0,05;DESVEST.M(A2:A11);10)` → 0,412, el margen del 95 %.
:::

## 7.7. Intervalo para la diferencia de dos medias

Para **comparar dos grupos** (dos máquinas, dos equipos, dos ciudades) se hace un intervalo para la **diferencia** de sus medias, μ₁ − μ₂. La clave está en mirar si el **0** queda dentro:

- Si el intervalo tiene **los dos extremos positivos**, la media del grupo 1 es mayor.
- Si tiene **los dos negativos**, la del grupo 2 es mayor.
- Si **contiene el 0** (un extremo negativo y otro positivo), no podemos decir que sean distintas.

### Con las dos varianzas conocidas

$$IC_{1-\alpha}(\mu_1-\mu_2)=\left((\bar{x}_1-\bar{x}_2)\;\pm\; z_{1-\alpha/2}\cdot\sqrt{\frac{\sigma_1^2}{n_1}+\frac{\sigma_2^2}{n_2}}\right)$$

**Ejemplo de clase.** Dos máquinas. Máquina 1: n₁ = 40 piezas, media 105, σ₁ = 8. Máquina 2: n₂ = 35, media 98, σ₂ = 6.

- Diferencia de medias: 105 − 98 = **7**.
- Error típico: √(8²/40 + 6²/35) = √(1,6 + 1,0286) = √2,6286 = **1,6213**.

| Confianza | z | Margen | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,645 | 2,6670 | **(4,33; 9,67)** |
| 95 % | 1,96 | 3,1777 | **(3,82; 10,18)** |
| 99 % | 2,575 | 4,1748 | **(2,83; 11,17)** |

Los tres intervalos son **positivos**: el 0 no está dentro. La máquina 1 produce más de media que la 2.

::: {custom-style="Ojo"}
**⚠️ Errata de los apuntes.** En la lista de datos de la máquina 2 pone σ₁ = 6 y n₁ = 35. Son σ₂ y n₂. Las cuentas sí están bien.
:::

### Con varianzas desconocidas pero iguales

Si no conocemos las σ pero podemos suponer que son iguales, se juntan las dos cuasivarianzas en una sola, la **varianza combinada** $S_p^2$, y se usa la t con **n₁ + n₂ − 2** grados de libertad:

$$S_p^2=\frac{(n_1-1)\,s_1^2+(n_2-1)\,s_2^2}{n_1+n_2-2} \qquad IC_{1-\alpha}(\mu_1-\mu_2)=\left((\bar{x}_1-\bar{x}_2)\;\pm\; t_{n_1+n_2-2,\;1-\alpha/2}\cdot S_p\cdot\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}\right)$$

$S_p^2$ es una **media ponderada** de las dos cuasivarianzas: pesa más la del grupo con más datos.

**Ejemplo de clase.** Productividad de dos equipos.
Grupo A: 78, 82, 75, 80, 79, 77, 81, 76 (n = 8).
Grupo B: 72, 70, 74, 69, 71, 73, 68 (n = 7).

- Medias: A = 628 / 8 = **78,5**; B = 497 / 7 = **71**. Diferencia: **7,5**.
- Cuasivarianzas: $s_A^2$ = 42 / 7 = **6**; $s_B^2$ = 28 / 6 = **4,667**.
- Varianza combinada: $S_p^2$ = (7 · 6 + 6 · 4,667) / 13 = (42 + 28) / 13 = **5,385**, así que $S_p$ = 2,3205.
- Error típico: 2,3205 · √(1/8 + 1/7) = 2,3205 · 0,5175 = **1,2009**.
- Grados de libertad: 8 + 7 − 2 = **13**.

| Confianza | t con 13 g.l. | Margen | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,771 | 2,127 | **(5,37; 9,63)** |
| 95 % | 2,160 | 2,594 | **(4,91; 10,09)** |
| 99 % | 3,012 | 3,617 | **(3,88; 11,12)** |

Todos positivos: el grupo A tiene más productividad media que el B.

::: {custom-style="Ojo"}
**⚠️ Errata de los apuntes.** La fórmula escrita de $S_p^2$ pone 6² y 4,66², como si 6 y 4,66 fueran desviaciones. Son **cuasivarianzas** y van **sin elevar al cuadrado**: (7 · 6 + 6 · 4,667) / 13 = 5,38, que es el resultado que dan los apuntes. Al final, sus intervalos (5,374; 9,626), (4,905; 10,094) y (3,882; 11,117) se diferencian de estos en la tercera cifra decimal, porque redondean $S_p^2$ a 5,38.
:::

::: {custom-style="Mano"}
**✍️ A mano: una tabla de dos columnas.** Para cada grupo apunta n, media y cuasivarianza. Con eso ya tienes todo: diferencia de medias, $S_p^2$, grados de libertad y error típico. Haz las cuentas de cada grupo por separado y no mezcles los números.
:::

## 7.8. Intervalo para una proporción

Para una proporción (porcentaje de "sí"), la estimación es p̂ y su error típico es √(p̂(1 − p̂)/n). Se usa siempre la **z**:

$$IC_{1-\alpha}(p)=\left(\hat{p}\;\pm\; z_{1-\alpha/2}\cdot\sqrt{\frac{\hat{p}\,(1-\hat{p})}{n}}\right)$$

**Ejemplo de clase.** De 50 empleados, 34 prefieren la jornada híbrida. IC al 95 %.

- p̂ = 34 / 50 = **0,68**.
- Error típico: √(0,68 · 0,32 / 50) = √0,004352 = **0,066**.
- Margen: 1,96 · 0,066 = 0,1293.
- Intervalo: (0,68 − 0,1293; 0,68 + 0,1293) = **(0,5507; 0,8093)**.

Con un 95 % de confianza, entre el **55 % y el 81 %** de la plantilla prefiere la jornada híbrida.

En el archivo de Excel de clase el mismo ejemplo está hecho al **99 %**: con z = 2,576 sale **(0,5101; 0,8499)**. El ejercicio de clase pide cambiar la confianza a 0,95 y comprobar que sale el de arriba.

::: {custom-style="Excel"}
**🖥️ En Excel (como en el archivo de clase).** Confianza en C3 (0,95), α en C4 (`=1-C3`), 1 − α/2 en C5 (`=1-C4/2`), z en C6 (`=INV.NORM.ESTAND(C5)`), p̂ en C11 (`=34/50`) y n en C12 (50). Límites: `=C11-C6*RAIZ(C11*(1-C11)/C12)` y `=C11+C6*RAIZ(C11*(1-C11)/C12)`.
:::

::: {custom-style="Ojo"}
**⚠️ La proporción, en decimal.** 68 % se escribe 0,68 dentro de la fórmula. Si metes 68, la raíz sale imposible (68 · (1 − 68) es negativo).
:::

## 7.9. Qué es un contraste de hipótesis

Un **contraste de hipótesis** sirve para decidir si los datos **apoyan o no** una afirmación sobre la población. Funciona como un **juicio**:

- En un juicio, el acusado es **inocente hasta que se demuestre lo contrario**.
- En un contraste, la **hipótesis nula, H₀,** se da por buena **hasta que los datos demuestren lo contrario**.

Siempre hay dos hipótesis, y no son intercambiables:

- **H₀ (hipótesis nula):** la posición de partida. Siempre lleva el **igual**: "la media es 7", "las dos medias son iguales".
- **H₁ (hipótesis alternativa):** lo que queremos **probar**. Lleva **distinto, mayor que o menor que**.

### Cómo escribir H₁ a partir del enunciado

| El enunciado dice... | H₁ | Se lee | Tipo |
|:---|:---|:---|:---|
| "es **distinta** de 7", "**difiere**", "hay **diferencias**" | μ ≠ 7 | distinto de 7 | **Bilateral** (las dos colas) |
| "es **superior** a", "**mayor** que", "**más** de" | μ > 7 | mayor que 7 | **Unilateral** |
| "es **inferior** a", "**menor** que", "**menos** de" | μ < 7 | menor que 7 | **Unilateral** |

**Ejemplo.** "¿Hay evidencia de que más del 40 % votará al candidato?" → H₀: p = 0,4 frente a H₁: p > 0,4 (mayor que 0,4).

::: {custom-style="Truco"}
**💡 Lo que quieres demostrar va en H₁.** Igual que en un juicio la fiscalía tiene que probar la culpa, en un contraste los datos tienen que probar H₁. H₀ es "no pasa nada", "todo sigue igual", "no hay diferencia".
:::

Hay dos grandes tipos: los **paramétricos**, sobre un parámetro (una media, una proporción, una varianza), que son los que vemos, y los **no paramétricos**, sobre la forma de los datos (si son normales, si son independientes).

## 7.10. Los dos errores, α y el p-valor

### Los dos errores posibles

Al decidir con una muestra, podemos equivocarnos de dos formas:

| Decisión \\ Realidad | H₀ es verdad | H₀ es falsa |
|:---|:---|:---|
| **Rechazo H₀** | ❌ **Error tipo I** | ✅ Bien |
| **No rechazo H₀** | ✅ Bien | ❌ **Error tipo II** |

Con el juicio:

- **Error tipo I = condenar a un inocente.** Rechazar H₀ cuando era verdad. Se considera el más grave.
- **Error tipo II = absolver a un culpable.** No rechazar H₀ cuando era falsa.

Con una muestra fija, si bajas uno, sube el otro. **La única forma de bajar los dos a la vez es tomar una muestra más grande.**

### α, el nivel de significación

**α** es la probabilidad máxima de Error tipo I que aceptamos. Se fija **antes** de mirar los datos. Los valores habituales son 0,10, 0,05 y 0,01. **Si no dicen nada, α = 0,05.**

### El p-valor y la regla de decisión

El **p-valor** sale de los datos (en este curso te lo dan, o lo calcula un programa). Es la probabilidad de obtener un resultado tan raro como el de la muestra **si H₀ fuera verdad**. Siempre está entre 0 y 1.

- **p-valor pequeño** → lo que hemos visto sería muy raro si H₀ fuera verdad → **pruebas contra H₀**.
- **p-valor grande** → lo que hemos visto es normal con H₀ → **no hay pruebas** contra ella.

La regla es una sola. Compara el p-valor con α:

| Si... | Decisión |
|:---|:---|
| p-valor **menor o igual que** α | **Se rechaza H₀**: hay evidencia a favor de H₁ |
| p-valor **mayor que** α | **No se rechaza H₀**: no hay evidencia suficiente |

::: {custom-style="Truco"}
**💡 La frase para recordarlo.** "**Si el p es bajo, H₀ abajo.**" Un p-valor pequeño tumba a H₀.
:::

::: {custom-style="Ojo"}
**⚠️ "No rechazar" no es "demostrar".** Si no se rechaza H₀, **no** hemos probado que sea verdad: solo que no hay pruebas suficientes en contra. Igual que un "no culpable" no demuestra la inocencia. Escribe siempre "**no se rechaza H₀**", nunca "se acepta H₀ porque es verdad".
:::

Los p-valores entre 0,01 y 0,10 son una zona gris: según el α que se elija, se rechaza o no. En esos casos, los datos **no son concluyentes**, y lo prudente es tomar una muestra mayor.

### Cómo escribir la conclusión

Siempre con la misma plantilla, en tres frases:

1. **Compara:** "Como el p-valor (0,021) es menor que α (0,05)..."
2. **Decide:** "...se rechaza H₀."
3. **Explícalo con las palabras del enunciado:** "Hay evidencia estadística de que el salario medio de Ventas es mayor que el de Administración."

## 7.11. Contrastar con un intervalo de confianza

Un intervalo de confianza también sirve para decidir un contraste **bilateral** (con "distinto de"):

- **El valor de H₀ está dentro del intervalo** → no se rechaza H₀.
- **El valor de H₀ está fuera** → se rechaza H₀, con α = 1 − confianza (un IC del 95 % decide con α = 0,05).

Para comparar dos medias, el valor de H₀ es el **0** (que la diferencia sea 0 es que sean iguales).

![Si el 0 está dentro del intervalo, no hay pruebas de diferencia](img/t7_ic_contraste.svg){width=60%}

**Ejemplo de clase.** Un IC al 95 % para μ₁ − μ₂ es (2,3; 5,8). El 0 no está dentro: se rechaza H₀ al 5 %. Las medias son distintas (y la 1 es mayor, porque todo el intervalo es positivo).

::: {custom-style="Ojo"}
**⚠️ Solo para contrastes bilaterales.** Si H₁ dice "mayor que" o "menor que", el intervalo normal no sirve para decidir. Hay que usar el p-valor.
:::

## 7.12. Los contrastes de clase, uno a uno

En este curso no se calcula el estadístico de contraste: **te dan el p-valor** y hay que plantear las hipótesis, decidir y explicar.

### Una media (bilateral)

**Ejemplo de clase.** ¿La satisfacción media es **distinta** de 7? Muestra de 10 empleados: x̄ = 7,5; s = 0,366; p-valor = 0,0064.

- H₀: μ = 7 frente a H₁: μ ≠ 7 (distinta de 7).
- 0,0064 es menor que 0,05 → **se rechaza H₀**.
- Hay evidencia de que la satisfacción media es distinta de 7.
- Con el intervalo: los apuntes dan IC al 95 % = (7,12; 7,88). El 7 no está dentro → misma decisión.

::: {custom-style="Ojo"}
**⚠️ Los números de este ejemplo no cuadran entre sí.** Con x̄ = 7,5, s = 0,366 y n = 10, el intervalo al 95 % sale 7,5 ± 2,262 · 0,366 / √10 = 7,5 ± 0,26 → **(7,24; 7,76)**, no (7,12; 7,88), y el p-valor sería todavía más pequeño que 0,0064. Seguramente el ejemplo mezcla datos de dos muestras. Da igual para lo importante: el 7 queda fuera del intervalo y el p-valor es menor que 0,05 en todos los casos, así que la decisión es la misma.
:::

### Diferencia de medias (unilateral)

**Ejemplo de clase.** ¿El salario medio de Ventas (12 empleados, 2850 €) es **superior** al de Administración (10 empleados, 2600 €)? p-valor = 0,021.

- H₀: μ_V − μ_A = 0 frente a H₁: μ_V − μ_A > 0 (es decir, μ_V mayor que μ_A).
- 0,021 es menor que 0,05 → **se rechaza H₀**.
- Hay evidencia de que en Ventas se cobra más de media. (Aquí no se puede usar el intervalo, porque el contraste es unilateral.)

### Diferencia de proporciones (bilateral)

**Ejemplo de clase.** ¿El porcentaje de satisfechos **difiere** entre Madrid (68 de 100) y Barcelona (46 de 80)? p-valor = 0,037.

- H₀: p_M − p_B = 0 frente a H₁: p_M − p_B ≠ 0.
- 0,037 es menor que 0,05 → **se rechaza H₀**. Las proporciones son distintas.

**El ejercicio de los apuntes.** ¿Y para saber si en Madrid hay **más** satisfechos que en Barcelona? H₀: p_M − p_B = 0 frente a **H₁: p_M − p_B > 0** (Madrid mayor que Barcelona). Es unilateral.

### Igualdad de varianzas

**Ejemplo de clase.** ¿La variabilidad de los salarios es distinta en Producción (12 empleados, s = 420) y Marketing (10 empleados, s = 300)? El estadístico sigue una **F de Fisher-Snedecor** con 11 y 9 grados de libertad. p-valor = 0,045.

- H₀: σ₁² = σ₂² frente a H₁: σ₁² ≠ σ₂².
- Con **α = 0,05**: 0,045 es menor que 0,05 → **se rechaza H₀**. Las varianzas son distintas.
- Con **α = 0,01**: 0,045 es mayor que 0,01 → **no se rechaza H₀**. No hay pruebas suficientes.

::: {custom-style="Idea"}
**🧠 Lo que enseña este último ejemplo.** **El mismo p-valor puede llevar a decisiones distintas** según el α. Con un α más pequeño (más exigente) hacen falta más pruebas para rechazar H₀. Por eso hay que fijar α **antes** de mirar los datos.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** Con los datos en dos columnas, el p-valor de la diferencia de medias sale con `=PRUEBA.T(rango1;rango2;colas;tipo)`: colas = 1 (unilateral) o 2 (bilateral); tipo = 2 (varianzas iguales). El de igualdad de varianzas, con `=PRUEBA.F.N(rango1;rango2)`.
:::

## 7.13. ¿Qué intervalo uso?

| Te piden un intervalo para... | Y te dan... | Fórmula | Valor de la tabla |
|:---|:---|:---|:---|
| Una **media** | σ de la población | x̄ ± z · σ/√n | z (normal) |
| Una **media** | Solo la muestra, o s | x̄ ± t · s/√n | t con n − 1 g.l. |
| Una **proporción** | Número de "sí" y n | p̂ ± z · √(p̂(1 − p̂)/n) | z (normal) |
| **Diferencia de medias** | σ₁ y σ₂ | (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂) | z (normal) |
| **Diferencia de medias** | s₁ y s₂, "varianzas iguales" | (x̄₁ − x̄₂) ± t · S_p · √(1/n₁ + 1/n₂) | t con n₁ + n₂ − 2 g.l. |

::: {custom-style="Truco"}
**💡 Tres preguntas en orden.** 1) ¿Media, proporción o diferencia? 2) ¿Conozco σ de la población? (sí → z; no → t). 3) ¿Qué confianza? → 1 − α/2 → la tabla.
:::

## ✔ Comprueba que sabes hacer (Tema 7)

- Distinguir parámetro (de la población) y estimación (de la muestra), y calcular x̄, la cuasivarianza y p̂.
- Pasar de la confianza a α, α/2 y 1 − α/2, y sacar z de la tabla de la normal o t de la tabla de la t.
- Elegir el intervalo correcto (z o t; una media, una proporción o una diferencia) y calcularlo.
- Explicar qué significa un intervalo al 95 % y qué lo hace más ancho o más estrecho.
- Calcular el tamaño de muestra necesario para un margen de error.
- Escribir H₀ y H₁ a partir del enunciado y decir si el contraste es bilateral o unilateral.
- Decidir con el p-valor y α, y escribir la conclusión con las palabras del enunciado.
- Decidir un contraste bilateral mirando si el valor de H₀ (o el 0) está dentro del intervalo.
- Explicar los errores de tipo I y II con el ejemplo del juicio.

# Boletín del Tema 7, resuelto

::: {custom-style="Idea"}
**🧠 Cómo usar este boletín.** En cada apartado, antes de calcular: ¿qué parámetro (media, proporción, diferencia)? ¿z o t? ¿qué confianza? Escríbelo en una línea y después haz la cuenta. Los apuntes dan las soluciones de los intervalos; aquí tienes el camino completo.
:::

## Ejercicio 1. Encuesta electoral

::: {custom-style="Enunciado"}
De 600 personas con derecho a voto, 270 dicen que apoyarán a un candidato. a) Intervalo de confianza al 95 % para la proporción de votantes que lo apoyan. b) ¿Hay evidencia de que la proporción de votantes a favor será superior al 40 %? Plantea el contraste e interpreta un p-valor de 0,0062 con α = 0,05.
:::

**a)** Intervalo para una **proporción** → z.

- p̂ = 270 / 600 = **0,45**.
- Error típico: √(0,45 · 0,55 / 600) = √0,0004125 = **0,0203**.
- Margen: 1,96 · 0,0203 = 0,0398.
- IC al 95 % = (0,45 − 0,0398; 0,45 + 0,0398) = **(0,4102; 0,4898)**.

Con un 95 % de confianza, entre el 41 % y el 49 % de los votantes apoya al candidato.

**b)** "Superior al 40 %" → unilateral. H₀: p = 0,4 frente a **H₁: p > 0,4** (mayor que 0,4). El p-valor (0,0062) es menor que α (0,05) → **se rechaza H₀**. Hay evidencia estadística de que más del 40 % de los votantes apoyará al candidato.

::: {custom-style="Otra"}
Los apuntes dan como solución (0,4106; 0,4899). La diferencia está en la cuarta cifra decimal: esa solución está calculada con otro método (el de Wilson, el que usa R por defecto). Con la fórmula del tema sale (0,4102; 0,4898). En el examen, la de la fórmula.
:::

## Ejercicio 2. Gasto en alimentación en dos ciudades

::: {custom-style="Enunciado"}
En dos ciudades se eligen 16 familias de cuatro personas y se anota su gasto semanal en alimentación. Ciudad 1: x̄₁ = 135, s₁ = 15. Ciudad 2: x̄₂ = 122, s₂ = 10 (cuasidesviaciones típicas). Poblaciones normales, independientes y con varianzas iguales. a) IC al 95 % para el gasto medio de la ciudad 1. b) IC al 90 % para la diferencia de gasto medio. ¿Se puede concluir que el gasto medio es igual en las dos ciudades?
:::

**a)** Una **media** sin σ de la población → **t** con 16 − 1 = 15 g.l. Al 95 % → columna 0,975: t = **2,131**.

- Error típico: 15 / √16 = 15 / 4 = **3,75**.
- Margen: 2,131 · 3,75 = 7,99.
- IC = (135 − 7,99; 135 + 7,99) = **(127,01; 142,99)**, aproximadamente **(127; 143)**.

**b)** **Diferencia de medias**, varianzas iguales y desconocidas → **t** con 16 + 16 − 2 = 30 g.l. Al 90 % → columna 0,95: t = **1,697**.

- Diferencia: 135 − 122 = **13**.
- Varianza combinada: $S_p^2$ = (15 · 15² + 15 · 10²) / 30 = (3375 + 1500) / 30 = **162,5** → $S_p$ = 12,748.
- Error típico: 12,748 · √(1/16 + 1/16) = 12,748 · 0,3536 = **4,507**.
- Margen: 1,697 · 4,507 = 7,65.
- IC = (13 − 7,65; 13 + 7,65) = **(5,35; 20,65)**.

El intervalo **no contiene el 0** (los dos extremos son positivos). **No** se puede concluir que el gasto sea igual: la ciudad 1 gasta más de media.

::: {custom-style="Ojo"}
**⚠️ Aquí s₁ y s₂ son desviaciones.** Por eso en $S_p^2$ sí se elevan al cuadrado: 15² = 225 y 10² = 100. Mira siempre si te dan la desviación (se eleva) o la varianza (no se eleva).
:::

## Ejercicio 3. Botellas de leche

::: {custom-style="Enunciado"}
Una denuncia dice que las botellas de 1 litro de una marca no tienen un litro. Se miden 25 botellas y la media es 995 cm³. a) Si la capacidad es normal con desviación típica 19, IC al 99 % para la capacidad media. b) ¿Cuántas botellas habría que medir, como mínimo, para que, con media 995 cm³ y un 99 % de confianza, se pudiera afirmar que el denunciante tenía razón?
:::

**a)** Una **media** con σ **conocida** (19) → **z** = 2,575.

- Error típico: 19 / √25 = 19 / 5 = **3,8**.
- Margen: 2,575 · 3,8 = 9,785.
- IC al 99 % = (995 − 9,785; 995 + 9,785) = **(985,21; 1004,79)**.

El intervalo **contiene el 1000**: con 25 botellas no se puede afirmar que la media sea menor que un litro.

**b)** El denunciante tendría razón si **todo** el intervalo quedara por debajo de 1000, es decir, si el límite de arriba fuera menor que 1000. Con media 995, eso pasa cuando el margen es menor que 5:

$$2{,}575\cdot\frac{19}{\sqrt{n}} < 5 \;\Rightarrow\; \sqrt{n} > \frac{2{,}575\cdot 19}{5}=9{,}785 \;\Rightarrow\; n > 95{,}75$$

Redondeando hacia arriba: **96 botellas**.

## Ejercicio 4. Latas de cerveza

::: {custom-style="Enunciado"}
El contenido de las latas es normal con desviación típica 0,03 litros. a) Con 25 latas se obtiene el intervalo (0,32; 0,34). ¿Qué nivel de confianza tiene? b) Se quiere un intervalo al 99 % con un margen de 0,03 litros como mucho a cada lado. ¿Cuántas latas hacen falta como mínimo?
:::

**a)** Este es **al revés**: conocemos el intervalo y buscamos la confianza.

- La media está en el centro: (0,32 + 0,34) / 2 = **0,33**. El margen es la mitad del ancho: (0,34 − 0,32) / 2 = **0,01**.
- Error típico: 0,03 / √25 = 0,03 / 5 = **0,006**.
- Margen = z · error típico → z = 0,01 / 0,006 = **1,67**.
- En la tabla, P(Z ≤ 1,67) = 0,9525. Eso es 1 − α/2, así que α/2 = 0,0475 y α = 0,095.
- Confianza: 1 − 0,095 = **0,905 → 90,5 %**.

(Los apuntes dan 90,4 %: es el mismo resultado sin redondear z a 1,67. Las dos respuestas valen.)

**b)** Tamaño de muestra con z = 2,575, σ = 0,03 y E = 0,03:

$$n \geq \left(\frac{2{,}575\cdot 0{,}03}{0{,}03}\right)^2 = 2{,}575^2 = 6{,}63$$

Redondeando hacia arriba: **7 latas**.

::: {custom-style="Mano"}
**✍️ Para sacar la confianza de un intervalo:** centro = media; mitad del ancho = margen; margen entre error típico = z; tabla → 1 − α/2; y de ahí la confianza: 1 − α = 2 · (tabla) − 1. Con 0,9525: 2 · 0,9525 − 1 = 0,905.
:::

## Ejercicio 5. Fumadores en el aeropuerto

::: {custom-style="Enunciado"}
De 5367 usuarios del aeropuerto de Peinador, 714 son fumadores. a) IC al 95 % para la proporción de fumadores. b) Escribe el contraste para saber si hay evidencia de que la proporción de fumadores es inferior al 15 %. Interpreta un p-valor de 0,00025.
:::

**a)** **Proporción** → z = 1,96.

- p̂ = 714 / 5367 = **0,1330**.
- Error típico: √(0,1330 · 0,8670 / 5367) = **0,004636**.
- Margen: 1,96 · 0,004636 = 0,0091.
- IC al 95 % = **(0,1239; 0,1421)**.

Con un 95 % de confianza, entre el 12,4 % y el 14,2 % de los usuarios fuma.

**b)** "Inferior al 15 %" → unilateral. H₀: p = 0,15 frente a **H₁: p < 0,15** (menor que 0,15). El p-valor (0,00025) es muchísimo menor que 0,05 (y que 0,01) → **se rechaza H₀**. Hay evidencia muy fuerte de que fuma menos del 15 % de los usuarios.

::: {custom-style="Otra"}
Como en el ejercicio 1, la solución de los apuntes, (0,1242; 0,1424), está hecha con el método de Wilson. Con la fórmula del tema sale (0,1239; 0,1421).
:::
