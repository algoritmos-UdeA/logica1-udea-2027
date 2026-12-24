# AGENTS.md — Reglas de migración y mantenimiento del curso

Este repositorio aloja el sitio web interactivo y texto guía del curso **Lógica y Representación I** (Universidad de Antioquia), construido con **Quarto** y la extensión **`quarto-live` (Pyodide)** para su publicación en GitHub Pages.

## 1. Reglas inmutables
- `_fuente/` es **estrictamente de solo lectura**. Nunca cree, edite, mueva ni elimine archivos dentro de `_fuente/`.
- **Nunca publique soluciones privadas:** `_fuente/laboratorios/5/solucion/`, cualquier carpeta `solucion/` y las soluciones de evaluaciones parciales no autorizadas deben permanecer fuera del sitio público.
- Todo dato que pueda cambiar entre semestres (periodo, docente, horarios, salones, enlaces a la plataforma virtual, ponderaciones o semanas de evaluaciones) vive exclusivamente en `_variables.yml` y se inserta mediante `{{< var clave >}}`.

## 2. Regla de atemporalidad estricta
- Está prohibido incluir años, periodos académicos (`2026-2`, `2027-1`), fechas calendario (`18 de agosto`, `martes 6 oct`), menciones a festivos, sesiones virtuales por contingencia o referencias relativas al calendario (*«el martes pasado»*, *«antes del festivo»*).
- Toda la navegación y las referencias internas se organizan por **Semana N** (por ejemplo: *«En la Semana 5 se introduce…»*).
- Las indicaciones sobre fechas de entrega o sustentación en laboratorios deben usar `{{< var plataformas.nota_fechas >}}`.
- Al migrar desde `_fuente/teoria/clases/`, realice un **cruce explícito de todas las fuentes** de la semana (diapositivas en `teoria/`, apuntes de `sesion_magistral-N/`, scripts en `teoria/codigo/` y notebooks `.ipynb`) para construir **una única fuente de verdad** en `semanas/semana-XX/notas.qmd`:
  - Elija una única versión canónica y verificada de cada ejemplo de código, eliminando repeticiones entre diapositivas, sesiones y carpetas `codigo_sin_editar/`.
  - Descarte anécdotas logísticas, salidas desactualizadas de notebooks y errores accidentales de pizarra (conserve únicamente los errores pedagógicos intencionales marcados con ⚠️).
  - En semanas con aplicaciones integradoras extensas (Semanas 13–15), mantenga `notas.qmd` centrado en la teoría y ejemplos núcleo, y publique los casos paso a paso como subpáginas complementarias de la misma semana (por ejemplo, `caso-curso.qmd`).
  - Los notebooks de `_fuente/laboratorios/resumen-python/` se mantienen separados como guías de consulta rápida de Python puro bajo `recursos/resumen-python/`.

## 3. Estilo, tono y transparencia sobre IA
- **Lenguaje formal dirigido a estudiantes:** trate siempre al estudiante de **usted** (*revise, diseñe, prediga, implemente, verifique, consulte*). Evite el tuteo en todo el sitio.
- **Tono académico en explicaciones:** utilice redacción **impersonal** en la exposición conceptual y algorítmica (*se recorre, se evalúa, se observa*).
- **Insignia de uso de IA:** conserve al inicio de cada página generada o adaptada con apoyo de IA la insignia:
  ```markdown
  ![Built with AI](https://img.shields.io/badge/Built%20with-AI-blue.svg)
  ```
- **Estado de revisión y nota de transparencia:**
  - Mientras el docente no haya revisado y validado la versión final de una página migrada, incluya un callout de advertencia indicando **«En revisión»**.
  - Incluya al final de cada página migrada la nota formal de transparencia invitando al estudiante a reportar cualquier inconsistencia al docente o mediante un *issue* en el repositorio.

## 4. Convenciones pedagógicas y progresión del curso
- **Rol de cada archivo por semana:**
  - `index.qmd`: portada semanal con objetivos de aprendizaje, ruta de aula invertida (antes / durante / después) y enlaces directos.
  - `notas.qmd`: **texto guía** redactado en prosa continua (estilo libro de texto interactivo, no transcripción de viñetas), estructurado como *problema motivador → concepto → ejemplo guiado ejecutable → prueba de escritorio → error frecuente → cierre «Verifique su comprensión»*.
  - **Cierre obligatorio «Verifique su comprensión» en cada `notas.qmd`:** incluir exactamente **3 ejercicios cortos de repaso** (2–5 minutos) para comprobar la asimilación del tema: (1) pregunta conceptual o de predicción con respuesta desplegable, (2) detección de un error típico con explicación desplegable, y (3) micro-ejercicio práctico ejecutable en `{pyodide}` con verificación `assert`.
  - `diapositivas.qmd`: visualización embebida del PDF de diapositivas (o presentación `revealjs` / `live-revealjs`), con botones de pantalla completa y descarga.
  - `laboratorio.qmd` *(cuando corresponda)*: conservar los **enunciados originales íntegros** de `_fuente/laboratorios/` (sin revelar soluciones). En **Semanas 1–8** (Laboratorios 1–3), donde el objetivo es que el estudiante plantee el algoritmo desde cero (identificando entradas, constantes, variables auxiliares, proceso y salida), incluir bloques `{pyodide}` **en blanco** (sin código ni nombres de variables predefinidos) para práctica libre y visualización en Python Tutor. En **Semanas 9–15** (Laboratorios 4–5), donde ya existe contrato especificado (*Supone / Garantiza* o UML con esqueletos), incluir ejercicios verificables en `{pyodide}` con `assert` (sin revelar la solución).
- **Metodología del curso:**
  - Semanas 1–8: método de Pólya (*Entender → Diseñar → Predecir → Implementar → Verificar*) y pruebas de escritorio.
  - Semanas 9–16: diseño *top-down*, especificación por contrato (*Supone / Garantiza* en *docstrings*), separación entre funciones de cálculo (retornan valores, sin `input`/`print`) e interfaz (`main.py`), y verificación con `assert`.
- **Respetar estrictamente la progresión de temas (no adelantar contenidos):**
  - Semanas 1–8: sin funciones propias, sin listas/tuplas/diccionarios, sin `import math` (usar `** 0.5` para raíz cuadrada); formateo decimal con *f-strings* (`:.2f`).
  - Pseudocódigo (Semanas 2–8 y operaciones básicas de arreglos/matrices): `Si ... Entonces ... Sino ... Fin_Si`, `Mientras (...) Haga ... Fin_Mientras`, `Para (vc = inicio, fin, paso) Haga ... Fin_Para`, `Leer`, `Escribir`, `Romper`, `Continuar`. En pseudocódigo **no existe `elif`** (la alternativa múltiple son bloques `Si ... Sino` anidados). Desde Semana 12 (ordenamiento/búsqueda y POO), presentar algoritmos directamente en Python.
  - Semanas 11–12 (arreglos 1D): usar `list` **como arreglo de tamaño fijo** (`[0] * n` o `[None] * cupo` + `cantidad`), **sin métodos de lista** (`append`, `pop`, `sort`).
  - Semanas 13–15 (POO, matrices y archivos): atributos privados con `__`, *getters*/*setters* con validación que retorna `bool` cuando el diseño lo establezca, `__str__`, notación UML OMG (`+`/`-`, constantes subrayadas, composición vs. agregación según *«¿quién crea el objeto?»*). Fuera de alcance: herencia, polimorfismo, `try`/`except` (salvo mención informativa en archivos) y *type hints*.
- **Estilo de código Python:** `snake_case` para variables y funciones, `MAYUSCULAS` para constantes, `PascalCase` para clases, líneas largas divididas con paréntesis (no `\`).
- **Callouts pedagógicos estandarizados:**
  - `callout-note` → 🔮 **Prediga antes de ejecutar** / aclaraciones conceptuales.
  - `callout-warning` → ⚠️ **Error frecuente** (síntoma real y corrección).
  - `callout-important` → 📏 **Convención del curso** (especialmente al contrastar con Python idiomático 🐍).
  - `callout-tip` → 💡 **Pista** o **🐍 Propio de Python**.

## 5. Convenciones técnicas de Quarto + `quarto-live` (Pyodide)
- Las páginas interactivas (`notas.qmd` y `laboratorio.qmd`) declaran `format: live-html`; las portadas (`index.qmd`) y `diapositivas.qmd` usan el formato `html` por defecto; las presentaciones nativas usan `format: revealjs` (o `live-revealjs`).
- Utilice `{pyodide}` para bloques interactivos ejecutables en el navegador y bloques cercados ```` ```python ```` para código estático de lectura. **No utilice** `{python}` ni `{r}` para ejecutar código del curso en tiempo de compilación (en CI se instala únicamente `jupyter` + `pyyaml` como motor de análisis de celdas requerido por Quarto).
- **Adaptación a las limitaciones de Pyodide:**
  - Evite `input()` dentro de bloques `{pyodide}` (Pyodide corre en un *Web Worker* sin consola síncrona `stdin` en GitHub Pages).
  - En **Semanas 2–8**, para no perder la correspondencia directa entre el diagrama de flujo, `Leer(...)` en pseudocódigo e `input()` en Python, presente todo ejemplo de traducción con el **diagrama de flujo primero y aparte** (centrado y a buen tamaño legible) seguido de un `panel-tabset` con dos vistas:
    1. **«Pseudocódigo ↔ Python completo (con `input()`)»**: comparación **lado a lado en dos columnas** (`:::: {.columns}`: pseudocódigo a la izquierda y traducción fiel 1 a 1 en Python con `input()` / `int(input(...))` / `float(input(...))` a la derecha en un bloque estático ```` ```{.python .tutor} ````, visualizable en **Python Tutor** y acompañado del script `.py` descargable cuando corresponda).
    2. **«Probar aquí en el navegador»**: bloque `{pyodide}` con variables editables comentadas explícitamente con su equivalente local (por ejemplo, `# Equivalente a: base = float(input("Base: "))`).
  - En **Semanas 9–15**, encapsule la lógica en **funciones puras con parámetros** verificables con `assert` y conserve los programas con menú/`input()` como scripts `.py` descargables para ejecución local.
  - En prácticas multiarchivo (Semanas 10 y 13–15), los ejercicios en el navegador validan módulos o clases autocontenidos y ofrecen los archivos `.py` para trabajar la estructura completa en local.
  - En Semana 15 (Archivos), cree los archivos de prueba en el sistema de archivos virtual de Pyodide dentro de un bloque `#| setup: true`.
- **Bloques de evaluación automática:** use `#| exercise: <id>` y `#| check: true` ejecutando `assert` dentro de `try ... except AssertionError` y retornando `feedback = {"correct": bool, "message": str}`. Incluya pistas con `::: {.hint exercise="<id>"}`; incluya `::: {.solution exercise="<id>"}` únicamente en notas de clase, **nunca** en laboratorios evaluables. En `notas.qmd`, marque siempre el bloque de código dentro de `::: {.solution ...}` como ```` ```{.python .tutor} ```` para que el estudiante pueda visualizar la solución completa paso a paso en Python Tutor.
- **Matemáticas LaTeX:** fórmulas en bloque `$$` siempre en líneas propias y **nunca** indentadas dentro de ítems de lista; use `\mathrm{sen}`.
- **Activos gráficos y diapositivas:** copie las imágenes `.png` seleccionadas (desde `images/` o extraídas limpiamente de `ppt/media/` en los `.pptx`) a `semanas/semana-XX/img/` y las diapositivas `.pdf` a `semanas/semana-XX/diapositivas/`. Descarte imágenes con marcas de agua o derechos restrictivos; utilice `{lightbox}` (habilitado globalmente) y el estilo `.diagrama` para asegurar legibilidad en modo oscuro. Nunca enlace archivos ubicados dentro de `_fuente/`.
- **Visor embebido en `diapositivas.qmd`:** envuelva siempre los `<iframe>` en bloques HTML crudos (```` ```{=html} ````) dentro de `<div class="ratio ratio-16x9 mb-3">` para evitar que Pandoc los envuelva en `<p>`.
- **Simulación en Python Tutor:** el sitio inyecta automáticamente un botón discreto *«🔎 Ver paso a paso en Python Tutor»* debajo de cada bloque `{pyodide}` (tomando el código vivo editado por el estudiante) y debajo de cada bloque estático ```` ```{.python .tutor} ````. Se omite automáticamente cuando el código usa `open(` o cuando el bloque o un contenedor tiene la clase `.no-tutor`. Si un bloque de ejercicio aún contiene marcadores sin completar (`______`), el botón advierte al estudiante en lugar de abrir un enlace roto; la solución completa visualizable en `notas.qmd` se ofrece en el bloque `{.python .tutor}` de la *Solución de referencia*.
- **Insignia de IA sin pie de figura redundante:** utilice `![](https://img.shields.io/badge/Built%20with-AI-blue.svg){fig-alt="Built with AI"}` para evitar que Quarto la centre como figura con leyenda.

## 6. Lista de verificación al migrar una semana
1. Confirmar ausencia total de fechas, menciones a semestres pasados, tuteo o enlaces hacia `_fuente/`.
2. Verificar todos los ejemplos y pruebas `assert` ejecutándolos en Python 3.
3. Confirmar insignia `![Built with AI]`, aviso *En revisión* (si aplica) y nota de transparencia al pie.
4. Ejecutar `quarto render` y verificar que no haya errores ni enlaces rotos.
