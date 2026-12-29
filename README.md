# HostCell-84 · 2.0

Kit de bolsillo para bioingeniería en una TI-84 Plus monocromática (probado con OS 2.55). El núcleo es **HOSTCELL**, un programa propio en TI-BASIC para el cultivo celular de rutina. Lo acompañan apps ya existentes, oficiales de Texas Instruments y de la comunidad, para el resto del trabajo: ecuaciones, unidades, química y ayuda. Este repositorio deja una calculadora vacía o nueva igual que la original con un solo comando.

| En la calculadora | Origen | Para qué |
|---|---|---|
| **HOSTCELL** (PRGM) | este repositorio | Conteo y pase, alimentación, cinética y hoja de cultivo |
| **PlySmlt2** (APPS) | TI | Ecuaciones de 2.º grado (y polinomios hasta grado 10) y sistemas de hasta 10 ecuaciones |
| **SciTools** (APPS) | TI | Conversión de unidades, constantes, cifras significativas, asistente de datos y gráficas |
| **Periodic** (APPS) | TI | Tabla periódica con masas atómicas |
| **CtlgHelp** (APPS) | TI | Ayuda de sintaxis de cualquier comando |
| **zStart** (APPS) | comunidad ([ticalc.org](https://ticalc.org/archives/files/fileinfo/429/42907.html)) | Corre programas archivados: HOSTCELL vive en la flash y deja la RAM para datos |
| **zChem** (APPS) | comunidad (viene con zStart) | Masa molar de una fórmula: `?C6H12O6?` da 180.18. Se turna con HOSTCELL (ver abajo) |
| Matrices, Solver, estadística | ya vienen en el sistema | Ver [Herramientas de la calculadora](#herramientas-de-la-calculadora) |

HOSTCELL toma las fórmulas de [CellSplit](https://github.com/ebalderasr/CellSplit) y [PulseGrowth](https://github.com/ebalderasr/PulseGrowth). Tiene cuatro apps y un visor de lo guardado. Guardar es opcional, para que la calculadora no se llene.

![Menú principal](capturas/menu.png)

## Manual de uso

**[MANUAL.pdf](MANUAL.pdf)** (13 páginas, con capturas reales) explica cómo usar la calculadora con todo lo instalado. Su fuente es [`manual/MANUAL.md`](manual/MANUAL.md); `./manual/generar` lo vuelve a crear (requiere pandoc y Chrome). Resumen:

| Capítulo | Lo esencial |
|---|---|
| Qué hay en la calculadora | HOSTCELL en PRGM; PlySmlt2, SciTools, Periodic, CtlgHelp, zStart y zChem en APPS. La RAM (24 KB) guarda datos y se puede borrar; la flash (480 KB) guarda apps y HOSTCELL. |
| Teclado | `2nd` amarilla, `ALPHA` verde, `2nd` `MODE` = QUIT a la pantalla principal, `2nd` `(-)` = Ans, `(-)` negativo y `−` resta. |
| HOSTCELL | PRGM → HOSTCELL → ENTER ENTER. Formulario: se teclea en el campo, ENTER avanza y en el último calcula, −1 = no medido, Xv en 10⁶/mL. Conteo y pase, alimentación, cinética, hoja de cultivo (STAT → 1) y guardados. |
| Ecuaciones | APPS → PlySmlt2 → 1 (ORDER 2, coeficientes, SOLVE con GRAPH) para 2.º grado; → 2 (tamaño, matriz del sistema, SOLVE) para sistemas. |
| Matrices | `2nd` `x⁻¹` → EDIT; en la pantalla principal `[A]⁻¹`, `det(`, `[A]ᵀ`, `rref(`, `►Frac`. |
| Solver | MATH → B; `0=C*V-D*W`, valores conocidos, cursor en la incógnita, `ALPHA` ENTER. |
| Derivadas e integrales | Numéricas: MATH → 8 nDeriv( (derivada en un punto), → 9 fnInt( (integral definida), → 0 Σ(; sobre la gráfica, 2nd TRACE → 6 dy/dx y 7 ∫f(x)dx. No hay derivadas simbólicas (ver abajo). |
| Química y unidades | zChem (APPS → zChem, ENTER ENTER): `?C6H12O6?` ENTER → 180.18; segunda letra en minúscula con `ALPHA` `ALPHA`. Mientras está activa, HOSTCELL no corre: APPS → zStart → Quit lo regresa. Periodic para masas atómicas; SciTools → 2 para convertir unidades. |
| Estadística | STAT → CALC → 4 LinReg (r y r² activados), → 1 1-Var Stats, → 0 ExpReg para crecimiento (μ = ln b) y → B Logistic; STAT → TESTS para t, ANOVA y χ². |
| Ayuda | CtlgHelp: cursor sobre un comando y `+`. |
| zStart | Corre HOSTCELL desde la flash. Si no arranca, encender con VARS presionada. No usar «Run on RAM Clear». |
| Mantenimiento | `./exportar` a CSV a menudo; cambiar pilas de una en una; tras un borrado de RAM, APPS → zStart → Quit; reinstalar con `./preparar` y `./instalar`. |
| Problemas | ERR:ARCHIVED → APPS → zStart → Quit (tras un borrado de RAM o tras usar zChem); ERR:SYNTAX → `−` en vez de `(-)`; ERR:MEMORY → `2nd` `+` → 2. |

## Instalación

### Todo, desde Ubuntu (recomendado)

Con la calculadora encendida, en la pantalla principal y conectada por USB:

```sh
./preparar    # solo la primera vez en cada PC: bibliotecas de TiLP y tivars en .local/
./instalar    # apps de TI, HOSTCELL y el reloj
```

`./instalar` baja las apps de education.ti.com y ticalc.org a `apps/` y comprueba su huella SHA-256 contra [`apps.json`](apps.json). Instala solo las que falten, unos 10 s por app, y siempre reenvía HOSTCELL; si zStart está instalado, lo envía archivado (a la flash). Las listas con datos no se tocan. Al final pone fecha y hora de la PC (24 h, día/mes/año) y muestra la memoria libre. Se puede repetir sin riesgo.

- `./instalar --todo` añade **CellSheet**, una hoja de cálculo de 106 KB. Es opcional: la hoja de HOSTCELL cubre lo básico.
- Las apps no están en Git: no son nuestras para redistribuirlas. Descargarlas implica aceptar la [licencia de TI](https://education.ti.com/en/software/details/en/8F4407F7482A4E92819F96EB8F998E2F/83sciencetoolsforti83plus.html).
- Para agregar otra app, añádela a `apps.json` con su URL y su SHA-256.

En Ubuntu de escritorio el USB funciona sin sudo. Si en otra distribución sale «Comprueba la conexión USB», falta una regla udev para el dispositivo `0451:e003`.

### Configurar zStart (una vez por calculadora, a mano)

zStart no atiende el USB mientras muestra su menú, así que esto se hace con las teclas. Su configuración queda archivada y sobrevive a un borrado de RAM.

1. APPS → **zStart**. **Install** → Yes (interruptor general).
2. **Catalog Help** → activado (evita que se trabe CtlgHelp).
3. **Set defaults** → **Diagnostic** On (r y r² en las regresiones) → Back.
4. **Next** → **Program settings** → **Run from home** → Yes. Esto permite correr programas archivados.
5. **Quit**.

**Parser chain** no funciona en esta calculadora: se probó con zChem y con Symbolic, encadenadas a zStart, y ninguna respondió. zChem sí funciona sola (APPS → zChem → ENTER ENTER), pero toma el gancho del intérprete y HOSTCELL archivado da ERR:ARCHIVED hasta abrir APPS → zStart → Quit. Las dos se turnan.

**No uses «Run on RAM Clear»**: parchea el sistema operativo. Si la calculadora no arranca bien, enciéndela manteniendo **VARS** y zStart no hará nada.

Después corre `./instalar` otra vez para que HOSTCELL pase a la flash. En PRGM aparece como `*HOSTCELL`; se ejecuta igual (PRGM → HOSTCELL → ENTER → ENTER).

### Solo HOSTCELL, desde Windows o macOS

1. Descarga [`HOSTCELL.8xp`](HOSTCELL.8xp).
2. Pásalo a la calculadora con [TI Connect CE](https://education.ti.com/en/products/computer-software/ti-connect-ce-sw).
3. En la calculadora: PRGM → HOSTCELL → ENTER → ENTER.

Necesita unos 8 KB de RAM libres. Funciona en la TI-84 Plus y la TI-84 Plus Silver Edition monocromáticas. No está probado en los modelos a color (CSE/CE), que además usan otras versiones de las apps.

### Si se borra la RAM

Un borrado de RAM (pilas, reinicio, error grave) quita los datos de HOSTCELL (sus listas) y el reloj. **No** quita las apps, la configuración de zStart ni HOSTCELL archivado, que viven en la flash. Después de un borrado:

1. Abre APPS → **zStart** → **Quit** una vez: reactiva «Run from home», sin el que un programa archivado no corre.
2. Si tienes la PC a mano, `./instalar` pone el reloj y repone lo que falte. Exporta los datos a CSV con frecuencia (ver [Exportar a CSV](#exportar-a-csv-ubuntu)).

## Cómo se meten los datos

Todas las apps usan el mismo formulario:

- El cursor `>` marca el campo activo. **Teclea el número directamente**: dígitos, `.` y `(-)`. **DEL** borra el último dígito.
- **ENTER** o **↓/→** pasan al siguiente campo; **↑/←** regresan al anterior.
- **ENTER en el último campo calcula.**
- Si pasas por un campo sin teclear, conserva el valor que muestra. Los valores se recuerdan para la próxima vez.
- **CLEAR** borra lo que estás tecleando; si no tecleaste nada, sale del formulario.
- **-1 = no medido.**
- **Xv siempre en ×10⁶ células/mL.**

## Apps de HOSTCELL

| Opción | Campos | Resultado |
|---|---|---|
| 1 Conteo y pase | vivas, muertas, cuadros y dilución | Xv, X muertas, viabilidad, células por cuadro y diagnóstico (óptimo con 10 a 50 por cuadro). Opcional: **CALCULAR PASE** con C1 (el Xv, ya puesto), volumen del pase y C2 inicial → inóculo y medio. |
| 2 Alimentación | glucosa (g/L) y Gln (mM) medidas en el YSI, metas, stocks (200 g/L y 200 mM por defecto), Xv y volumen del cultivo | mL de cada stock y volumen final. Pon -1 en lo que no midas. |
| 3 Cinética | tiempo, Xv, glucosa y lactato (g/L), Gln y Glu (mM), en columnas INI y FIN; el tiempo en horas o días | μ (h⁻¹ y d⁻¹), td, X1/X0, IVCD y q de cada metabolito medido en ambos puntos. Sin Xv da la tasa volumétrica en mM/d. Solo exige los dos tiempos. |
| 4 Hoja cultivo | se edita en STAT → 1 | μ, IVCD acumulada, q y qP por intervalo, y gráficas con una curva por clona. |
| 5 Guardados | — | Cuántos conteos, alimentaciones y cinéticas hay guardados; opción para borrarlos. |

Al terminar cada app aparece un menú con **GUARDAR**, **CORREGIR** (regresa al formulario con los mismos valores) y **MENU**.

![Alimentación](capturas/alimentacion.png)

### Signo de las q

Positivo = consumo; negativo = producción. El lactato y el glutamato suelen salir negativos.

### Hoja de cultivo

1. En HOSTCELL → 4 → **EDITAR DATOS**. El programa termina y explica las columnas.
2. En STAT → 1 llena una fila por muestra: **CLONA** (1 WT, 2 A, 3 B, 4 C, 5 D, 6 E, 7 X), **T**, **XV**, **GLC**, **LAC**, **GLN**, **GLU** y **PROT** (mg/L). Pon -1 en lo no medido. Todas las columnas deben tener el mismo largo. Las filas de cada clona deben ir en orden de tiempo; las clonas pueden mezclarse.
3. Vuelve a HOSTCELL → 4 → **CALCULAR**. Llena **MU**, **IVCD**, **QGLC**, **QLAC**, **QGLN**, **QGLU** y **QP**, que se ven en STAT → 1 a la derecha. Cada valor es del intervalo que termina en esa fila. 0 = sin intervalo (primera fila de la clona o dato faltante).
4. **GRAFICAR** dibuja cualquier columna contra el tiempo, con una curva y una etiqueta por clona.

La unidad de tiempo de la hoja (horas o días) se cambia en el mismo menú. μ e IVCD salen en esa unidad; las q siempre en pmol/cél/d y qP en pg/cél/d.

![Gráfica de la hoja](capturas/hoja_grafica.png)

## Herramientas de la calculadora

Guía rápida para quien no ha usado la TI-84 Plus más allá de lo básico. `2nd` es la tecla amarilla y `ALPHA` la verde.

### Ecuación de 2.º grado (PlySmlt2)

APPS → **PlySmlt2** → ENTER → 1 POLY ROOT FINDER. En ORDER elige 2 y pulsa NEXT (tecla GRAPH). Teclea a, b y c de ax² + bx + c = 0 y pulsa SOLVE (GRAPH). Da las dos raíces, también complejas si las hay. Para un polinomio de grado mayor, cambia ORDER (hasta 10).

### Sistema de ecuaciones (PlySmlt2)

APPS → **PlySmlt2** → 2 SIMULT EQN SOLVER. Elige el número de ecuaciones y de incógnitas y pulsa NEXT. Llena los coeficientes y el lado derecho y pulsa SOLVE. Si el sistema no tiene solución única, lo dice; con infinitas soluciones da la forma general. Admite hasta 10 ecuaciones.

### Matrices (ya vienen en el sistema)

1. `2nd` `x⁻¹` (MATRIX) → EDIT → 1 [A]. Teclea filas × columnas y los valores; sal con `2nd` MODE (QUIT).
2. En la pantalla principal, saca [A] con `2nd` `x⁻¹` → 1 y opera:

| Operación | Se escribe | Menú |
|---|---|---|
| Suma, resta, producto | `[A]+[B]`, `[A]-[B]`, `[A][B]` | — |
| Inversa | `[A]⁻¹` | tecla `x⁻¹` |
| Determinante | `det([A])` | MATRIX → MATH → 1 |
| Transpuesta | `[A]ᵀ` | MATRIX → MATH → 2 |
| Forma escalonada reducida | `rref([A])` | MATRIX → MATH → B |
| Matriz identidad n×n | `identity(n)` | MATRIX → MATH → 5 |

Con MATH → 1 ►Frac al final, el resultado sale en fracciones: `[A]⁻¹►Frac`. Un sistema Ax = b también se resuelve como `[A]⁻¹[B]`, con b en [B] como una columna.

### Otras

- **Solver** (MATH → B; o MATH y ↑, que salta a la última opción): despeja cualquier variable de una ecuación, por ejemplo C1V1 = C2V2. Escribe `0 = C*V-D*W`, pon los valores conocidos y, con el cursor en la incógnita, pulsa `ALPHA` ENTER (SOLVE).
- **SciTools** (APPS): 2 UNIT CONVERTER para unidades (longitud, volumen, masa, temperatura, presión, energía…); 1 SIG-FIG CALCULATOR para operar respetando cifras significativas; 3 DATA/GRAPHS WIZARD para regresiones guiadas.
- **Periodic** (APPS): tabla periódica; INFO muestra las propiedades del elemento, incluida la masa atómica, y LIST los lista por nombre, símbolo o número.
- **CtlgHelp** (APPS → CtlgHelp → ENTER una vez para activarla): en CATALOG (`2nd` 0) o en cualquier menú, coloca el cursor sobre un comando y pulsa `+`. Aparece su sintaxis y, con ENTER, la pega en la pantalla.
- **Estadística**: STAT → EDIT para listas; STAT → CALC → 4 LinReg(ax+b) para regresión lineal, por ejemplo una curva estándar de Bradford. Para ver r y r², activa DiagnosticOn: MODE → página 2 → STAT DIAGNOSTICS → ON.
- **zChem**: APPS → zChem → ENTER ENTER para activarla. En la pantalla principal escribe la fórmula entre signos `?` (ALPHA y `(-)`); la segunda letra de cada símbolo va en minúscula (`ALPHA` `ALPHA`, activadas por zStart). Pulsa ENTER: `?H2O?` → 18.02, `?NH3?` → 17.04, `?C6H12O6?` → 180.18 (masas con dos decimales). Admite paréntesis: `?Fe3(PO4)2?`. El resultado queda en Ans. Mientras zChem está activa, HOSTCELL da ERR:ARCHIVED: APPS → zStart → Quit lo regresa.
- **Derivadas e integrales numéricas**: MATH → 8 `nDeriv(X²,X,3)` = 6; MATH → 9 `fnInt(X²,X,0,3)` = 9. En MathPrint aparecen como plantillas. Sobre una gráfica: 2nd TRACE (CALC) → 6 dy/dx y 7 ∫f(x)dx.
- **Crecimiento**: STAT → CALC → 0 ExpReg con t en L1 y Xv en L2; μ = ln(b).
- **Finance** (APPS → 1, ya viene): valor del dinero en el tiempo.

### Probado y descartado

- **Symbolic** (Detached Solutions, 2002): derivadas simbólicas. Necesita los ganchos de intérprete, teclado y tokens. Con zStart (que corre HOSTCELL desde la flash) no funciona: zStart lo encadena, pero ni `real(n,…)` ni su menú MATH MATH responden. Se quitó el 29 dic 2026.
- **Parser chain de zStart**: tampoco funciona con zChem. zChem sola sí funciona, así que zChem y HOSTCELL archivado se turnan.
- **App4Calc** (2014): son 5 apps, 6 programas y 4 imágenes, sin documentación; incluye Omnicalc, que también pide el gancho del intérprete.
- No hay álgebra simbólica (CAS) para la TI-84 Plus monocromática; KhiCAS y PineappleCAS son solo para la CE.

## Fórmulas

| Cálculo | Fórmula |
|---|---|
| Xv, X muertas (×10⁶/mL) | células / cuadros · dilución · 0.01 |
| Viabilidad | vivas / (vivas + muertas) · 100 |
| Inóculo | V1 = C2 · Vpase / C1; medio = Vpase − V1 |
| Alimentación | V = (meta − medido) · Vcultivo / (stock − meta); 0 si ya está en la meta |
| μ, td | μ = ln(X1/X0)/Δt; td = ln 2/μ |
| IVCD | (X1 − X0)·Δt / ln(X1/X0); X0·Δt si X0 = X1 |
| q (pmol/cél/d) | 24 · (C0 − C1)(mM) / IVCD(×10⁶ cél·h/mL); g/L → mM con PM Glc 180.156 y Lac 90.08 |
| qP (pg/cél/d) | 24 · (P1 − P0)(mg/L) / IVCD |

## Pruebas verificadas en la calculadora

- **Conteo** (tecleado en el formulario): 180 vivas, 20 muertas, 4 cuadros, dilución 2 → Xv 0.9, X muertas 0.1, 90 %, óptimo.
- **Alimentación** (tecleada): glucosa 2 → 5 g/L y Gln 2 → 4 mM, stocks 200, 30 mL → 0.462 mL y 0.306 mL; volumen final 30.768 mL.
- **Cinética** (tecleada, en horas): 0 → 24 h, Xv 0.3 → 0.6, Glc 6 → 5.5, Lac 0.2 → 0.5, Gln 4 → 3.5, Glu 0.5 → 0.6 → μ 0.02888 h⁻¹, td 24 h, IVCD 10.3874; qGlc 6.4125, qLac −7.6948, qGln 1.1552 y qGlu −0.231.
- **Hoja**: WT y A, cuatro días cada una (por USB). WT de 0 a 24 h da μ 0.02888, IVCD 10.39, qGlc 6.41 y qP 46.2. Un Glu sin medir deja vacíos sus dos intervalos. La gráfica muestra las dos curvas con su etiqueta.
- **Guardar y exportar** los tres tipos de registro (por USB).

## Exportar a CSV (Ubuntu)

**Sal de HOSTCELL** y, con la calculadora en la pantalla principal y conectada, ejecuta desde esta carpeta:

```sh
./exportar 2026-12-29_cultivo
```

Crea, solo si tienen datos: `_hoja.csv` (con el nombre de la clona y las columnas calculadas), `_conteos.csv`, `_alimentaciones.csv` y `_cineticas.csv`. Lo no medido queda vacío. Nunca sobrescribe un archivo existente.

Los datos viven en RAM: exporta antes de cambiar pilas. La fecha y la hora de los registros vienen del reloj, que `./instalar` (o `./ti reloj`) pone con la hora de la PC. A mano se cambia en MODE → página 2 → SET CLOCK.

## Memoria y variables

- HOSTCELL ocupa unos 8 KB. Archivado con zStart no gasta RAM: quedan unos 23 KB libres para datos (15 KB si va en RAM).
- Las seis apps y HOSTCELL archivado ocupan 152 KB de la flash; quedan 328 KB. PlySmlt2 guarda su configuración en la variable PolyCnfg (RAM).
- Cada registro guardado ocupa 10 o 12 números (unos 110 bytes). Cada fila de la hoja ocupa unos 140 bytes, contando las columnas calculadas.
- **Listas:** ʟHCS (valores recordados), ʟHCN, ʟHAL y ʟHKI (registros guardados), y las de la hoja: ʟCLONA, ʟT, ʟXV, ʟGLC, ʟLAC, ʟGLN, ʟGLU, ʟPROT, ʟMU, ʟIVCD, ʟQGLC, ʟQLAC, ʟQGLN, ʟQGLU y ʟQP.
- **Temporales:** ʟHZF, ʟHZR, ʟHZC, ʟHZU, ʟHZV y ʟHZW (se borran al salir con 6), las letras A–Z, θ y Str0–Str2.

## Desarrollo

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
```

- `build.py` compila y avisa de errores que la calculadora solo daría al ejecutar. En OS 2.55, concatenar el texto vacío `""` da ERR:INVALID DIM y una lista dentro de otra da ERR:SYNTAX. Además, un token de modelos a color hace que el envío falle con el error USB 0x31.
- `./ti send HOSTCELL.8xp` envía el programa (o instala una app `.8xk`), `./ti list` lista variables y apps, `./ti info` muestra sistema y memoria, `./ti reloj` pone la hora, `./ti keys PRGM 1 ENTER` pulsa teclas y `./ti screen x.png` captura la pantalla.
- Para libticalcs, cada orden va en su propia conexión: tras leer la versión o la lista, `isready` deja de contestar. Al instalar apps, la calculadora pide pausas de varios segundos para borrar flash; por eso `ti.py` espera hasta 10 s (con 1.5 s se corta y deja la app a medias). `ticalcs_calc_set_clock` escribe una hora de menos en México; `reloj()` lee lo escrito y compensa.
- El control remoto funciona en la pantalla principal y en Menu, Input y Pause. No funciona en los formularios (esperan teclas con getKey). Leer la RAM o capturar la pantalla mientras corre un formulario interrumpe el programa, y una vez borró la RAM. Por eso los formularios se prueban a mano.
- `./manual/generar` crea `MANUAL.pdf` desde `manual/MANUAL.md` y las capturas de `capturas/` (pandoc y Chrome sin interfaz).
- La instalación local de libticalcs y tivars está en `.local`, excluida de Git. `./preparar` la regenera desde los paquetes de Ubuntu (`libticalcs2-13` y compañía) y PyPI.

Las versiones anteriores (HOSTCELL 0.2, HCREG y CULTIVO) están en `anterior/`.

## Referencias

- [TI Toolkit tivars_lib_py](https://github.com/TI-Toolkit/tivars_lib_py) para la tokenización y los archivos 8xp/8xl.
- [TiLP/tilibs](https://github.com/debrouxl/tilibs) para la transferencia, las teclas remotas y las capturas USB.
- Apps de [Texas Instruments](https://education.ti.com) para TI-83 Plus/TI-84 Plus: PlySmlt2, Science Tools, Periodic Table, Catalog Help y CellSheet.
- [zStart y zChem](https://ticalc.org/archives/files/fileinfo/429/42907.html), de Brian Coventry (thepenguin77), versión 1.3.013.

## Licencia

[MIT](LICENSE).
