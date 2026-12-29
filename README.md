# HostCell-84 · 2.0

**HOSTCELL** es un solo programa en TI-BASIC para el cultivo celular de rutina. Corre en una TI-84 Plus monocromática (probado con OS 2.55). Toma las fórmulas de [CellSplit](https://github.com/ebalderasr/CellSplit) y [PulseGrowth](https://github.com/ebalderasr/PulseGrowth). Tiene cuatro apps y un visor de lo guardado. Guardar es opcional, para que la calculadora no se llene.

![Menú principal](capturas/menu.png)

## Instalación

1. Descarga [`HOSTCELL.8xp`](HOSTCELL.8xp).
2. Pásalo a la calculadora con el cable USB y [TI Connect CE](https://education.ti.com/en/products/computer-software/ti-connect-ce-sw) (Windows o macOS) o [TiLP](https://github.com/debrouxl/tilp_and_gfm) (Linux).
3. En la calculadora: PRGM → HOSTCELL → ENTER → ENTER.

Necesita unos 8 KB de RAM libres. Funciona en la TI-84 Plus y la TI-84 Plus Silver Edition monocromáticas. No está probado en los modelos a color (CSE/CE).

## Cómo se meten los datos

Todas las apps usan el mismo formulario:

- El cursor `>` marca el campo activo. **Teclea el número directamente**: dígitos, `.` y `(-)`. **DEL** borra el último dígito.
- **ENTER** o **↓/→** pasan al siguiente campo; **↑/←** regresan al anterior.
- **ENTER en el último campo calcula.**
- Si pasas por un campo sin teclear, conserva el valor que muestra. Los valores se recuerdan para la próxima vez.
- **CLEAR** borra lo que estás tecleando; si no tecleaste nada, sale del formulario.
- **-1 = no medido.**
- **Xv siempre en ×10⁶ células/mL.**

## Apps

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

Los datos viven en RAM: exporta antes de cambiar pilas. Para que la fecha y la hora de los registros sean correctas, configura el reloj en MODE → SET CLOCK (ahora marca 2001).

## Memoria y variables

- HOSTCELL ocupa unos 8 KB; quedan unos 15 KB libres.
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
- `./ti send HOSTCELL.8xp` envía el programa, `./ti keys PRGM 1 ENTER` pulsa teclas y `./ti screen x.png` captura la pantalla.
- El control remoto funciona en la pantalla principal y en Menu, Input y Pause. No funciona en los formularios (esperan teclas con getKey). Leer la RAM o capturar la pantalla mientras corre un formulario interrumpe el programa, y una vez borró la RAM. Por eso los formularios se prueban a mano.
- La instalación local de libticalcs está en `.local`, excluida de Git.

Las versiones anteriores (HOSTCELL 0.2, HCREG y CULTIVO) están en `anterior/`.

## Referencias

- [TI Toolkit tivars_lib_py](https://github.com/TI-Toolkit/tivars_lib_py) para la tokenización y los archivos 8xp/8xl.
- [TiLP/tilibs](https://github.com/debrouxl/tilibs) para la transferencia, las teclas remotas y las capturas USB.

## Licencia

[MIT](LICENSE).
