# ¿Qué me están pidiendo? Traductor de enunciados

::: {custom-style="Idea"}
**🧠 Para qué sirve.** Muchas veces lo difícil no es la cuenta, sino saber **qué cuenta** hay que hacer. Busca en el enunciado una frase parecida a las de la izquierda. La columna del medio te dice qué calcular; la de la derecha, con qué función y dónde está explicado.
:::

::: {custom-style="Truco"}
**💡 Truco.** Con el buscador de la guía (tecla /) puedes escribir una palabra del enunciado, por ejemplo «homogéneo» o «términos reales», y te trae esta tabla y el apartado que lo explica.
:::

## Tema 1: una variable

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "valor medio", "promedio", "por término medio" | La **media** | `=PROMEDIO(datos)` · con tabla, `SUMAPRODUCTO`. [Ver 1.5](#medidas-de-posición-central-media-mediana-y-moda) |
| "el más frecuente", "el más habitual", "el que más se repite" | La **moda**. Con intervalos de distinta amplitud, por **densidad** | `=MODA.UNO(datos)` · fórmula de la moda. [Ver 1.5](#medidas-de-posición-central-media-mediana-y-moda) |
| "valor central", "la mitad tiene menos de…" | La **mediana** | `=MEDIANA(datos)` · primera Nᵢ ≥ n/2. [Ver 1.5](#medidas-de-posición-central-media-mediana-y-moda) |
| "el 25 % que menos…" | **Primer cuartil** (P₂₅) | `=CUARTIL.INC(datos;1)`. [Ver 1.6](#cuantiles-cuartiles-deciles-y-percentiles) |
| "estar entre el 25 % que más…" | **Tercer cuartil** (P₇₅) | `=CUARTIL.INC(datos;3)`. [Ver 1.6](#cuantiles-cuartiles-deciles-y-percentiles) |
| "el X % que más…", "a partir de cuánto se está en el X % superior" | **Percentil 100 − X** | `=PERCENTIL.INC(datos;0,9)` para el 10 % que más. [Ver 1.6](#cuantiles-cuartiles-deciles-y-percentiles) |
| "como mucho, para estar en el X % que menos…" | **Percentil X** | `=PERCENTIL.INC(datos;X/100)`. [Ver 1.6](#cuantiles-cuartiles-deciles-y-percentiles) |
| "entre qué valores está el 50 % central" | **C₁ y C₃** | [Ver 1.6](#cuantiles-cuartiles-deciles-y-percentiles) |
| "entre qué valores está el 30 % central" | **P₃₅ y P₆₅** (deja 35 % a cada lado) | Ejercicio 13 del boletín |
| "cuántos tienen más de k" · "al menos k" · "menos de k" | Contar. **"Más de" no incluye k**; "al menos" sí | `=CONTAR.SI(datos;">k")` · `">=k"` · `"<k"` |
| "dispersión", "variabilidad", "cuánto se separan" | **Varianza** o **desviación típica** | `=VAR.P` · `=DESVEST.P`. [Ver 1.7](#medidas-de-dispersión) |
| "más homogéneo", "media más representativa", "variabilidad relativa", grupos con medias distintas | **Coeficiente de variación**. El menor es el más homogéneo | `=DESVEST.P(r)/PROMEDIO(r)`. [Ver 1.7](#medidas-de-dispersión) |
| "cuasivarianza", "varianza muestral corregida" | Dividir entre **n − 1** | `=VAR.S` · `=DESVEST.S` |
| "forma", "simétrica", "cola" | **Asimetría** (mira el signo) | `=COEFICIENTE.ASIMETRIA.P`. [Ver 1.8](#medidas-de-forma-asimetría-y-curtosis) |
| "picuda", "aplanada", "apuntamiento" | **Curtosis** (mira el signo) | `=CURTOSIS`. [Ver 1.8](#medidas-de-forma-asimetría-y-curtosis) |
| "valores atípicos", "diagrama de caja" | Límites C₁ − 1,5·IQR y C₃ + 1,5·IQR | [Ver 1.10](#valores-atípicos-y-diagrama-de-caja-boxplot) |
| "comparar la nota (o el salario) de alguien en dos grupos distintos" | **Tipificar**: z = (x − media)/S | `=NORMALIZACION(x;media;S)`. [Ver 1.9](#tipificar-estandarizar-una-variable) |
| "media de toda la empresa" con medias de grupos de distinto tamaño | **Media ponderada** | `=SUMAPRODUCTO(medias;tamaños)/SUMA(tamaños)` |
| "varianza de todos" a partir de grupos | **Varianza dentro + varianza entre** | [Ver 1.7](#medidas-de-dispersión) |
| "% de la variabilidad debido a las diferencias entre grupos", "desigualdad" | Varianza **entre** ÷ varianza **total** | Ejercicio 21 del boletín |
| "todos suben X €" / "suben un X %": ¿qué pasa con media y varianza? | Sumar: la media sube X y la varianza **no cambia**. Multiplicar por a: media × a, varianza × **a²** | Ejercicio 22 del boletín |

## Tema 2: dos variables

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "distribución marginal de X" | Los **totales** de las filas (o de las columnas, para Y) | [Ver 2.2](#distribuciones-marginales) |
| "distribución de Y condicionada a X = …", "de los que…, ¿qué %…?" | Esa **fila** (o columna) dividida entre **su** total | [Ver 2.3](#distribuciones-condicionadas) |
| "¿son independientes?", "¿influye X en Y?", "¿depende…?" | Comparar fᵢⱼ con fᵢ.·f.ⱼ en **todas** las casillas | [Ver 2.4](#independencia) |
| "frecuencias relativas" de una tabla de doble entrada | Cada casilla ÷ n | `=B3/$E$6` |

## Tema 3: regresión

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "recta que explica Y a partir de X", "Y en función de X" | **Recta de Y sobre X**: Ŷ = a + b·X | `=PENDIENTE(Y;X)` · `=INTERSECCION.EJE(Y;X)`. [Ver 3.3](#la-recta-de-regresión) |
| "cuánto cambia Y por cada unidad de X" | La **pendiente** b | [Ver 3.3](#la-recta-de-regresión) |
| "grado o intensidad de la relación lineal", "sentido" | **Correlación** r | `=COEF.DE.CORREL(X;Y)`. [Ver 3.4](#coeficiente-de-correlación-r-y-de-determinación-r²) |
| "bondad del ajuste", "% explicado", "¿es fiable la recta?" | **R²** (en %) | `=COEFICIENTE.R2(Y;X)`. [Ver 3.4](#coeficiente-de-correlación-r-y-de-determinación-r²) |
| "% que NO explica" | **1 − R²** | Ejercicio 3 del boletín del Tema 3 |
| "¿cuánto se espera de Y si X vale…?", "estima", "predice" | **Sustituir X** en la recta | `=PRONOSTICO.LINEAL(x;Y;X)`. [Ver 3.5](#predicciones) |
| "¿relación directa o inversa?", "variación conjunta" | **Covarianza** (signo) | `=COVARIANZA.P(X;Y)`. [Ver 3.2](#la-covarianza) |
| Te dan medias, S y Sxy (o r) pero no los datos | b = Sxy/Sx² · a = ȳ − b·x̄ · r = Sxy/(Sx·Sy) | [Ver 3.6](#fórmulas-útiles-para-ejercicios-sin-datos) |

## Tema 4: números índices

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "índice con base 20XX", "evolución respecto a 20XX" | **Índice simple**: valor ÷ valor del año base × 100 | `=B3/$B$2*100`. [Ver 4.1](#índice-simple) |
| "tasa de variación", "cuánto ha subido o bajado" | Valor ÷ anterior − 1 | `=B3/B2-1`. [Ver 4.2](#tasa-de-variación) |
| "cambia la base a 20XX" | Dividir toda la serie entre el índice de 20XX | [Ver 4.4](#cambio-de-base) |
| "subió un X % y luego bajó un Y %" (en total) | **Multiplicar**: (1 + X)·(1 − Y) | [Ver 4.3](#propiedades-de-los-índices) |
| "tasa media anual", "crecimiento medio por año" | **Media geométrica**: (1 + T)^(1/años) − 1 | `=MEDIA.GEOM` · `=(1+T)^(1/k)-1`. [Ver 4.5](#media-geométrica-y-tasas-medias) |
| "tasa mensual equivalente" a una anual | (1 + anual)^(1/12) − 1 | [Ver 4.5](#media-geométrica-y-tasas-medias) |
| "A superó en un X % a B" | A = (1 + X/100)·B → **B = A ÷ (1 + X/100)** | Ejercicios 1 y 2 del Tema 4 |
| "índice de precios con las cantidades del año base" | **Laspeyres** | [Ver 4.6](#índices-complejos-de-varios-productos) |
| "con las cantidades actuales" | **Paasche** | [Ver 4.6](#índices-complejos-de-varios-productos) |
| "índice de Fisher" | √(Laspeyres · Paasche) | [Ver 4.6](#índices-complejos-de-varios-productos) |
| "en términos reales", "euros constantes", "poder adquisitivo", "deflactar" | Nominal ÷ IPC × 100 | `=B2/C2*100`. [Ver 4.7](#deflactar-de-euros-nominales-a-euros-reales) |
| "¿está bien actualizado el salario (o el alquiler)?" | Comparar con: valor × IPC nuevo ÷ IPC viejo | Ejercicios 4 y 11 del Tema 4 |

## Tema 5: probabilidad

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "o", "alguno", "al menos uno" | **Unión**: P(A) + P(B) − P(A ∩ B) | [Ver 5.3](#la-probabilidad-y-sus-reglas-básicas) |
| "ninguno", "ni A ni B" | **1 − P(A ∪ B)** (De Morgan) | [Ver 5.2](#operaciones-con-sucesos-y-diagramas-de-venn) |
| "y", "los dos", "a la vez" | **Intersección** P(A ∩ B) | `=CONTAR.SI.CONJUNTO(…)/CONTARA(…)`. [Ver 5.3](#la-probabilidad-y-sus-reglas-básicas) |
| "de los que son B, ¿qué parte…?", "sabiendo que", "si es B" | **Condicionada**: P(A ∩ B) ÷ P(B) | [Ver 5.4](#probabilidad-condicionada) |
| "¿son independientes?" | ¿P(A ∩ B) = P(A) · P(B)? | [Ver 5.5](#sucesos-independientes) |
| Grupos con su %, y en cada grupo un % de algo; "probabilidad de que un elegido al azar…" | **Probabilidad total**: suma de P(grupo) · P(algo \| grupo) | Árbol o tabla. [Ver 5.6](#teorema-de-la-probabilidad-total) |
| "si ha pasado X, ¿qué probabilidad hay de que sea del grupo…?" | **Bayes**: el camino ÷ la probabilidad total | [Ver 5.7](#teorema-de-bayes) |
| Tres sucesos con sus intersecciones; "exactamente dos", "solo uno", "a lo sumo uno" | **Diagrama de Venn** de dentro afuera | [Ver 5.8](#problemas-con-tres-sucesos-el-venn-paso-a-paso) |

## Tema 6: variables aleatorias

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "al menos", "más de", "como mucho", "menos de" | Pasar a ≥, >, ≤ o < sin equivocarte con el número que entra | [Ver 6.1](#qué-es-una-variable-aleatoria) |
| Una tabla de valores y probabilidades; "número medio", "variabilidad" | **Media** Σ x·p y **varianza** Σ x²·p − μ² | [Ver 6.2](#variables-discretas-tabla-media-y-varianza) |
| "todos los valores igual de probables entre a y b" | **Uniforme**: trozo ÷ total | [Ver 6.3](#variables-continuas-la-probabilidad-es-un-área) |
| "¿cuántos grupos de k…?" | **Combinatorio** C(n, k) | Tecla nCr. [Ver 6.4](#contar-grupos-factorial-y-número-combinatorio) |
| "el p % de…", "se eligen n", "exactamente x" | **Binomial** Bi(n, p) | [Ver 6.5](#bernoulli-y-binomial) |
| "de N, D tienen…; se eligen n sin reemplazamiento" | **Hipergeométrica** | [Ver 6.6](#hipergeométrica-elegir-sin-devolver) |
| "aprueba en el k-ésimo intento", "hasta el primer…" | **Geométrica**: q^(k−1) · p | [Ver 6.7](#geométrica-fracasos-hasta-el-primer-éxito) |
| "de media, λ por semana / mes / hora" | **Poisson** (ajusta λ al intervalo) | [Ver 6.8](#poisson-sucesos-en-un-intervalo-de-tiempo) |
| "se distribuye normalmente con media… y desviación…" | **Normal**: tipificar y tabla | [Ver 6.11](#la-tabla-de-la-normal-paso-a-paso) |
| "¿qué valor…?", "el 5 % que más…", "el 70 % central" | **Al revés en la tabla** y x = μ + z·σ | [Ver 6.11](#la-tabla-de-la-normal-paso-a-paso) |
| Binomial con n grande (más de 30) o Poisson con λ grande (más de 10) | **Aproximar por la normal** | [Ver 6.13](#teorema-central-del-límite-y-aproximaciones-a-la-normal) |

## Tema 7: inferencia

| Si el enunciado dice… | Te están pidiendo… | Cómo / dónde |
|:---|:---|:---|
| "estima", "estimación puntual" | La media, la cuasivarianza o la proporción de la muestra | [Ver 7.2](#estimadores-puntuales-media-varianza-y-proporción) |
| "intervalo de confianza para la media", "se sabe que la desviación típica es…" | **IC con z**: x̄ ± z · σ/√n | [Ver 7.5](#intervalo-para-la-media-con-σ-conocida) |
| "intervalo para la media" con los datos o con s | **IC con t** y n − 1 g.l. | [Ver 7.6](#intervalo-para-la-media-con-σ-desconocida) |
| "compara dos grupos", "diferencia de medias", "varianzas iguales" | **IC para μ₁ − μ₂** y mirar si contiene el 0 | [Ver 7.7](#intervalo-para-la-diferencia-de-dos-medias) |
| "proporción", "porcentaje de…" | **IC para p** con z | [Ver 7.8](#intervalo-para-una-proporción) |
| "¿cuántos datos hacen falta?", "amplitud máxima" | **Tamaño de muestra**: (z · σ / E)², hacia arriba | [Ver 7.5](#intervalo-para-la-media-con-σ-conocida) |
| "¿qué nivel de confianza tiene este intervalo?" | Margen ÷ error típico = z → tabla | [Ver Ejercicio 4](#ejercicio-4.-latas-de-cerveza) |
| "plantea el contraste", "¿hay evidencia de que…?" | **H₀ con el igual y H₁** con distinto, mayor o menor | [Ver 7.9](#qué-es-un-contraste-de-hipótesis) |
| "interpreta el p-valor" | p-valor frente a α y conclusión en palabras | [Ver 7.10](#los-dos-errores-α-y-el-p-valor) |
| "error de tipo I / tipo II" | Rechazar H₀ verdadera / no rechazar H₀ falsa | [Ver 7.10](#los-dos-errores-α-y-el-p-valor) |
