---
title: "HostCell-84 · Manual de uso"
subtitle: "TI-84 Plus para bioingeniería: HOSTCELL, apps de TI, zStart y zChem"
date: "Versión 2.0 · 29 de diciembre de 2026"
lang: es
---

::: portada-resumen
Este manual explica cómo usar la TI-84 Plus tal como la deja el repositorio **HostCell-84**: el programa HOSTCELL para el cultivo celular, las apps para ecuaciones, unidades y química, y las herramientas que ya trae la calculadora. Al final están el mantenimiento, la reinstalación y una hoja de referencia rápida.

Las pantallas son capturas reales de la calculadora.
:::

# Qué hay en la calculadora

| Dónde | Qué | Para qué |
|---|---|---|
| [PRGM]{.k} | **HOSTCELL** | Conteo y pase, alimentación, cinética y hoja de cultivo |
| [APPS]{.k} | **PlySmlt2** | Ecuaciones de 2.º grado (polinomios hasta grado 10) y sistemas de hasta 10 ecuaciones |
| [APPS]{.k} | **SciTools** | Conversión de unidades, cifras significativas, regresiones guiadas, vectores |
| [APPS]{.k} | **Periodic** | Tabla periódica con masas atómicas |
| [APPS]{.k} | **CtlgHelp** | Ayuda de sintaxis de cualquier comando |
| [APPS]{.k} | **zStart** | Permite correr HOSTCELL desde la memoria flash |
| [APPS]{.k} | **zChem** | Masa molar de una fórmula química en la pantalla principal (se turna con HOSTCELL) |
| Sistema | Matrices, Solver, estadística | Ya vienen en la calculadora |

::: pantallas
![APPS: las apps instaladas](../capturas/apps.png)

![PRGM: HOSTCELL archivado (el asterisco)](../capturas/prgm.png)
:::

**RAM y flash.** La RAM (24 KB) guarda los datos: listas, matrices y variables. Se pierde si se borra la memoria. La flash (480 KB) guarda las apps y los programas archivados, y sobrevive a un borrado. HOSTCELL vive en la flash; sus datos, en la RAM.

# Lo básico del teclado

- [2nd]{.k} (amarilla) activa la función escrita en amarillo sobre cada tecla; [ALPHA]{.k} (verde), la letra o el signo en verde.
- [2nd]{.k} [ON]{.k} apaga. La calculadora se apaga sola a los pocos minutos sin uso; al encenderla sigue donde estaba.
- Contraste: [2nd]{.k} y luego [↑]{.k} o [↓]{.k} varias veces.
- [2nd]{.k} [MODE]{.k} (QUIT) sale de cualquier menú o editor a la **pantalla principal**. [CLEAR]{.k} borra la línea.
- En un menú, pulsa el **número** de la opción o muévete con las flechas y pulsa [ENTER]{.k}.
- **Ans** ([2nd]{.k} [(-)]{.k}) es el último resultado. Si empiezas una línea con [+]{.k}, [×]{.k} o [÷]{.k}, la calculadora pone Ans delante.
- [2nd]{.k} [ENTER]{.k} (ENTRY) recupera lo último que tecleaste, para corregirlo.
- [(-)]{.k} es el signo negativo; [−]{.k} es la resta. Confundirlos da ERR:SYNTAX.
- [2nd]{.k} [0]{.k} (CATALOG) lista todos los comandos en orden alfabético.

# HOSTCELL: cultivo celular

## Abrir y cerrar

[PRGM]{.k} → **HOSTCELL** → [ENTER]{.k} (aparece `prgm*HOSTCELL`) → [ENTER]{.k}. Para salir, elige **6 SALIR**: así también se borran las listas temporales.

::: pantallas
![Menú de HOSTCELL](../capturas/hostcell_menu_flash.png)

![Formulario de alimentación](../capturas/alimentacion.png)
:::

## El formulario

Las cuatro apps usan el mismo formulario:

- El cursor `>` marca el campo activo. **Teclea el número directamente**: dígitos, [.]{.k} y [(-)]{.k}. [DEL]{.k} borra el último dígito.
- [ENTER]{.k}, [↓]{.k} o [→]{.k} pasan al siguiente campo; [↑]{.k} o [←]{.k} regresan.
- **[ENTER]{.k} en el último campo calcula.**
- Un campo por el que pasas sin teclear conserva su valor. Los valores se recuerdan para la próxima vez.
- [CLEAR]{.k} borra lo que tecleas; si no hay nada tecleado, sale del formulario.
- **−1 = no medido.** **Xv siempre en ×10⁶ células/mL.**

Al terminar aparece un menú con **GUARDAR**, **CORREGIR** (vuelve al formulario con los mismos valores) y **MENU**. Guardar es opcional, para no llenar la memoria.

## Las cinco opciones

| Opción | Tecleas | Obtienes |
|---|---|---|
| **1 Conteo y pase** | vivas, muertas, cuadros, dilución | Xv, X muertas, viabilidad, células por cuadro y diagnóstico (óptimo con 10 a 50 por cuadro). **CALCULAR PASE**: con C1 (ya puesto), volumen del pase y C2 → inóculo y medio. |
| **2 Alimentación** | glucosa (g/L) y Gln (mM) medidas, metas, stocks (200 g/L y 200 mM), Xv y volumen | mL de cada stock y volumen final |
| **3 Cinética** | tiempo, Xv, glucosa, lactato (g/L), Gln y Glu (mM) al inicio (INI) y al final (FIN); horas o días | μ (h⁻¹ y d⁻¹), td, X1/X0, IVCD y q de cada metabolito medido. Sin Xv, tasa volumétrica en mM/d |
| **4 Hoja cultivo** | datos en el editor de listas | μ, IVCD acumulada, q y qP por intervalo; gráficas por clona |
| **5 Guardados** | — | Cuántos registros hay; opción para borrarlos |

**Signo de las q:** positivo = consumo; negativo = producción. El lactato y el glutamato suelen salir negativos.

## Hoja de cultivo (varias muestras y clonas)

1. HOSTCELL → **4** → **EDITAR DATOS**. El programa termina y explica las columnas.
2. [STAT]{.k} → **1 Edit**. Llena una fila por muestra: **CLONA** (1 WT, 2 A, 3 B, 4 C, 5 D, 6 E, 7 X), **T**, **XV**, **GLC**, **LAC**, **GLN**, **GLU** y **PROT** (mg/L). Usa −1 para lo no medido. Todas las columnas deben tener el mismo largo. Dentro de cada clona, las filas van en orden de tiempo; las clonas pueden mezclarse.
3. HOSTCELL → **4** → **CALCULAR**. Llena **MU**, **IVCD**, **QGLC**, **QLAC**, **QGLN**, **QGLU** y **QP** (a la derecha en STAT → 1). Cada valor corresponde al intervalo que termina en esa fila; 0 = sin intervalo.
4. **GRAFICAR** dibuja cualquier columna contra el tiempo, con una curva y una etiqueta por clona.

La unidad de tiempo de la hoja (horas o días) se cambia en el mismo menú. μ e IVCD salen en esa unidad; las q en pmol/cél/d y qP en pg/cél/d.

::: pantallas
![Gráfica de la hoja: una curva por clona](../capturas/hoja_grafica.png)
:::

## Fórmulas

| Cálculo | Fórmula |
|---|---|
| Xv, X muertas (×10⁶/mL) | células / cuadros · dilución · 0.01 |
| Viabilidad | vivas / (vivas + muertas) · 100 |
| Inóculo | V1 = C2 · Vpase / C1; medio = Vpase − V1 |
| Alimentación | V = (meta − medido) · Vcultivo / (stock − meta) |
| μ, td | μ = ln(X1/X0)/Δt; td = ln 2/μ |
| IVCD | (X1 − X0)·Δt / ln(X1/X0); X0·Δt si X0 = X1 |
| q (pmol/cél/d) | 24 · (C0 − C1)(mM) / IVCD(×10⁶ cél·h/mL) |
| qP (pg/cél/d) | 24 · (P1 − P0)(mg/L) / IVCD |

# Ecuaciones con PlySmlt2

## Ecuación de segundo grado

Ejemplo: **x² − 5x + 6 = 0**.

1. [APPS]{.k} → **PlySmlt2** → [ENTER]{.k} (pantalla de presentación) → **1 POLY ROOT FINDER**.
2. En **ORDER** mueve el cursor al **2** y pulsa [ENTER]{.k}. Deja REAL y pulsa **NEXT** ([GRAPH]{.k}).
3. Teclea los coeficientes: a2 = 1, a1 = −5 (con [(-)]{.k}), a0 = 6, cada uno con [ENTER]{.k}.
4. **SOLVE** ([GRAPH]{.k}): x1 = 3, x2 = 2.

::: pantallas
![1. Orden 2](../capturas/ply_modo.png)

![2. Coeficientes](../capturas/ply_coef.png)

![3. Raíces](../capturas/ply_raices.png)
:::

- Las teclas debajo de la pantalla ([Y=]{.k} [WINDOW]{.k} [ZOOM]{.k} [TRACE]{.k} [GRAPH]{.k}) ejecutan los rótulos de la última línea.
- Si las raíces son complejas, elige **a+bi** en la pantalla de modo; con REAL avisa que no hay raíces reales.
- **COEF** ([ZOOM]{.k}) regresa a los coeficientes; **STO** guarda las raíces en variables; **MAIN** ([Y=]{.k}) vuelve al menú, y **6 QUIT POLYSMLT** sale.
- Para polinomios de mayor grado, cambia ORDER (hasta 10).

## Sistema de ecuaciones

Ejemplo: **2x + y = 5** y **x − y = 1**.

1. Menú de PlySmlt2 → **2 SIMULT EQN SOLVER**.
2. **EQUATIONS** = 2, **UNKNOWNS** = 2 (cursor y [ENTER]{.k}) → **NEXT** ([GRAPH]{.k}).
3. Llena la matriz del sistema por filas: coeficientes y, tras la barra, el lado derecho. Fila 1: 2, 1, 5. Fila 2: 1, −1, 1.
4. **SOLVE** ([GRAPH]{.k}): x1 = 2, x2 = 1.

::: pantallas
![1. Tamaño](../capturas/sis_modo.png)

![2. Matriz del sistema](../capturas/sis_matriz.png)

![3. Solución](../capturas/sis_solucion.png)
:::

Si el sistema no tiene solución única, lo indica; con infinitas soluciones da la forma general en función de una variable libre. Admite hasta 10 ecuaciones y 10 incógnitas.

# Matrices

Las matrices vienen en el sistema; no requieren app.

1. **Crear:** [2nd]{.k} [x⁻¹]{.k} (MATRIX) → **EDIT** → **1 [A]**. Teclea filas, [ENTER]{.k}, columnas, [ENTER]{.k}, y luego los valores. Sal con [2nd]{.k} [MODE]{.k}.
2. **Usar:** en la pantalla principal, inserta [A] con [2nd]{.k} [x⁻¹]{.k} → **1**.

| Operación | Se escribe | Dónde |
|---|---|---|
| Suma, resta, producto | `[A]+[B]`, `[A]-[B]`, `[A][B]` | — |
| Inversa | `[A]⁻¹` | tecla [x⁻¹]{.k} |
| Determinante | `det([A])` | MATRIX → MATH → 1 |
| Transpuesta | `[A]ᵀ` | MATRIX → MATH → 2 |
| Forma escalonada reducida | `rref([A])` | MATRIX → MATH → B |
| Identidad n×n | `identity(n)` | MATRIX → MATH → 5 |
| Resultado en fracciones | `[A]⁻¹►Frac` | MATH → 1 |

Un sistema **Ax = b** también se resuelve con `[A]⁻¹[B]`, donde [B] es una columna con el lado derecho. Para guardar un resultado: `[A]⁻¹→[C]` (la flecha es [STO→]{.k}).

# Solver: despejar cualquier variable

[MATH]{.k} → **B Solver** (o [MATH]{.k} y [↑]{.k}). La ecuación se escribe igualada a cero.

::: pantallas
![El Solver: eqn:0=](../capturas/solver.png)
:::

Ejemplo, dilución **C1V1 = C2V2**: ¿cuánto stock de 200 mM para 50 mL a 4 mM?

1. En `eqn:0=` teclea `C*V-D*W` (letras con [ALPHA]{.k}) y pulsa [ENTER]{.k}.
2. Llena C = 200, D = 4, W = 50.
3. Pon el cursor en **V** y pulsa [ALPHA]{.k} [ENTER]{.k} (SOLVE): V = 1 mL.

El Solver recuerda la ecuación; para otra, borra la línea con [↑]{.k} hasta `eqn:` y [CLEAR]{.k}.

# Derivadas, integrales y sumatorias

La TI-84 Plus las calcula **numéricamente** en un punto o en un intervalo, con unos 10 dígitos. No da la fórmula de la derivada ni de la integral: eso requiere un álgebra simbólica, que esta calculadora no tiene (ver la nota al final).

| Necesito | Teclas | Ejemplo |
|---|---|---|
| Derivada en un punto | [MATH]{.k} → **8** nDeriv( | d/dx(X²) en X = 3 → 6 |
| Integral definida | [MATH]{.k} → **9** fnInt( | ∫ X² dX de 0 a 3 → 9 |
| Sumatoria | [MATH]{.k} → **0** Σ( | Σ de K = 1 a 10 de K → 55 |

Con la pantalla en **MathPrint** (la de fábrica) aparece una plantilla con recuadros: escribe la función en uno y muévete al siguiente con las flechas. Dentro de un programa o en modo CLASSIC se escribe en una línea: `nDeriv(X²,X,3)`, `fnInt(X²,X,0,3)`. La variable X sale con la tecla [X,T,θ,n]{.k}.

**Sobre una gráfica:** escribe la función en [Y=]{.k}, pulsa [GRAPH]{.k} y luego [2nd]{.k} [TRACE]{.k} (CALC):

- **6 dy/dx**: muévete al punto con las flechas o teclea el valor de X y pulsa [ENTER]{.k}.
- **7 ∫f(x)dx**: teclea el límite inferior, [ENTER]{.k}, el superior, [ENTER]{.k}. Sombrea el área y da su valor.
- **2 zero**, **3 minimum**, **4 maximum**, **5 intersect**: raíces, extremos y cruces de curvas.

**Derivadas simbólicas.** Se probó la app Symbolic (2002), que da la derivada como fórmula. En esta calculadora no funciona junto con zStart, que hace falta para correr HOSTCELL desde la flash, así que se quitó. Para derivadas e integrales con fórmula, usa Mathematica en la PC.

# Química y unidades

## zChem: masa molar

**zChem y HOSTCELL se turnan.** Las dos necesitan el mismo gancho del sistema, y la cadena de zStart que debía compartirlo no funciona en esta calculadora (se probó). Para usar zChem: [APPS]{.k} → **zChem**, y [ENTER]{.k} en sus dos pantallas de ayuda. Mientras zChem esté activa, HOSTCELL da ERR:ARCHIVED. Para volver a HOSTCELL: [APPS]{.k} → **zStart** → **Quit**.

::: pantallas
![zChem: glucosa y otras](../capturas/zchem.png)
:::

En la pantalla principal, escribe la fórmula entre signos **?** ([ALPHA]{.k} [(-)]{.k}) y pulsa [ENTER]{.k}. Cada letra se teclea con [ALPHA]{.k} y la tecla de la letra; los números, normal. La segunda letra de un símbolo va **en minúscula** (Cu, Na, Cl): zStart deja activas las minúsculas, y se escriben pulsando [ALPHA]{.k} dos veces antes de la letra (el cursor muestra una *a* minúscula).

Para `?CuSO4?`: [ALPHA]{.k} [(-)]{.k} · [ALPHA]{.k} C · [ALPHA]{.k} [ALPHA]{.k} u · [ALPHA]{.k} S · [ALPHA]{.k} O · [4]{.k} · [ALPHA]{.k} [(-)]{.k} · [ENTER]{.k}. Fíjate en el cursor: **A** es mayúscula, **a** minúscula; si se queda en minúsculas, pulsa [ALPHA]{.k} hasta que vuelva el cursor normal. Si escribes «CU» en mayúsculas, zChem lo toma como C y U y da un resultado equivocado o un error.

Ejemplos:

| Fórmula | Resultado (g/mol) |
|---|---|
| `?H2O?` | 18.02 |
| `?NH3?` | 17.04 |
| `?C6H12O6?` (glucosa) | 180.18 |
| `?CuSO4?` | ≈ 159.6 |
| `?Fe3(PO4)2?` | ≈ 357.5 |

zChem usa masas atómicas con dos decimales: la glucosa da 180.18 en vez de 180.156. Para un medio de cultivo sobra; si necesitas más precisión, usa Periodic.

El resultado queda en **Ans**. Para 1 L de NaCl 150 mM: `?NaCl?` y luego `Ans*0.15` → 8.77 g.

Si `?…?` da ERR:SYNTAX, zChem no está activa: [APPS]{.k} → **zChem** ([ENTER]{.k} [ENTER]{.k}).

## Periodic: tabla periódica

[APPS]{.k} → **Periodic**. Muévete por la tabla con las flechas; arriba aparecen el nombre, el símbolo y el número atómico. Las teclas bajo la pantalla abren los rótulos de la última línea: **INFO** muestra las propiedades del elemento, incluida la masa atómica; **LIST** lista los elementos por nombre, símbolo o número; **QUIT** ([GRAPH]{.k}) sale.

::: pantallas
![Periodic](../capturas/periodic.png)

![SciTools](../capturas/scitools.png)
:::

## SciTools

[APPS]{.k} → **SciTools** → [ENTER]{.k}:

- **1 SIG-FIG CALCULATOR:** opera y redondea respetando cifras significativas.
- **2 UNIT CONVERTER:** longitud, área, volumen, tiempo, temperatura, masa, fuerza, presión, energía y otras.
- **3 DATA/GRAPHS WIZARD:** introduce datos, grafica y ajusta una regresión guiada paso a paso.
- **4 VECTOR CALCULATOR:** suma de vectores y componentes.

**EXIT** ([Y=]{.k}) sale.

# Estadística y regresión

1. [STAT]{.k} → **1 Edit**: datos en L1 (x) y L2 (y). Para vaciar una columna, sube al nombre (L1), [CLEAR]{.k}, [ENTER]{.k}.
2. [STAT]{.k} → **CALC** → **4 LinReg(ax+b)** → [ENTER]{.k}: pendiente a, ordenada b, r y r².
3. Para usar la recta, por ejemplo en una curva estándar de Bradford: concentración = (absorbancia − b)/a.

r y r² aparecen porque zStart deja **DiagnosticOn**. Si no aparecen: [2nd]{.k} [0]{.k} (CATALOG) → **DiagnosticOn** → [ENTER]{.k} [ENTER]{.k}.

**1-Var Stats** ([STAT]{.k} → CALC → 1) da media, desviación estándar (Sx) y n de una lista, útil para réplicas.

**Crecimiento celular.** Con el tiempo en L1 y Xv en L2, [STAT]{.k} → CALC → **0 ExpReg** ajusta y = a·bˣ. La tasa de crecimiento es **μ = ln(b)**, en la unidad de tiempo de L1, y td = ln 2/μ. Para calcularla, teclea `ln(b)`; la b está en [VARS]{.k} → 5 Statistics → EQ. Si el cultivo llega a fase estacionaria, **B Logistic** ajusta una curva logística. Para Michaelis-Menten, la recta de Lineweaver-Burk (1/v contra 1/[S]) se ajusta con LinReg: Vmax = 1/b y Km = a/b.

**Pruebas estadísticas:** [STAT]{.k} → **TESTS**: t de Student para una o dos muestras (2 T-Test), ANOVA, χ² e intervalos de confianza.

# Ayuda en la calculadora: CtlgHelp

En **CATALOG** ([2nd]{.k} [0]{.k}) o en cualquier menú, pon el cursor sobre un comando y pulsa [+]{.k}. Aparece su sintaxis; con [ENTER]{.k} lo pega en la pantalla. Si no responde, abre [APPS]{.k} → **CtlgHelp** una vez para activarla.

# zStart

zStart permite correr programas archivados (en la flash). Gracias a él, HOSTCELL sobrevive a un borrado de RAM y deja más memoria para datos. Ya está configurado; su configuración también vive en la flash.

- **Si la calculadora no arranca bien**, enciéndela con [VARS]{.k} presionada: zStart no hará nada.
- **No uses «Run on RAM Clear»**: parchea el sistema operativo.
- Mientras su menú está abierto, la calculadora no responde por USB.

**Configuración** (solo en una calculadora nueva): APPS → zStart → **Install** = Yes; **Catalog Help** activado; **Set defaults** → **Diagnostic** On; **Next** → **Program settings** → **Run from home** = Yes; **Quit**.

**Parser chain** (encadenar otra app al gancho de zStart) no funciona en esta calculadora: se probó con zChem y con Symbolic y ninguna respondió. Por eso zChem y HOSTCELL se turnan: abrir zStart activa HOSTCELL; abrir zChem activa las masas molares.

# Mantenimiento

## Exportar los datos (Ubuntu)

Sal de HOSTCELL y deja la calculadora conectada en la pantalla principal. En la carpeta del repositorio:

```
./exportar 2026-12-29_cultivo
```

Crea, solo si hay datos, `_hoja.csv`, `_conteos.csv`, `_alimentaciones.csv` y `_cineticas.csv`. Nunca sobrescribe un archivo. **Exporta con frecuencia: los datos son lo único que no se puede recuperar.**

## Pilas

Usa cuatro AAA y una pila de respaldo de botón. Cambia **una sola cosa a la vez**: nunca quites las AAA y la de respaldo al mismo tiempo. Exporta antes de cambiarlas.

## Si se borra la RAM

Se pierden las listas de datos y el reloj. Quedan las apps, HOSTCELL y la configuración de zStart.

1. [APPS]{.k} → **zStart** → **Quit**: reactiva la ejecución de programas archivados.
2. Con la PC: `./instalar` pone el reloj y repone lo que falte.

## Reloj

MODE → segunda página → **SET CLOCK**. `./instalar` y `./ti reloj` lo ponen con la hora de la PC.

::: pantallas
![MODE, página 2: reloj](../capturas/reloj.png)
:::

## Reinstalar todo o preparar una calculadora nueva (Ubuntu)

Con la calculadora encendida, en la pantalla principal y conectada:

```
./preparar    # solo la primera vez en cada PC
./instalar    # apps, HOSTCELL y reloj
```

Después configura zStart (sección anterior) y corre `./instalar` otra vez para que HOSTCELL pase a la flash. Desde Windows o macOS se puede pasar `HOSTCELL.8xp` y las apps con TI Connect CE, pero sin zStart HOSTCELL debe quedar en RAM.

# Problemas frecuentes

| Síntoma | Causa y solución |
|---|---|
| **ERR:ARCHIVED** al correr HOSTCELL | zStart no está activo: pasa tras un borrado de RAM o después de usar zChem. APPS → zStart → Quit. |
| **ERR:SYNTAX** en una cuenta | Usaste [−]{.k} en lugar de [(-)]{.k}, o falta un paréntesis. Elige **2:Goto** para ver dónde. |
| **ERR:DIM MISMATCH** | En la hoja, las columnas no tienen el mismo largo; en matrices, los tamaños no son compatibles. |
| **ERR:MEMORY** | RAM llena. [2nd]{.k} [+]{.k} → **2 Mem Mgmt/Del** para borrar lo que sobre (exporta antes). |
| Una app no responde | [2nd]{.k} [MODE]{.k}, o la tecla de salir de su última línea. Si sigue trabada, quita una pila AAA y vuelve a encender con [VARS]{.k} presionada. |
| La PC dice «La calculadora no responde» | La calculadora está dentro de un programa o una app. Sal a la pantalla principal. |
| `?H2O?` da ERR:SYNTAX | zChem no está activa: APPS → zChem → ENTER ENTER. HOSTCELL dejará de correr hasta abrir zStart. |
| Pantalla muy clara u oscura | [2nd]{.k} y [↑]{.k} o [↓]{.k}. |

::: {.referencia}
# Referencia rápida

| Quiero… | Teclas |
|---|---|
| Abrir HOSTCELL | [PRGM]{.k} → HOSTCELL → [ENTER]{.k} [ENTER]{.k} |
| Ecuación de 2.º grado | [APPS]{.k} PlySmlt2 → 1 → ORDER 2 → NEXT → coeficientes → SOLVE |
| Sistema de ecuaciones | [APPS]{.k} PlySmlt2 → 2 → tamaño → NEXT → matriz → SOLVE |
| Matriz | [2nd]{.k} [x⁻¹]{.k} → EDIT; `[A]⁻¹`, `det(`, `rref(` |
| Despejar una variable | [MATH]{.k} → B Solver → `0=…` → [ALPHA]{.k} [ENTER]{.k} |
| Derivada en un punto | [MATH]{.k} → 8 nDeriv( |
| Integral definida | [MATH]{.k} → 9 fnInt(, o en la gráfica [2nd]{.k} [TRACE]{.k} → 7 |
| μ de una curva de crecimiento | [STAT]{.k} → CALC → 0 ExpReg; μ = ln(b) |
| Masa molar | [APPS]{.k} zChem; luego `?H2O?` [ENTER]{.k} (? = [ALPHA]{.k} [(-)]{.k}) |
| Volver a HOSTCELL tras zChem | [APPS]{.k} zStart → Quit |
| Masa atómica | [APPS]{.k} Periodic |
| Convertir unidades | [APPS]{.k} SciTools → 2 |
| Regresión lineal | [STAT]{.k} → CALC → 4 |
| Media y desviación | [STAT]{.k} → CALC → 1 |
| Ayuda de un comando | cursor sobre el comando → [+]{.k} |
| Último resultado | [2nd]{.k} [(-)]{.k} (Ans) |
| Volver a la pantalla principal | [2nd]{.k} [MODE]{.k} (QUIT) |
| Exportar datos (PC) | `./exportar nombre` |
| Reinstalar (PC) | `./preparar` y `./instalar` |
| Tras un borrado de RAM | APPS → zStart → Quit |
:::
