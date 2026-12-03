# Repaso exprés: el examen en pocos días

::: {custom-style="Idea"}
**🧠 Si te quedan pocos días, empieza aquí.** El examen es como el modelo de la profesora: 30 preguntas tipo test y 10 de respuesta corta. Casi todo consiste en **saber qué es cada cosa, qué fórmula va en cada caso y qué trampa evitar**. No hace falta leer la guía entera. Aquí tienes lo imprescindible de cada tema, explicado con calma y con un ejemplo. Si algo no se entiende, al final de cada tema hay un enlace al apartado completo.
:::

**¿Qué hago cada día?** Pon la fecha del examen en [Mi plan](#plan-de-estudio) y elige el plan **Exprés**. Te reparte este repaso, los ejercicios clave del boletín, el examen modelo y el simulacro entre los días que tengas.

## Tema 1: lo imprescindible

### Qué tipo de variable es

Es lo primero que hay que mirar, y cae casi seguro en el test.

- ¿La respuesta es una **palabra**? → **cualitativa**. Si esas palabras tienen un orden (bajo, medio, alto), es **ordinal**. Si no lo tienen (departamento, sexo), es **nominal**.
- ¿La respuesta es un **número**? → **cuantitativa**. Si se cuenta con los dedos (hijos, cursos), es **discreta**. Si se mide y puede llevar decimales (salario, altura), es **continua**.

**Parámetro y estadístico.** Un parámetro describe a toda la **población**; un estadístico, a una **muestra**. Truco: **P**arámetro → **P**oblación; **E**stadístico → mu**E**stra.

### El centro: media, mediana y moda

- **Media (x̄).** Sumas todo y divides entre cuántos hay. Si los datos vienen en una tabla, cada valor cuenta tantas veces como se repite: x̄ = Σxᵢ·nᵢ / n.
- **Mediana (Me).** El dato que queda **justo en el medio** cuando los ordenas.
- **Moda (Mo).** El valor que **más se repite**.

**Ejemplo.** Salarios: 1200, 1300, 1350, 1400 y 9000 €. La media es 2850 €, pero nadie cobra eso: el 9000 la ha arrastrado hacia arriba. La mediana, 1350 €, sí representa lo "normal".

::: {custom-style="Ojo"}
**⚠️ Pregunta típica.** Cuando hay valores extremos (atípicos), es mejor la **mediana** o la **media truncada** (la que quita un trozo de datos de cada punta). Se dice que son **robustas**: los extremos no las mueven.
:::

**La moda con intervalos de distinto ancho.** Si los intervalos no miden lo mismo, no se elige el que tiene más datos, sino el que tiene más datos **por unidad de ancho**: la **densidad**, dᵢ = nᵢ / aᵢ. Ejemplo: 0–10 con 20 datos (densidad 2) y 10–40 con 30 datos (densidad 1). El intervalo modal es 0–10, aunque tenga menos datos. Por la misma razón, en un histograma con anchos distintos, la altura de cada barra es la densidad.

### La dispersión: cuánto se separan los datos

- **Varianza (S²).** La media de lo que se separa cada dato de la media, al cuadrado. A mano: S² = Σxᵢ²·nᵢ / n − x̄².
- **Desviación típica (S).** La raíz de la varianza. Está en las mismas unidades que los datos.
- **Cuasivarianza.** Lo mismo, pero dividiendo entre n − 1. En Excel: `VAR.P` es la varianza (entre n) y `VAR.S` es la cuasivarianza (entre n − 1).

**Coeficiente de variación: CV = S / x̄.** Sirve para **comparar** la dispersión de dos grupos con medias o unidades distintas. No tiene unidades. **Cuanto más pequeño, más homogéneo.** Ejemplo: el grupo A tiene media 50 y S = 5 (CV = 0,10) y el B, media 10 y S = 2 (CV = 0,20). Aunque la S de B es menor, el más homogéneo es A.

### Cuartiles, diagrama de caja y atípicos

- **C₁** deja por debajo el 25 % de los datos; **C₃**, el 75 %. La mediana es C₂.
- **IQR = C₃ − C₁**: el ancho del 50 % central.
- **Atípicos:** los datos que se salen de **C₁ − 1,5·IQR** por abajo o de **C₃ + 1,5·IQR** por arriba.

**Ejemplo.** C₁ = 20 y C₃ = 30, así que IQR = 10 y el límite de arriba es 30 + 15 = 45. Un dato de 47 es atípico.

**Leer la caja.** Si la mediana está más cerca del borde de abajo de la caja y el bigote de arriba es más largo, la distribución tiene cola a la derecha: **asimetría positiva**.

### La forma: asimetría y curtosis

- **Asimetría (CA).** CA > 0: cola a la **derecha** (unos pocos valores muy altos; la media queda por encima de la mediana). CA < 0: cola a la izquierda. CA = 0: simétrica.
- **Curtosis.** Mayor que 0: muy apuntada (leptocúrtica). Menor que 0: aplastada (platicúrtica).

### Grupos y cambios en los datos

**Varianza de varios grupos:** total = dentro + entre. La de **dentro** mide lo que varían los datos dentro de cada grupo; la de **entre**, lo que se separan las medias de los grupos. Si la de "entre" es una parte grande del total, los grupos son muy distintos entre sí.

**Si a todos los datos les haces Y = a·X + b** (por ejemplo, subir un 3 % y sumar 50 €): la media pasa a ȳ = a·x̄ + b, pero la varianza solo nota la multiplicación: S²ᵧ = a²·S²ₓ. **Sumar una cantidad no cambia la dispersión**: todos se mueven lo mismo.

::: {custom-style="Excel"}
**🖥️ En Excel.** Media de una tabla: `=SUMAPRODUCTO(x;n)/SUMA(n)`. Tipificar el dato de A2 con la media en B1 y S en B2, para copiar hacia abajo: `=(A2-$B$1)/$B$2`. El dato va sin dólares porque cambia en cada fila; la media y S, con dólares porque son siempre las mismas.
:::

[Ver el Tema 1 completo](#tema-1.-análisis-descriptivo-de-una-variable)

## Tema 2: lo imprescindible

Ahora miramos **dos características a la vez** de cada persona, en una tabla de doble entrada: una variable en las filas y otra en las columnas.

### Las tres formas de leer la tabla

- **Conjunta (nᵢⱼ).** Una casilla: "8 personas son de RRHH **y** trabajan en presencial". En relativa, fᵢⱼ = nᵢⱼ / n.
- **Marginal.** Los totales de los márgenes. El total de una fila es nᵢ. y el de una columna, n.ⱼ. Es la distribución de **una sola** variable, olvidándote de la otra.
- **Condicionada.** Hacer zoom en un grupo: "de los de Producción, ¿cuántos trabajan en presencial?". Coges **solo esa fila** y la divides entre **su total**.

### ¿Son independientes?

Dos variables son independientes si **el grupo no cambia nada**. Por ejemplo, si en todos los departamentos hubiera el mismo % de presenciales, saber el departamento de alguien no te daría ninguna pista.

En fórmula: fᵢⱼ = fᵢ. · f.ⱼ **en todas las casillas**. Dicho de otra forma: **todas las condicionadas son iguales entre sí e iguales a la marginal**.

**Ejemplo (pregunta del modelo).** Si el 70 % del total trabaja a jornada completa y género y jornada son independientes, entonces el 70 % de los hombres trabaja a jornada completa. Y el 70 % de las mujeres, también.

::: {custom-style="Truco"}
**💡 Frecuencia esperada.** Si fueran independientes, en una casilla habría nᵢ. · n.ⱼ / n. Ejemplo: fila de 40 y columna de 50 con n = 100 → 40 · 50 / 100 = 20.
:::

### Gráficos

Para dos variables cualitativas: barras agrupadas o apiladas, y el **mosaico**. En el mosaico, el **ancho** de cada columna es la frecuencia marginal y el **alto** de cada trozo es la condicionada.

[Ver el Tema 2 completo](#tema-2.-análisis-descriptivo-de-dos-variables)

## Tema 3: lo imprescindible

Dos variables numéricas de cada persona, por ejemplo antigüedad y salario. Queremos saber si van juntas y predecir una con la otra.

### La nube de puntos y la covarianza

Cada persona es un punto. Si la nube **sube** de izquierda a derecha, la relación es **directa**: cuando una crece, la otra también. Si **baja**, es **inversa**.

La **covarianza** (S_XY) lo dice con un número: S_XY = Σxᵢyᵢ / n − x̄·ȳ. **Solo hay que mirar su signo**: positiva, relación directa; negativa, inversa. Su tamaño no dice nada, porque depende de las unidades.

### La recta de regresión

Ŷ = a + b·X es la regla para **adivinar Y cuando sabes X**.

- **b = S_XY / S²ₓ** (la pendiente): cuánto sube Y, de media, por cada unidad más de X. Lleva la varianza de la **X** abajo.
- **a = ȳ − b·x̄**: el punto de partida, lo que valdría Y con X = 0.

**Ejemplo (pregunta del modelo).** Salario = 1390 + 78,5 · Antigüedad. Con 10 años: 1390 + 78,5 · 10 = **2175 €**. Por cada año más, el salario sube de media 78,5 €.

**Cosas que caen en el test:**

- La recta siempre **pasa por (x̄, ȳ)**. También la de X sobre Y, así que **las dos rectas se cortan ahí**.
- Si S_XY = 0, las pendientes son 0: la recta de Y sobre X es **horizontal** (Ŷ = ȳ) y la de X sobre Y es **vertical** (X̂ = x̄). No hay relación lineal.
- **No predigas fuera de los datos.** Si las antigüedades van de 1 a 15 años, la recta no sirve para 40 años: no sabemos si la relación sigue siendo recta tan lejos. Eso se llama **extrapolar**.

### r y R²: ¿la relación es fuerte?

- **r = S_XY / (Sₓ · Sᵧ)**, entre −1 y 1. Cerca de 1, relación directa fuerte; cerca de −1, inversa fuerte; cerca de 0, débil. **Tiene el mismo signo que b.** No tiene unidades: si pasas X de euros a miles de euros, **r no cambia**.
- **R² = r²**, entre 0 y 1. Es el **porcentaje de la variabilidad de Y que explica la recta**. Ejemplo: r = −0,85 → R² = 0,7225 → la recta explica el **72,25 %**. El signo desaparece al elevar al cuadrado.

::: {custom-style="Ojo"}
**⚠️ r = 0 no significa "ninguna relación".** Significa que no hay relación **lineal**. Puede haber una relación curva, por ejemplo en forma de U.
:::

::: {custom-style="Excel"}
**🖥️ En Excel.** `=PENDIENTE(Y;X)`, `=INTERSECCION.EJE(Y;X)`, `=COEF.DE.CORREL(X;Y)`, `=COEFICIENTE.R2(Y;X)`. En las dos primeras, **primero va la Y**.
:::

[Ver el Tema 3 completo](#tema-3.-regresión-y-correlación)

## Tema 4: lo imprescindible

Un índice dice **cuánto ha cambiado algo** respecto a un año de referencia, el año base, que vale 100.

### Leer un índice

Al índice le restas 100 y tienes la variación en %.

- Índice 125,4 → ha subido un **25,4 %**.
- Índice 92 → ha bajado un **8 %**.

Un índice no son euros: 125,4 no quiere decir que algo cueste 125,4 €.

### Los porcentajes se multiplican

Es la idea más importante del tema. Subir un 10 % es multiplicar por **1,10**; bajar un 20 % es multiplicar por **0,80**. Cada subida se aplica sobre lo que ya tienes, así que los porcentajes **nunca se suman**:

- Sube un 10 % y luego un 20 %: 1,10 · 1,20 = 1,32 → **+32 %**, no +30 %.
- Sube un 10 % y luego baja un 10 %: 1,10 · 0,90 = 0,99 → **pierdes un 1 %**.

Por eso:

- **Tasa media de varios años:** se usa la **media geométrica**: multiplicas los factores, haces la raíz y restas 1. En Excel, `=MEDIA.GEOM(rango)-1`.
- **De anual a mensual:** 6 % anual → (1,06)^(1/12) − 1 = **0,487 % al mes**, no 0,5 %.
- **Inversión:** el índice "al revés" es el inverso, 1/I (en tanto por uno).
- **Cambio de base:** cada índice entre el del nuevo año base, por 100. Ejemplo: 150 / 125 · 100 = 120.

### Índices de varios productos

- **Laspeyres:** usa las cantidades del **año base** (q₀). Como mantiene la cesta antigua, tiende a **exagerar** la subida de precios.
- **Paasche:** usa las cantidades del **año actual** (qₜ).
- **Fisher:** la media geométrica de los dos, √(L · P).

Truco: **L**aspeyres = cantidades de **L**a base.

### Deflactar: euros reales

Para quitar el efecto de la inflación, **se divide** entre el IPC: valor real = nominal / IPC, con el IPC en tanto por uno (o nominal / IPC × 100 si está en base 100).

**Ejemplo.** Un salario de 1800 € con el IPC en 1,20 equivale a 1800 / 1,20 = **1500 €** del año base. Y si el salario sube un 5 % y los precios un 3 %, el salario real sube 1,05 / 1,03 − 1 = **1,94 %**, no un 2 %.

[Ver el Tema 4 completo](#tema-4.-números-índices)

## Tema 5: lo imprescindible

La probabilidad mide lo posible que es un suceso: un número entre 0 (imposible) y 1 (seguro). En todos los ejercicios, el primer paso es definir los sucesos con letras e identificar qué datos da el enunciado.

### Las palabras y sus símbolos

- «A **o** B», «alguno» → unión, **A ∪ B**.
- «A **y** B», «los dos» → intersección, **A ∩ B**.
- «**no** A», «ninguno» → complementario, **Ā**.
- «A **sabiendo que** B», «de los que son B, cuántos…» → probabilidad condicionada, **P(A | B)**.

### Las cuatro reglas

- **Complementario:** P(Ā) = 1 − P(A). P(ninguno) = 1 − P(alguno).
- **Adición:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Se resta la intersección porque se ha sumado dos veces.
- **Probabilidad condicionada:** P(A | B) = P(A ∩ B) / P(B). El total de referencia pasa a ser B.
- **Independencia:** A y B son independientes si P(A ∩ B) = P(A) · P(B).

**Ejemplo.** 20 empleados: 8 con liderazgo (A), 6 con negociación (B), 3 con ambas. Alguna: 8/20 + 6/20 − 3/20 = **0,55**. Ninguna: **0,45**. Liderazgo entre quienes tienen negociación: P(A | B) = 3/6 = **0,5**.

### El árbol: probabilidad total y Bayes

Cuando un suceso puede ocurrir por varias vías (una por grupo), se usa un árbol:

- **A lo largo de un camino se multiplica.** Con experiencia y supera la entrevista: 0,6 · 0,8 = 0,48.
- **Probabilidad total:** suma de los caminos que terminan en el suceso. 0,48 + 0,4 · 0,3 = **0,60**.
- **Bayes** (del resultado al grupo: si ha superado la entrevista, probabilidad de que tuviera experiencia): **camino del grupo / probabilidad total**. 0,48 / 0,60 = **0,80**.

### Venn con tres sucesos

Se rellena de dentro hacia fuera: centro, zonas de dos sucesos (restando el centro), zonas de un solo suceso y exterior. Las 8 zonas suman 1 (o 100 %). Si no se da el centro, se obtiene con la regla de la adición.

::: {custom-style="Ojo"}
**⚠️ Errores frecuentes del Tema 5.** Incompatibles (no pueden ocurrir a la vez) no es lo mismo que independientes (uno no influye en el otro). P(A | B) no es P(B | A): el suceso que va detrás de la barra determina el denominador. En Bayes, el denominador es la probabilidad total.
:::

[Ver el Tema 5 completo](#tema-5.-introducción-al-cálculo-de-probabilidades)

## Tema 6: lo imprescindible

Una **variable aleatoria** es un número que depende del azar: aprobados, quejas recibidas, minutos de espera. En todos los ejercicios, el primer paso es definir qué cuenta X e identificar su modelo con sus parámetros.

### Las palabras y los símbolos

- «**Al menos** 2», «2 o más» → P(X ≥ 2): incluye el 2.
- «**Más de** 2» → P(X > 2): no incluye el 2. En una discreta equivale a «3 o más».
- «**Como mucho** 2», «a lo sumo 2», «hasta 2» → P(X ≤ 2): 0, 1 o 2.
- «**Menos de** 2» → P(X < 2): 0 o 1.
- «**Al menos uno**» → se calcula como 1 − P(X = 0).

### Qué modelo es

| Indicio en el enunciado | Modelo | Fórmula | Media · Varianza |
|:---|:---|:---|:---|
| n pruebas con la misma p («el 10 % de…») | **Binomial** Bi(n, p) | C(n, x) · pˣ · qⁿ⁻ˣ | n·p · n·p·q |
| Grupo pequeño, sin reemplazamiento («de 20, 12 son…») | **Hipergeométrica** | C(D, x) · C(N−D, n−x) / C(N, n) | n·p · n·p·q·(N−n)/(N−1) |
| «En qué intento», «hasta el primer…» | **Geométrica** G(p) | qˣ · p (x = fracasos = intentos − 1) | q/p · q/p² |
| Media por unidad de tiempo («3 al mes») | **Poisson**(λ) | e⁻λ · λˣ / x! | λ · λ |
| Magnitud que se mide, con media y desviación | **Normal** N(μ, σ) | tipificar y tabla | μ · σ² |

**Ejemplo.** El 5 % de las nóminas se retrasa; con 40 nóminas, probabilidad de al menos 2 retrasos. Bi(40; 0,05): 1 − 0,95⁴⁰ − 40 · 0,05 · 0,95³⁹ = **0,6009**.

### La normal y su tabla

- **Tipificar:** z = (x − μ)/σ. La tabla da el **área a la izquierda** de z.
- **Área a la derecha:** 1 − valor de la tabla. **z negativo:** área a la izquierda de −a = 1 − área a la izquierda de a. **Entre dos valores:** diferencia de las dos áreas.
- **Valor a partir de una probabilidad:** buscar la probabilidad en la tabla, leer z y destipificar: x = μ + z · σ. Para el 90 %, 95 % y 99 %: z = 1,28; 1,645 y 2,33.
- **Regla:** entre μ − 2σ y μ + 2σ está el 95,45 %; entre μ − 3σ y μ + 3σ, el 99,73 %.

**Ejemplo.** N(20, 5), menos de 15: z = −1 → 1 − 0,8413 = **0,1587**.

### Aproximar por la normal

Binomial con n mayor que 30 → N(n·p, √(n·p·q)). Poisson con λ mayor que 10 → N(λ, √λ). Se tipifica con esa media y esa desviación típica.

::: {custom-style="Ojo"}
**⚠️ Errores frecuentes del Tema 6.** «Más de 3» no incluye el 3. En la geométrica, número de fracasos = intentos − 1. En la Poisson, λ cambia con el intervalo (3 al mes son 6 en dos meses). En la normal, comprobar si el dato es σ o σ² antes de tipificar.
:::

[Ver el Tema 6 completo](#tema-6.-variables-aleatorias)

## Tema 7: lo imprescindible

La **inferencia** extrae conclusiones sobre una **población** a partir de una **muestra**. Tiene dos herramientas: el intervalo de confianza y el contraste de hipótesis.

### Los intervalos de confianza

Todos tienen la misma estructura: **estimación ± (valor de la tabla) × (error típico)**.

| Intervalo para | Datos | Fórmula | Tabla |
|:---|:---|:---|:---|
| Una media | σ de la población | x̄ ± z · σ/√n | z |
| Una media | solo la muestra (s) | x̄ ± t · s/√n | t con n − 1 g.l. |
| Una proporción | respuestas afirmativas y n | p̂ ± z · √(p̂(1 − p̂)/n) | z |
| Diferencia de medias | σ₁ y σ₂ | (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂) | z |
| Diferencia de medias | s₁, s₂ y varianzas iguales | (x̄₁ − x̄₂) ± t · S_p · √(1/n₁ + 1/n₂) | t con n₁ + n₂ − 2 g.l. |

- **Valor de la tabla:** el que deja 1 − α/2 a la izquierda. Para 90 %, 95 % y 99 %: z = 1,645; 1,96 y 2,575. En la t, la fila son los grados de libertad.
- **Amplitud:** mayor confianza, intervalo más ancho; muestra mayor, intervalo más estrecho.
- **Tamaño de muestra:** n al menos (z · σ / E)², redondeado hacia arriba.
- **s** es la cuasidesviación típica (divide entre n − 1). En Excel, `DESVEST.M`.

**Ejemplo.** σ = 3, n = 50, x̄ = 8,4, al 95 %: 8,4 ± 1,96 · 3/√50 = 8,4 ± 0,83 → **(7,57; 9,23)**.

### Los contrastes de hipótesis

- **H₀** contiene la igualdad (ausencia de efecto). **H₁** es lo que se quiere demostrar: «distinto de» (bilateral), «mayor que» o «menor que» (unilateral).
- **Regla de decisión:** si el p-valor es menor o igual que α, se rechaza H₀; si es mayor, no se rechaza. Si no se indica, α = 0,05.
- **Error tipo I:** rechazar H₀ siendo verdadera; su probabilidad máxima es α. **Error tipo II:** no rechazar H₀ siendo falsa.
- **Con un intervalo** (solo contrastes bilaterales): si el valor de H₀ (o el 0, al comparar dos medias) está dentro, no se rechaza; si está fuera, se rechaza.

**Conclusión:** comparar («0,021 es menor que 0,05»), decidir («se rechaza H₀») e interpretar en el contexto del enunciado.

::: {custom-style="Ojo"}
**⚠️ Errores frecuentes del Tema 7.** Los grados de libertad de una media son n − 1. Para un 95 % se busca 0,975, no 0,95. En $S_p^2$, las cuasivarianzas no se elevan al cuadrado y las desviaciones sí. No rechazar H₀ no demuestra que sea verdadera.
:::

[Ver el Tema 7 completo](#tema-7.-introducción-a-la-inferencia-estadística)

## Las 15 trampas del test

Cada una es un error que se repite mucho. Están en forma de pregunta para que **te las preguntes tú**: lee la pregunta, contesta en voz alta o en un papel y después ábrela para ver si acertaste.

Desde el segundo día de estudio, dedícales 10 minutos al empezar. Las que falles, apúntalas y repítelas al día siguiente. La mañana del examen, una última vuelta y nada más.

<details><summary>1\. Intervalos de distinto ancho: ¿cuál es el intervalo modal?</summary>

El que tiene más **densidad** (nᵢ / aᵢ), no el que tiene más datos.

</details>

<details><summary>2\. ¿Qué diferencia hay entre VAR.P y VAR.S?</summary>

**VAR.P** divide entre n: es la varianza. **VAR.S** divide entre n − 1: es la cuasivarianza.

</details>

<details><summary>3\. Para la pendiente te dan S, no S². ¿Qué haces?</summary>

La elevas al cuadrado. La pendiente lleva la **varianza**: b = S_XY / S²ₓ.

</details>

<details><summary>4\. Dos grupos con medias o unidades distintas: ¿cómo comparas su dispersión?</summary>

Con el **CV** (S / x̄), no con S. El que tiene el CV más pequeño es el más homogéneo.

</details>

<details><summary>5\. ¿Cuánto suman las desviaciones de los datos a la media?</summary>

**Siempre 0.** Lo que sobra por arriba compensa lo que falta por abajo.

</details>

<details><summary>6\. Si sumas 50 € a todos los datos, ¿qué le pasa a la varianza? ¿Y si los multiplicas por a?</summary>

Sumar **no la cambia**: todos se mueven lo mismo. Multiplicar por a la multiplica por **a²**.

</details>

<details><summary>7\. ¿Cómo se juntan la varianza dentro y la varianza entre?</summary>

**Se suman**: varianza total = dentro + entre.

</details>

<details><summary>8\. CA > 0: ¿hacia qué lado va la cola?</summary>

Hacia la **derecha**. Hay unos pocos valores muy altos y la media queda por encima de la mediana.

</details>

<details><summary>9\. ¿Cuándo es atípico un dato?</summary>

Cuando queda por debajo de **C₁ − 1,5 · IQR** o por encima de **C₃ + 1,5 · IQR**.

</details>

<details><summary>10\. ¿Cómo sabes en una tabla de doble entrada que dos variables son independientes?</summary>

Todas las condicionadas son **iguales entre sí e iguales a la marginal**.

</details>

<details><summary>11\. r = 0: ¿quiere decir que no hay ninguna relación? ¿Y r cambia si cambias las unidades?</summary>

No hay relación **lineal**, pero puede haber una curva. Y r **no cambia** con las unidades.

</details>

<details><summary>12\. ¿Qué signo tienen r y R²?</summary>

R² = r², así que **nunca es negativo**. r lleva el **mismo signo que la pendiente** b.

</details>

<details><summary>13\. ¿Cómo se calculan b y a en la recta Ŷ = a + b · X?</summary>

b = S_XY / S²ₓ (la varianza de la **X** abajo) y a = ȳ − b · x̄.

</details>

<details><summary>14\. Sube un 10 % y luego un 20 %: ¿cuánto ha subido en total? ¿Y cuánto es un 6 % anual al mes?</summary>

1,10 · 1,20 = 1,32: **+32 %**, no +30 %. Los porcentajes se multiplican y la tasa media es la **geométrica**. Un 6 % anual es 1,06^(1/12) − 1 = **0,487 % al mes**, no 0,5 %.

</details>

<details><summary>15\. ¿De qué año son las cantidades de Laspeyres? ¿Y cómo se deflacta?</summary>

Laspeyres usa las cantidades del año **base**. Deflactar es **dividir** entre el IPC (en tanto por uno).

</details>

::: {custom-style="Truco"}
**💡 En el test, descarta primero.** Lee las cuatro opciones antes de elegir. Muchas veces dos se descartan solas porque dicen algo **imposible**: un CV negativo, un R² mayor que 1, una varianza negativa, "la suma de desviaciones es siempre positiva". Entre las dos que quedan, piensa en un ejemplo pequeño con números.
:::
