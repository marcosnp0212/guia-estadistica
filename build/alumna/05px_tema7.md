# Tema 7. Introducción a la inferencia estadística

::: {.video data-v="t7"}
:::

**De qué trata el tema.** Casi nunca se puede estudiar a toda la población (todos los empleados de un sector, todos los votantes). Se estudia una **muestra** y, a partir de ella, se extraen conclusiones sobre la población: eso es la **inferencia**. El tema tiene dos herramientas: el **intervalo de confianza** («la media está entre 7,2 y 8,1 con un 95 % de confianza») y el **contraste de hipótesis** («hay evidencia de que los salarios de Ventas son más altos»). Ambas se apoyan en la normal y la t de Student del Tema 6.

## 7.1. De la muestra a la población

**Parámetro y estimación.** Lo que se quiere conocer de la población se llama **parámetro** y es desconocido: la media μ, la varianza σ², la proporción p. Lo que se calcula con la muestra se llama **estimación**: la media muestral x̄ o la proporción muestral p̂ («p gorro»).

**Las tres herramientas.**

| Herramienta | Resultado | Ejemplo |
|:---|:---|:---|
| **Estimación puntual** | Un único valor | «La proporción de votantes del partido es 0,5» |
| **Intervalo de confianza** | Un intervalo y su nivel de confianza | «Entre 0,4 y 0,6, con un 95 % de confianza» |
| **Contraste de hipótesis** | Rechazar o no una afirmación | «Hay evidencia de que más del 40 % votará al candidato» |

**Ejemplo.** De 12 personas encuestadas (1 = votará al partido, 0 = no): 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0. Hay 6 respuestas afirmativas, así que p̂ = 6/12 = **0,5**. Si el intervalo de confianza al 95 % fuera (0,4; 0,6), la conclusión sería: con un 95 % de confianza, entre el 40 % y el 60 % de la población votará al partido.

## 7.2. Estimadores puntuales: media, varianza y proporción

**Qué es un estimador.** La fórmula que se aplica a la muestra para aproximar un parámetro. Como cada muestra da un resultado distinto, un estimador es una variable aleatoria.

| Parámetro (población) | Estimador (muestra) |
|:---|:---|
| Media **μ** | Media muestral: x̄ = Σxᵢ / n |
| Varianza **σ²** | Varianza muestral: S² = Σ(xᵢ − x̄)² / **n** |
| | **Cuasivarianza** muestral: s² = Σ(xᵢ − x̄)² / **(n − 1)** |
| Proporción **p** | Proporción muestral: p̂ = número de respuestas afirmativas / n |

**Ejemplo.** Muestra: 521, 742, 593, 635, 788, 717, 606, 639, 666, 624. x̄ = 6531/10 = **653,1**.

**Varianza y cuasivarianza.** Se calculan igual, pero la cuasivarianza divide entre n − 1. Con los datos 2, 4 y 6 (media 4), la suma de cuadrados de las desviaciones es 8: varianza 8/3 = 2,67; cuasivarianza 8/2 = **4**; cuasidesviación típica s = 2. Cuando no se conoce σ, en este tema se usa siempre la cuasivarianza.

**En Excel.** Media: `=PROMEDIO(A2:A11)`. Cuasivarianza: `=VAR.S(A2:A11)`. Cuasidesviación típica: `=DESVEST.M(A2:A11)`. Varianza y desviación dividiendo entre n: `=VAR.P` y `=DESVEST.P`. En la calculadora, en modo estadístico, **sx** divide entre n − 1 y **σx** entre n.

::: {custom-style="Ojo"}
**⚠️ La notación cambia según el texto** (S y s, o s y ŝ). Lo que distingue a la cuasivarianza es que divide entre n − 1.
:::

## 7.3. Qué es un intervalo de confianza

**Qué es.** Un intervalo que contiene el parámetro con un nivel de seguridad fijado: el **nivel de confianza**, 1 − α, normalmente 90 %, 95 % o 99 %.

**Fórmula general.** Todos los intervalos del tema tienen la misma estructura:

$$\text{estimación} \;\pm\; \text{(valor de la tabla)} \times \text{(error típico)}$$

El producto que sigue al ± es el **margen de error**. El intervalo va de la estimación menos el margen (**límite inferior**) a la estimación más el margen (**límite superior**).

### Qué significa "95 % de confianza"

Si se tomaran muchas muestras y con cada una se construyera un intervalo, el 95 % de esos intervalos contendría el valor real del parámetro. No se sabe si un intervalo concreto lo contiene, pero el método acierta en el 95 % de los casos.

![Veinte muestras y veinte intervalos: casi todos contienen el valor real](img/t7_intervalos.svg){width=60%}

### Qué hace que el intervalo sea más ancho o más estrecho

- **Mayor confianza → intervalo más ancho.**
- **Muestra más grande → intervalo más estrecho**, porque n divide en el error típico.
- **Menor variabilidad (σ menor) → intervalo más estrecho.**

### α, α/2 y 1 − α/2: de dónde sale el número de la tabla

La confianza 1 − α ocupa el centro de la campana. El resto, α, se reparte por igual entre las dos colas: α/2 en cada una. El valor de la tabla es el que deja **1 − α/2** a su izquierda.

![El 95 % en el centro y el 2,5 % en cada cola](img/t7_alfa.svg){width=60%}

| Confianza (1 − α) | α | α/2 | Se busca en la tabla | z |
|:---|---:|---:|---:|---:|
| 90 % | 0,10 | 0,05 | 0,95 | **1,645** |
| 95 % | 0,05 | 0,025 | 0,975 | **1,96** |
| 99 % | 0,01 | 0,005 | 0,995 | **2,575** |

Estos tres valores aparecen en casi todos los ejercicios. Para 0,995, la tabla de la normal da un valor entre 2,57 y 2,58: los apuntes usan 2,575 y Excel, 2,576. Ambos son válidos.

## 7.4. La tabla de la t de Student

**Cuándo se usa.** Cuando **no se conoce σ** y se sustituye por la cuasidesviación típica de la muestra, s, el valor de la tabla se toma de la **t de Student** en lugar de la normal. Es una campana similar a la normal, con colas más gruesas, y su forma depende de los **grados de libertad**.

**Cómo se lee.** Cada fila corresponde a unos grados de libertad (n en la tabla) y cada columna a una probabilidad acumulada a la izquierda (α en la tabla). Con 9 grados de libertad y 0,975: fila 9, columna 0,975 → **2,262**.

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

**Grados de libertad.** Para una media son **n − 1** (con 10 datos, fila 9). Para dos medias con varianzas iguales, **n₁ + n₂ − 2**.

**Ejercicio de los apuntes.** La última fila (infinitos grados de libertad) coincide con la normal: 1,282; 1,645; 1,960; 2,326; 2,576. Con muestras muy grandes, la t y la normal son equivalentes.

**En Excel.** `=INV.T(0,975;9)` → 2,262. Normal: `=INV.NORM.ESTAND(0,975)` → 1,96. En el archivo de clase aparece `NORMSINV`, nombre antiguo de la misma función.

## 7.5. Intervalo para la media con σ conocida

**Cuándo se usa.** La variable es normal y se conoce la desviación típica de la población (por ejemplo, porque es histórica).

**Fórmula.**

$$IC_{1-\alpha}(\mu)=\left(\bar{x}\;\pm\; z_{1-\alpha/2}\cdot\frac{\sigma}{\sqrt{n}}\right)$$

σ/√n es el **error típico** de la media: la variabilidad de x̄ de una muestra a otra.

**Ejemplo.** Horas extra mensuales: normales con σ = 3. En una muestra de 50 empleados, x̄ = 8,4. Error típico: 3/√50 = 3/7,071 = **0,4243**.

| Confianza | z | Margen = z · 0,4243 | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,645 | 0,6979 | **(7,70; 9,10)** |
| 95 % | 1,96 | 0,8316 | **(7,57; 9,23)** |
| 99 % | 2,575 | 1,0925 | **(7,31; 9,49)** |

![Los tres intervalos del ejemplo](img/t7_tres_ic.svg){width=60%}

Interpretación: con un 95 % de confianza, la media de horas extra de la plantilla está entre 7,57 y 9,23 horas al mes.

**Pasos para resolver un ejercicio.**

1. Calcular el error típico: σ/√n.
2. Margen de error: z · error típico.
3. Límites: x̄ menos el margen y x̄ más el margen. La media debe quedar en el centro.

**En Excel.** El margen se obtiene con `=INTERVALO.CONFIANZA.NORM(α;σ;n)`: `=INTERVALO.CONFIANZA.NORM(0,05;3;50)` → 0,8315.

::: {custom-style="Ojo"}
**⚠️ Errata de los apuntes.** El intervalo al 95 % aparece como (7,5684; 9,0979). El límite superior está copiado del 90 %; el correcto es 8,4 + 0,8316 = **9,2316**.
:::

### ¿Cuántos datos necesito? El tamaño de muestra

**Fórmula.** Para que el margen de error no supere un valor E, se despeja n:

$$n \;\geq\; \left(\frac{z_{1-\alpha/2}\cdot\sigma}{E}\right)^2$$

El resultado se **redondea siempre hacia arriba**, porque n es un número entero de observaciones.

**Ejemplo.** σ = 3 horas. Empleados necesarios para que, al 95 %, el margen sea de 0,5 horas como máximo: (1,96 · 3/0,5)² = 11,76² = 138,3 → **139 empleados**.

## 7.6. Intervalo para la media con σ desconocida

**Cuándo se usa.** Es el caso habitual: no se conoce σ. Se sustituye por la cuasidesviación típica s y se usa la **t de Student con n − 1 grados de libertad**.

**Fórmula.**

$$IC_{1-\alpha}(\mu)=\left(\bar{x}\;\pm\; t_{n-1,\;1-\alpha/2}\cdot\frac{s}{\sqrt{n}}\right)$$

**Ejemplo.** Satisfacción laboral (0 a 10) de 10 empleados: 7,8; 8,5; 6,9; 7,2; 8,1; 7,6; 7,9; 6,8; 8,3; 7,4.

- x̄ = 76,5/10 = **7,65**.
- s = **0,576** (calculadora: sx; Excel: `DESVEST.M`).
- Error típico: 0,576/√10 = 0,576/3,162 = **0,1821**.
- Grados de libertad: 10 − 1 = 9.

| Confianza | t con 9 g.l. | Margen = t · 0,1821 | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,833 | 0,3339 | **(7,32; 7,98)** |
| 95 % | 2,262 | 0,4120 | **(7,24; 8,06)** |
| 99 % | 3,250 | 0,5920 | **(7,06; 8,24)** |

Interpretación: con un 95 % de confianza, la satisfacción media de la plantilla está entre 7,24 y 8,06 puntos.

**Cómo elegir entre z y t.** Si el enunciado da la desviación típica **de la población** («histórica», «se sabe que», σ), se usa z. Si solo hay datos de la muestra o una cuasidesviación s, se usa t con n − 1 grados de libertad.

**En Excel.** `=INTERVALO.CONFIANZA.T(0,05;DESVEST.M(A2:A11);10)` → 0,412, el margen al 95 %.

## 7.7. Intervalo para la diferencia de dos medias

**No entra en el examen del 7 de diciembre** (es el apartado 4.3 de los apuntes). Se deja aquí por si se necesita más adelante.

**Cuándo se usa.** Para comparar dos grupos (dos máquinas, dos equipos, dos ciudades). Se construye un intervalo para μ₁ − μ₂.

**Cómo se interpreta.** Lo decisivo es la posición del 0:

- Los dos límites positivos: la media del grupo 1 es mayor.
- Los dos límites negativos: la media del grupo 2 es mayor.
- El intervalo contiene el 0: no hay evidencia de que las medias sean distintas.

### Con las dos varianzas conocidas

$$IC_{1-\alpha}(\mu_1-\mu_2)=\left((\bar{x}_1-\bar{x}_2)\;\pm\; z_{1-\alpha/2}\cdot\sqrt{\frac{\sigma_1^2}{n_1}+\frac{\sigma_2^2}{n_2}}\right)$$

**Ejemplo.** Máquina 1: n₁ = 40, media 105, σ₁ = 8. Máquina 2: n₂ = 35, media 98, σ₂ = 6.

- Diferencia de medias: 105 − 98 = **7**.
- Error típico: √(64/40 + 36/35) = √(1,6 + 1,0286) = √2,6286 = **1,6213**.

| Confianza | z | Margen | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,645 | 2,6670 | **(4,33; 9,67)** |
| 95 % | 1,96 | 3,1777 | **(3,82; 10,18)** |
| 99 % | 2,575 | 4,1748 | **(2,83; 11,17)** |

Los tres intervalos son positivos: la máquina 1 produce más de media. (En los apuntes, los datos de la máquina 2 aparecen como σ₁ y n₁; son σ₂ y n₂.)

### Con varianzas desconocidas pero iguales

Si las varianzas son desconocidas pero se suponen iguales, las dos cuasivarianzas se combinan en la **varianza combinada** $S_p^2$ y se usa la t con **n₁ + n₂ − 2** grados de libertad:

$$S_p^2=\frac{(n_1-1)\,s_1^2+(n_2-1)\,s_2^2}{n_1+n_2-2} \qquad IC_{1-\alpha}(\mu_1-\mu_2)=\left((\bar{x}_1-\bar{x}_2)\;\pm\; t_{n_1+n_2-2,\;1-\alpha/2}\cdot S_p\cdot\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}\right)$$

$S_p^2$ es una media ponderada de las dos cuasivarianzas: pesa más la del grupo con más datos.

**Ejemplo.** Productividad de dos equipos. Grupo A: 78, 82, 75, 80, 79, 77, 81, 76 (n = 8). Grupo B: 72, 70, 74, 69, 71, 73, 68 (n = 7).

- Medias: A = 628/8 = **78,5**; B = 497/7 = **71**. Diferencia: **7,5**.
- Cuasivarianzas: $s_A^2$ = 42/7 = **6**; $s_B^2$ = 28/6 = **4,667**.
- Varianza combinada: $S_p^2$ = (7 · 6 + 6 · 4,667)/13 = 70/13 = **5,385**; $S_p$ = 2,3205.
- Error típico: 2,3205 · √(1/8 + 1/7) = 2,3205 · 0,5175 = **1,2009**.
- Grados de libertad: 8 + 7 − 2 = **13**.

| Confianza | t con 13 g.l. | Margen | Intervalo |
|:---|---:|---:|:---|
| 90 % | 1,771 | 2,127 | **(5,37; 9,63)** |
| 95 % | 2,160 | 2,594 | **(4,91; 10,09)** |
| 99 % | 3,012 | 3,617 | **(3,88; 11,12)** |

Todos los intervalos son positivos: el grupo A tiene mayor productividad media. (Los apuntes redondean $S_p^2$ a 5,38 y obtienen intervalos que difieren en la tercera cifra decimal.)

**Pasos para resolver un ejercicio.**

1. Para cada grupo: n, media y cuasivarianza.
2. Diferencia de medias.
3. $S_p^2$ (o, si se conocen las varianzas, el error típico con σ₁² y σ₂²).
4. Valor de la tabla: z, o t con n₁ + n₂ − 2 grados de libertad.
5. Margen, límites y posición del 0.

::: {custom-style="Ojo"}
**⚠️ Cuasivarianza o desviación.** En $S_p^2$, las cuasivarianzas se usan tal cual; si el enunciado da desviaciones, se elevan al cuadrado. La fórmula escrita en los apuntes eleva 6 y 4,66 al cuadrado, pero son cuasivarianzas; el resultado que dan (5,38) es el correcto.
:::

## 7.8. Intervalo para una proporción

**Fórmula.** La estimación es p̂ y su error típico, √(p̂(1 − p̂)/n). Se usa siempre z:

$$IC_{1-\alpha}(p)=\left(\hat{p}\;\pm\; z_{1-\alpha/2}\cdot\sqrt{\frac{\hat{p}\,(1-\hat{p})}{n}}\right)$$

**Ejemplo.** De 50 empleados, 34 prefieren la jornada híbrida. IC al 95 %:

- p̂ = 34/50 = **0,68**.
- Error típico: √(0,68 · 0,32/50) = √0,004352 = **0,066**.
- Margen: 1,96 · 0,066 = 0,1293.
- Intervalo: **(0,5507; 0,8093)**.

Interpretación: con un 95 % de confianza, entre el **55 % y el 81 %** de la plantilla prefiere la jornada híbrida.

En el archivo de Excel de clase el mismo ejemplo está al **99 %** (z = 2,576): **(0,5101; 0,8499)**. El ejercicio de clase pide cambiar la confianza a 0,95 y comprobar el resultado anterior.

**En Excel (archivo de clase).** Confianza en C3 (0,95); α en C4: `=1-C3`; 1 − α/2 en C5: `=1-C4/2`; z en C6: `=INV.NORM.ESTAND(C5)`; p̂ en C11: `=34/50`; n en C12: 50. Límites: `=C11-C6*RAIZ(C11*(1-C11)/C12)` y `=C11+C6*RAIZ(C11*(1-C11)/C12)`.

::: {custom-style="Ojo"}
**⚠️ La proporción se escribe en decimal** (0,68, no 68). Con 68, el producto p̂(1 − p̂) es negativo y la raíz no existe.
:::

## 7.9. Qué es un contraste de hipótesis

**Qué es.** Un procedimiento para decidir si los datos **apoyan o no** una afirmación sobre la población. Su lógica es la de un juicio: el acusado es inocente mientras no se demuestre lo contrario; en un contraste, la **hipótesis nula H₀** se mantiene mientras los datos no aporten evidencia en su contra.

**Las dos hipótesis.**

- **H₀ (hipótesis nula):** la posición de partida. Siempre contiene la igualdad: «la media es 7», «las dos medias son iguales».
- **H₁ (hipótesis alternativa):** lo que se quiere demostrar. Contiene «distinto de», «mayor que» o «menor que».

### Cómo escribir H₁ a partir del enunciado

| El enunciado dice | H₁ | Se lee | Tipo |
|:---|:---|:---|:---|
| «es **distinta** de 7», «**difiere**», «hay **diferencias**» | μ ≠ 7 | distinto de 7 | **Bilateral** |
| «es **superior** a», «**mayor** que», «**más** de» | μ > 7 | mayor que 7 | **Unilateral** |
| «es **inferior** a», «**menor** que», «**menos** de» | μ < 7 | menor que 7 | **Unilateral** |

**Ejemplo.** «¿Hay evidencia de que más del 40 % votará al candidato?» → H₀: p = 0,4 frente a H₁: p > 0,4 (mayor que 0,4).

**Regla.** Lo que se quiere demostrar va en H₁. H₀ es la ausencia de efecto o de diferencia.

**Tipos de contraste.** Los **paramétricos** se refieren a un parámetro (media, proporción, varianza) y son los que se estudian en este tema. Los **no paramétricos** se refieren a la forma de la distribución (normalidad, independencia).

## 7.10. Los dos errores, α y el p-valor

### Los dos errores posibles

| Decisión \\ Realidad | H₀ verdadera | H₀ falsa |
|:---|:---|:---|
| **Rechazar H₀** | ❌ **Error tipo I** | ✅ Correcto |
| **No rechazar H₀** | ✅ Correcto | ❌ **Error tipo II** |

En términos del juicio: el **error tipo I** equivale a condenar a un inocente (rechazar H₀ siendo verdadera) y se considera el más grave; el **error tipo II**, a absolver a un culpable (no rechazar H₀ siendo falsa).

Con un tamaño de muestra fijo, reducir uno aumenta el otro. **Solo aumentando el tamaño de la muestra se reducen ambos.**

### α, el nivel de significación

**α** es la probabilidad máxima de error tipo I que se acepta. Se fija **antes** de analizar los datos. Valores habituales: 0,10, 0,05 y 0,01. **Si el enunciado no lo indica, α = 0,05.**

### El p-valor y la regla de decisión

**Qué es el p-valor.** La probabilidad de obtener un resultado tan extremo como el de la muestra **si H₀ fuera verdadera**. Siempre está entre 0 y 1. En este curso, el p-valor lo da el enunciado (o un programa).

- p-valor pequeño: el resultado sería muy improbable si H₀ fuera cierta → evidencia contra H₀.
- p-valor grande: el resultado es compatible con H₀ → no hay evidencia contra ella.

**Regla de decisión.**

| Si el p-valor… | Decisión |
|:---|:---|
| es **menor o igual que** α | **Se rechaza H₀**: hay evidencia a favor de H₁ |
| es **mayor que** α | **No se rechaza H₀**: no hay evidencia suficiente |

Los p-valores entre 0,01 y 0,10 son poco concluyentes: la decisión depende del α elegido. En esos casos conviene aumentar la muestra.

### Cómo escribir la conclusión

1. **Comparar:** «Como el p-valor (0,021) es menor que α (0,05)…».
2. **Decidir:** «…se rechaza H₀».
3. **Interpretar en el contexto del enunciado:** «Hay evidencia estadística de que el salario medio de Ventas es mayor que el de Administración».

::: {custom-style="Ojo"}
**⚠️ No rechazar H₀ no demuestra que sea verdadera**, solo que no hay evidencia suficiente en su contra (como un veredicto de «no culpable»). La conclusión se redacta como «no se rechaza H₀», nunca como «se acepta H₀».
:::

## 7.11. Contrastar con un intervalo de confianza

**Qué es.** Un intervalo de confianza permite resolver un contraste **bilateral** (con «distinto de»):

- El valor de H₀ está **dentro** del intervalo → no se rechaza H₀.
- El valor de H₀ está **fuera** → se rechaza H₀, con α = 1 − confianza (un IC al 95 % decide con α = 0,05).

En la comparación de dos medias, el valor de H₀ es el **0** (diferencia nula).

![Si el 0 está dentro del intervalo, no hay evidencia de diferencia](img/t7_ic_contraste.svg){width=60%}

**Ejemplo.** IC al 95 % para μ₁ − μ₂ = (2,3; 5,8). El 0 queda fuera: se rechaza H₀ al 5 %. Las medias son distintas y la del grupo 1 es mayor (todo el intervalo es positivo).

::: {custom-style="Ojo"}
**⚠️ Solo para contrastes bilaterales.** Si H₁ es «mayor que» o «menor que», la decisión se toma con el p-valor.
:::

## 7.12. Los contrastes de clase, uno a uno

En este curso no se calcula el estadístico de contraste: el enunciado da el **p-valor**, y hay que plantear las hipótesis, decidir e interpretar.

### Una media (bilateral)

**Ejemplo.** ¿La satisfacción media es **distinta** de 7? Muestra de 10 empleados: x̄ = 7,5; s = 0,366; p-valor = 0,0064.

- H₀: μ = 7 frente a H₁: μ ≠ 7 (distinta de 7).
- 0,0064 es menor que 0,05 → **se rechaza H₀**.
- Conclusión: hay evidencia de que la satisfacción media es distinta de 7.
- Con el intervalo: los apuntes dan IC al 95 % = (7,12; 7,88). El 7 queda fuera → misma decisión.

**Nota.** Los datos de este ejemplo no son coherentes entre sí: con x̄ = 7,5, s = 0,366 y n = 10, el intervalo al 95 % es 7,5 ± 2,262 · 0,366/√10 = **(7,24; 7,76)** y el p-valor sería menor que 0,0064. La decisión no cambia.

### Diferencia de medias (unilateral)

**Ejemplo.** ¿El salario medio de Ventas (12 empleados, 2850 €) es **superior** al de Administración (10 empleados, 2600 €)? p-valor = 0,021.

- H₀: μ_V − μ_A = 0 frente a H₁: μ_V − μ_A > 0 (μ_V mayor que μ_A).
- 0,021 es menor que 0,05 → **se rechaza H₀**.
- Conclusión: hay evidencia de que el salario medio de Ventas es mayor. Al ser unilateral, no se puede resolver con el intervalo.

### Diferencia de proporciones (bilateral)

**Ejemplo.** ¿El porcentaje de satisfechos **difiere** entre Madrid (68 de 100) y Barcelona (46 de 80)? p-valor = 0,037.

- H₀: p_M − p_B = 0 frente a H₁: p_M − p_B ≠ 0.
- 0,037 es menor que 0,05 → **se rechaza H₀**: las proporciones son distintas.

**Ejercicio de los apuntes.** Para contrastar si en Madrid hay **más** satisfechos que en Barcelona: H₀: p_M − p_B = 0 frente a **H₁: p_M − p_B > 0** (unilateral).

### Igualdad de varianzas

**Ejemplo.** ¿La variabilidad de los salarios es distinta en Producción (12 empleados, s = 420) y Marketing (10 empleados, s = 300)? El estadístico sigue una **F de Fisher-Snedecor** con 11 y 9 grados de libertad. p-valor = 0,045.

- H₀: σ₁² = σ₂² frente a H₁: σ₁² ≠ σ₂².
- Con **α = 0,05**: 0,045 es menor que 0,05 → **se rechaza H₀**.
- Con **α = 0,01**: 0,045 es mayor que 0,01 → **no se rechaza H₀**.

El mismo p-valor puede llevar a decisiones distintas según α. Por eso α se fija antes de analizar los datos.

**En Excel.** Con los datos en dos columnas: p-valor de la diferencia de medias, `=PRUEBA.T(rango1;rango2;colas;tipo)` (colas: 1 unilateral, 2 bilateral; tipo 2: varianzas iguales). Igualdad de varianzas: `=PRUEBA.F.N(rango1;rango2)`.

## 7.13. ¿Qué intervalo uso?

| Intervalo para… | Datos | Fórmula | Valor de la tabla |
|:---|:---|:---|:---|
| Una **media** | σ de la población | x̄ ± z · σ/√n | z (normal) |
| Una **media** | Solo la muestra, o s | x̄ ± t · s/√n | t con n − 1 g.l. |
| Una **proporción** | Respuestas afirmativas y n | p̂ ± z · √(p̂(1 − p̂)/n) | z (normal) |
| **Diferencia de medias** | σ₁ y σ₂ | (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂) | z (normal) |
| **Diferencia de medias** | s₁ y s₂, varianzas iguales | (x̄₁ − x̄₂) ± t · S_p · √(1/n₁ + 1/n₂) | t con n₁ + n₂ − 2 g.l. |

**Pasos para elegir.**

1. ¿Media, proporción o diferencia de medias?
2. ¿Se conoce σ de la población? Sí → z; no → t.
3. Nivel de confianza → 1 − α/2 → valor de la tabla.

## ✔ Comprueba que sabes hacer (Tema 7)

- Distinguir parámetro (población) y estimación (muestra), y calcular x̄, la cuasivarianza y p̂.
- Pasar de la confianza a α, α/2 y 1 − α/2, y obtener z de la tabla de la normal o t de la tabla de la t.
- Elegir el intervalo adecuado (z o t; media, proporción o diferencia) y calcularlo.
- Explicar qué significa un intervalo al 95 % y de qué depende su amplitud.
- Calcular el tamaño de muestra necesario para un margen de error.
- Escribir H₀ y H₁ a partir del enunciado e identificar si el contraste es bilateral o unilateral.
- Decidir con el p-valor y α, y redactar la conclusión en el contexto del enunciado.
- Resolver un contraste bilateral comprobando si el valor de H₀ (o el 0) está dentro del intervalo.
- Explicar los errores de tipo I y II.

# Boletín del Tema 7, resuelto

**Cómo usar este boletín.** Antes de calcular, conviene fijar tres datos: el parámetro (media, proporción o diferencia), la tabla (z o t) y el nivel de confianza. Los apuntes dan las soluciones de los intervalos; aquí se desarrolla el procedimiento completo.

## Ejercicio 1. Encuesta electoral

::: {custom-style="Enunciado"}
De 600 personas con derecho a voto, 270 dicen que apoyarán a un candidato. a) Intervalo de confianza al 95 % para la proporción de votantes que lo apoyan. b) ¿Hay evidencia de que la proporción de votantes a favor será superior al 40 %? Plantea el contraste e interpreta un p-valor de 0,0062 con α = 0,05.
:::

**a)** Intervalo para una **proporción**: se usa z.

- p̂ = 270 / 600 = **0,45**.
- Error típico: √(0,45 · 0,55 / 600) = √0,0004125 = **0,0203**.
- Margen: 1,96 · 0,0203 = 0,0398.
- IC al 95 % = (0,45 − 0,0398; 0,45 + 0,0398) = **(0,4102; 0,4898)**.

Con un 95 % de confianza, entre el 41 % y el 49 % de los votantes apoya al candidato.

**b)** «Superior al 40 %»: contraste unilateral. H₀: p = 0,4 frente a **H₁: p > 0,4** (mayor que 0,4). El p-valor (0,0062) es menor que α (0,05), así que **se rechaza H₀**. Hay evidencia estadística de que más del 40 % de los votantes apoyará al candidato.

**Nota.** Los apuntes dan como solución (0,4106; 0,4899). La diferencia, en la cuarta cifra decimal, se debe a que esa solución está calculada con otro método (el de Wilson, que usa R por defecto). Con la fórmula del tema se obtiene (0,4102; 0,4898), que es la que se usa en el examen.

## Ejercicio 2. Gasto en alimentación en dos ciudades

*El apartado b) es una diferencia de medias, que no entra en el examen.*

::: {custom-style="Enunciado"}
En dos ciudades se eligen 16 familias de cuatro personas y se anota su gasto semanal en alimentación. Ciudad 1: x̄₁ = 135, s₁ = 15. Ciudad 2: x̄₂ = 122, s₂ = 10 (cuasidesviaciones típicas). Poblaciones normales, independientes y con varianzas iguales. a) IC al 95 % para el gasto medio de la ciudad 1. b) IC al 90 % para la diferencia de gasto medio. ¿Se puede concluir que el gasto medio es igual en las dos ciudades?
:::

**a)** Una **media** sin σ de la población: **t** con 16 − 1 = 15 g.l. Al 95 %, columna 0,975: t = **2,131**.

- Error típico: 15 / √16 = 15 / 4 = **3,75**.
- Margen: 2,131 · 3,75 = 7,99.
- IC = (135 − 7,99; 135 + 7,99) = **(127,01; 142,99)**, aproximadamente **(127; 143)**.

**b)** **Diferencia de medias** con varianzas iguales y desconocidas: **t** con 16 + 16 − 2 = 30 g.l. Al 90 %, columna 0,95: t = **1,697**.

- Diferencia: 135 − 122 = **13**.
- Varianza combinada: $S_p^2$ = (15 · 15² + 15 · 10²) / 30 = (3375 + 1500) / 30 = **162,5** → $S_p$ = 12,748.
- Error típico: 12,748 · √(1/16 + 1/16) = 12,748 · 0,3536 = **4,507**.
- Margen: 1,697 · 4,507 = 7,65.
- IC = (13 − 7,65; 13 + 7,65) = **(5,35; 20,65)**.

El intervalo **no contiene el 0** (los dos extremos son positivos). **No** se puede concluir que el gasto sea igual: la ciudad 1 gasta más de media.

**Desviaciones, no varianzas.** s₁ y s₂ son cuasidesviaciones típicas, así que en $S_p^2$ se elevan al cuadrado: 15² = 225 y 10² = 100. Si el enunciado diera cuasivarianzas, se usarían tal cual.

## Ejercicio 3. Botellas de leche

::: {custom-style="Enunciado"}
Una denuncia dice que las botellas de 1 litro de una marca no tienen un litro. Se miden 25 botellas y la media es 995 cm³. a) Si la capacidad es normal con desviación típica 19, IC al 99 % para la capacidad media. b) ¿Cuántas botellas habría que medir, como mínimo, para que, con media 995 cm³ y un 99 % de confianza, se pudiera afirmar que el denunciante tenía razón?
:::

**a)** Una **media** con σ **conocida** (19): **z** = 2,575.

- Error típico: 19 / √25 = 19 / 5 = **3,8**.
- Margen: 2,575 · 3,8 = 9,785.
- IC al 99 % = (995 − 9,785; 995 + 9,785) = **(985,21; 1004,79)**.

El intervalo **contiene el 1000**: con 25 botellas no se puede afirmar que la media sea menor que un litro.

**b)** El denunciante tendría razón si **todo** el intervalo quedara por debajo de 1000, es decir, si el límite superior fuera menor que 1000. Con media 995, esto ocurre cuando el margen es menor que 5:

$$2{,}575\cdot\frac{19}{\sqrt{n}} < 5 \;\Rightarrow\; \sqrt{n} > \frac{2{,}575\cdot 19}{5}=9{,}785 \;\Rightarrow\; n > 95{,}75$$

Redondeando hacia arriba: **96 botellas**.

## Ejercicio 4. Latas de cerveza

::: {custom-style="Enunciado"}
El contenido de las latas es normal con desviación típica 0,03 litros. a) Con 25 latas se obtiene el intervalo (0,32; 0,34). ¿Qué nivel de confianza tiene? b) Se quiere un intervalo al 99 % con un margen de 0,03 litros como mucho a cada lado. ¿Cuántas latas hacen falta como mínimo?
:::

**a)** El planteamiento es el inverso: se conoce el intervalo y se busca la confianza.

- La media está en el centro: (0,32 + 0,34) / 2 = **0,33**. El margen es la mitad del ancho: (0,34 − 0,32) / 2 = **0,01**.
- Error típico: 0,03 / √25 = 0,03 / 5 = **0,006**.
- Como margen = z · error típico, z = 0,01 / 0,006 = **1,67**.
- En la tabla, el área a la izquierda de 1,67 es 0,9525. Eso es 1 − α/2, así que α/2 = 0,0475 y α = 0,095.
- Confianza: 1 − 0,095 = **0,905 → 90,5 %**.

(Los apuntes dan 90,4 %, que es el mismo cálculo sin redondear z a 1,67. Ambas respuestas son válidas.)

**b)** Tamaño de muestra con z = 2,575, σ = 0,03 y E = 0,03:

$$n \geq \left(\frac{2{,}575\cdot 0{,}03}{0{,}03}\right)^2 = 2{,}575^2 = 6{,}63$$

Redondeando hacia arriba: **7 latas**.

**Procedimiento para obtener la confianza de un intervalo.** Centro = media; mitad de la amplitud = margen; margen / error típico = z; la tabla da 1 − α/2; confianza = 2 · (valor de la tabla) − 1. Con 0,9525: 2 · 0,9525 − 1 = 0,905.

## Ejercicio 5. Fumadores en el aeropuerto

::: {custom-style="Enunciado"}
De 5367 usuarios del aeropuerto de Peinador, 714 son fumadores. a) IC al 95 % para la proporción de fumadores. b) Escribe el contraste para saber si hay evidencia de que la proporción de fumadores es inferior al 15 %. Interpreta un p-valor de 0,00025.
:::

**a)** **Proporción**: z = 1,96.

- p̂ = 714 / 5367 = **0,1330**.
- Error típico: √(0,1330 · 0,8670 / 5367) = **0,004636**.
- Margen: 1,96 · 0,004636 = 0,0091.
- IC al 95 % = **(0,1239; 0,1421)**.

Con un 95 % de confianza, entre el 12,4 % y el 14,2 % de los usuarios fuma.

**b)** «Inferior al 15 %»: contraste unilateral. H₀: p = 0,15 frente a **H₁: p < 0,15** (menor que 0,15). El p-valor (0,00025) es muy inferior a 0,05 (y a 0,01), así que **se rechaza H₀**. Hay evidencia muy fuerte de que fuma menos del 15 % de los usuarios.

**Nota.** Como en el ejercicio 1, la solución de los apuntes, (0,1242; 0,1424), está hecha con el método de Wilson. Con la fórmula del tema se obtiene (0,1239; 0,1421).
