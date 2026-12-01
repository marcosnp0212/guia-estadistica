# Chuleta de fórmulas

Excel 一列是西班牙语版的写法（考试时用这个）。`r` = 数据范围。

## Tema 1. 一个变量（Una variable）

| 什么 | 公式 | Excel |
|:---|:---|:---|
| 相对频数（frecuencia relativa） | fᵢ = nᵢ / n | `=B2/$B$9` |
| 累积频数（acumulada） | Nᵢ = n₁ + ... + nᵢ | `=C1+B2` |
| 均值（零散数据） | x̄ = Σxᵢ / n | `=PROMEDIO(r)`（AVERAGE） |
| 均值（表） | x̄ = Σxᵢnᵢ / n = Σxᵢfᵢ | `=SUMAPRODUCTO(x;n)/SUMA(n)`（SUMPRODUCT、SUM） |
| 加权均值（media ponderada） | (x̄₁T₁ + x̄₂T₂ + ...) / (T₁ + T₂ + ...) | `=SUMAPRODUCTO(medias;T)/SUMA(T)` |
| 变换 Y = aX + b | ȳ = a·x̄ + b · S²ᵧ = a²·S²ₓ · Sᵧ = a·Sₓ | |
| 众数（区间） | Lᵢ₋₁ + (dᵢ − dᵢ₋₁)/((dᵢ − dᵢ₋₁) + (dᵢ − dᵢ₊₁)) · aᵢ | `=MODA.UNO(r)`（MODE.SNGL，零散数据） |
| 密度（densidad） | dᵢ = nᵢ / aᵢ | `=C2/(B2-A2)` |
| 中位数（区间） | Lᵢ₋₁ + (n/2 − Nᵢ₋₁)/nᵢ · aᵢ | `=MEDIANA(r)`（MEDIAN，零散数据） |
| 第 r 百分位数（区间） | Lᵢ₋₁ + (r·n/100 − Nᵢ₋₁)/nᵢ · aᵢ | `=PERCENTIL.INC(r;0,7)`（PERCENTILE.INC） |
| 四分位数（cuartiles） | C₁ → n/4 · C₃ → 3n/4 | `=CUARTIL.INC(r;1)`（QUARTILE.INC） |
| 手算中位数或分位数（零散数据或取值表） | 位置 k = r·n/100：不是整数，取下一个位置的数据；是整数，取这个数据和下一个的平均 | |
| 极差（rango） | 最大 − 最小 | `=MAX(r)-MIN(r)` |
| IQR | C₃ − C₁ | |
| 方差（varianza） | S² = Σxᵢ²nᵢ / n − x̄² | `=VAR.P(r)` |
| 修正方差（cuasivarianza） | s² = n/(n−1) · S² | `=VAR.S(r)` |
| 标准差（desviación típica） | S = √S² | `=DESVEST.P(r)`（STDEV.P） |
| 修正标准差（cuasidesviación） | s = √s² | `=DESVEST.S(r)`（STDEV.S） |
| 变异系数（coef. de variación） | CV = S / x̄ | `=DESVEST.P(r)/PROMEDIO(r)` |
| 组内方差（var. dentro） | (S²₁T₁ + S²₂T₂ + ...) / ΣT | |
| 组间方差（var. entre） | ((x̄₁ − x̄)²T₁ + (x̄₂ − x̄)²T₂ + ...) / ΣT | |
| 总方差（var. total） | 组内 + 组间 | |
| 组间百分比 | 组间 / 总方差 × 100 | |
| 偏度（asimetría） | CA > 0 右边有尾巴 · < 0 左边有尾巴 | `=COEFICIENTE.ASIMETRIA.P(r)`（SKEW.P） |
| 峰度（curtosis） | CC > 0 尖峰（lepto）· = 0 常峰（meso）· < 0 低峰（plati） | `=CURTOSIS(r)`（KURT） |
| 标准化（tipificar） | z = (x − x̄) / S | `=NORMALIZACION(x;media;S)`（STANDARDIZE）或 `=(A2-$B$1)/$B$2` |
| 异常值的界限（atípicos） | C₁ − 1,5·IQR 和 C₃ + 1,5·IQR | |
| 截尾均值（media truncada） | 两头各去掉一定百分比的数据，再求均值 | `=MEDIA.ACOTADA(r;0,2)`（TRIMMEAN） |

## Tema 2. 两个变量（Dos variables）

| 什么 | 公式 |
|:---|:---|
| 联合相对频数 | fᵢⱼ = nᵢⱼ / n |
| X 的边缘分布（marginal） | nᵢ. = 第 i 行的和 |
| Y 的边缘分布 | n.ⱼ = 第 j 列的和 |
| 条件分布 X \| Y = yⱼ（condicionada） | 第 j 列（除以 n.ⱼ） |
| 条件分布 Y \| X = xᵢ | 第 i 行（除以 nᵢ.） |
| 独立（independencia） | **所有**格子里 fᵢⱼ = fᵢ. · f.ⱼ |
| 期望频数（手算） | nᵢ. · n.ⱼ / n；如果所有格子都和 nᵢⱼ 一样，就独立 |
| 如果独立 | 所有条件分布彼此相同，也和边缘分布相同 |
| 马赛克图（mosaico） | 列宽 = 边缘分布 · 每块的高 = 条件分布 |

Excel：数据透视表（tabla dinámica；行、列、值 = 计数）；“值显示方式”（Mostrar valores como）→ 占总计 / 行 / 列的百分比。

## Tema 3. 回归（Regresión）

| 什么 | 公式 | Excel（Y 在 B，X 在 A） |
|:---|:---|:---|
| 协方差（covarianza） | S_XY = Σxᵢyᵢ/n − x̄·ȳ | `=COVARIANZA.P(A;B)`（COVARIANCE.P） |
| 斜率（Y 对 X） | b = S_XY / S²ₓ | `=PENDIENTE(B;A)`（SLOPE） |
| 截距（término independiente） | a = ȳ − b·x̄ | `=INTERSECCION.EJE(B;A)`（INTERCEPT） |
| 直线 | Ŷ = a + b·X | |
| X 对 Y 的直线 | b' = S_XY / S²ᵧ · a' = x̄ − b'·ȳ | `=PENDIENTE(A;B)` |
| 相关系数（correlación） | r = S_XY / (Sₓ·Sᵧ) | `=COEF.DE.CORREL(A;B)`（CORREL） |
| 决定系数（determinación） | R² = r² | `=COEFICIENTE.R2(B;A)`（RSQ） |
| 预测（predicción） | Ŷ = a + b·x₀ | `=PRONOSTICO.LINEAL(x0;B;A)`（FORECAST.LINEAR） |
| 有用的关系 | r = b·Sₓ/Sᵧ · S_XY = r·Sₓ·Sᵧ · ȳ = a + b·x̄ | |
| 如果 S_XY = 0 | Ŷ = ȳ（水平）· X̂ = x̄（竖直） | |

记住：两条直线交于 (x̄, ȳ)。r 在 −1 和 1 之间，没有单位，换单位也不变。不要在数据范围之外做预测（外推，extrapolar）。

## Tema 4. 指数（Números índices）

| 什么 | 公式 | Excel |
|:---|:---|:---|
| 简单指数（índice simple） | I = xₜ / x₀ · 100 | `=B3/$B$2*100` |
| 变化率（tasa de variación） | (V₁ − V₀)/V₀ = V₁/V₀ − 1 | `=B3/B2-1` |
| 涨 p % | × (1 + p/100) | |
| 连锁（encadenar） | 把指数相乘 | `=PRODUCTO(r)`（PRODUCT） |
| 倒数（inversión） | I₍ₜ→₀₎ = 1 / I₍₀→ₜ₎ | |
| 换基期（cambio de base） | 旧指数 / 新基期那年的旧指数 · 100 | `=C2/$C$6*100` |
| 几何平均（media geométrica） | (x₁·x₂···xₙ)^(1/n) | `=MEDIA.GEOM(r)`（GEOMEAN） |
| 每期平均变化率 | (1 + T)^(1/k) − 1 | `=(1+T)^(1/k)-1` |
| 拉氏价格指数 | Σpₜq₀ / Σp₀q₀ · 100 | `=SUMAPRODUCTO(pt;q0)/SUMAPRODUCTO(p0;q0)*100` |
| 帕氏价格指数 | Σpₜqₜ / Σp₀qₜ · 100 | `=SUMAPRODUCTO(pt;qt)/SUMAPRODUCTO(p0;qt)*100` |
| 拉氏数量指数 | Σqₜp₀ / Σq₀p₀ · 100 | |
| 帕氏数量指数 | Σqₜpₜ / Σq₀pₜ · 100 | |
| 费雪指数（Fisher） | √(L · P) | `=RAIZ(L*P)`（SQRT） |
| 实际值（平减，deflactar） | 名义值 / IPC · 100 | `=B2/C2*100` |

## Tema 5. 概率（Probabilidad）

| 什么 | 公式 | Excel |
|:---|:---|:---|
| 拉普拉斯（Laplace） | 有利情况数 / 所有可能情况数 | `=CONTAR.SI(r;"SI")/CONTARA(r)`（COUNTIF / COUNTA） |
| 补（complementario） | P(Ā) = 1 − P(A) | |
| 加法（两个） | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) | |
| 加法（三个） | P(A) + P(B) + P(C) − P(A∩B) − P(A∩C) − P(B∩C) + P(A∩B∩C) | |
| De Morgan | Ā ∩ B̄ = 非 (A ∪ B) → P(一个都没有) = 1 − P(至少一个) | |
| 交（数个数） | | `=CONTAR.SI.CONJUNTO(r1;"SI";r2;"SI")/CONTARA(r1)`（COUNTIFS） |
| 条件概率（condicionada） | P(A \| B) = P(A ∩ B) / P(B) | |
| 乘法规则（regla del producto） | P(A ∩ B) = P(A) · P(B \| A) | |
| 独立（independencia） | P(A ∩ B) = P(A) · P(B) | |
| 互斥（incompatibles） | P(A ∩ B) = 0 | |
| 全概率（probabilidad total） | P(A) = Σ P(Bᵢ) · P(A \| Bᵢ) | `=SUMAPRODUCTO(p_grupos;p_cond)`（SUMPRODUCT） |
| 贝叶斯（Bayes） | P(Bⱼ \| A) = P(Bⱼ) · P(A \| Bⱼ) / P(A) | `=D2/$D$5` |

三个事件的维恩图：从里往外（中心、两两相交、只属于一个、外面）。8 块加起来等于 1。

## Tema 6. 随机变量（Variables aleatorias）

| 模型 | P(X = x) | 均值 | 方差 | Excel |
|:---|:---|:---|:---|:---|
| 有表的离散变量 | 表 | Σ x·p | Σ x²·p − μ² | `=SUMAPRODUCTO(x;p)`（SUMPRODUCT） |
| 均匀分布（uniforme）(a, b) | P(c 到 d 之间) = (d − c)/(b − a) | (a + b)/2 | (b − a)²/12 | |
| 二项分布（binomial）Bi(n, p) | C(n, x) · pˣ · qⁿ⁻ˣ | n·p | n·p·q | `=DISTR.BINOM.N(x;n;p;FALSO)`（BINOM.DIST） |
| 超几何分布（hipergeométrica） | C(D, x) · C(N−D, n−x) / C(N, n) | n·p | n·p·q·(N−n)/(N−1) | `=DISTR.HIPERGEOM.N(x;n;D;N;FALSO)`（HYPGEOM.DIST） |
| 几何分布（geométrica）G(p) | qˣ · p（x = 失败次数） | q/p | q/p² | `=(1-p)^x*p` |
| 泊松分布（Poisson）(λ) | e⁻λ · λˣ / x! | λ | λ | `=POISSON.DIST(x;λ;FALSO)` |
| 正态分布（normal）N(μ, σ) | z = (x − μ)/σ 后查表 | μ | σ² | `=DISTR.NORM.N(x;μ;σ;VERDADERO)`（NORM.DIST） |

- 组合数：C(n, k) = n! / (k! · (n − k)!)。Excel：`=COMBINAT(n;k)`（COMBIN）。
- N ≥ 50 且 N ≥ 10·n 时，超几何 ≈ 二项。n > 30 时，二项 ≈ 正态。λ > 10 时，泊松 ≈ 正态。
- 查表：z = 1,28（90 %）、1,645（95 %）、2,33（99 %）。μ ± 2σ = 95,45 %；μ ± 3σ = 99,73 %。由百分比求值：`=INV.NORM(prob;μ;σ)`（NORM.INV）。

## Tema 7. 统计推断（Inferencia）

| 置信区间 | 公式 | 用哪张表 | Excel |
|:---|:---|:---|:---|
| 均值，σ 已知 | x̄ ± z · σ/√n | z：1,645 · 1,96 · 2,575 | `=INTERVALO.CONFIANZA.NORM(α;σ;n)`（CONFIDENCE.NORM，求误差范围） |
| 均值，σ 未知 | x̄ ± t · s/√n | t，自由度 n − 1 | `=INTERVALO.CONFIANZA.T(α;s;n)`（CONFIDENCE.T） |
| 比例 | p̂ ± z · √(p̂(1 − p̂)/n) | z | `=INV.NORM.ESTAND(1-α/2)`（NORM.S.INV） |
| 均值之差，σ 已知 | (x̄₁ − x̄₂) ± z · √(σ₁²/n₁ + σ₂²/n₂) | z | |
| 均值之差，方差相等 | (x̄₁ − x̄₂) ± t · S_p · √(1/n₁ + 1/n₂) | t，自由度 n₁ + n₂ − 2 | `=INV.T(1-α/2;g.l.)`（T.INV） |

- S_p² = ((n₁ − 1)s₁² + (n₂ − 1)s₂²) / (n₁ + n₂ − 2)。样本量：n 大于或等于 (z · σ / E)²，向上取整。
- 修正标准差（除以 n − 1）：`=DESVEST.M`（STDEV.S）。修正方差：`=VAR.S`。
- 检验：H₀ 带等号。**p 值小于或等于 α → 拒绝 H₀。** 第一类错误＝拒绝真的 H₀（概率 α）。第二类错误＝不拒绝假的 H₀。
- 用置信区间（只限双侧）：H₀ 的值在区间外 → 拒绝。p 值：`=PRUEBA.T(r1;r2;colas;tipo)`（T.TEST）和 `=PRUEBA.F.N(r1;r2)`（F.TEST）。
