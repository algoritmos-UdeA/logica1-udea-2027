# Lógica y Representación I — Sitio web interactivo

Sitio web y texto guía interactivo del curso **Lógica y Representación I** (código `2508208`, Ingeniería de Sistemas, Universidad de Antioquia), construido con **Quarto** y **`quarto-live` (Pyodide)** para su publicación en GitHub Pages.

- **Sitio publicado:** https://algoritmos-udea.github.io/logica1-udea-2027/
- **Reglas de migración y mantenimiento:** consulte [AGENTS.md](AGENTS.md).
- **Datos por semestre:** centralizados en [`_variables.yml`](_variables.yml).

## Uso local

1. Instale [Quarto CLI](https://quarto.org/docs/get-started/).
2. Desde la raíz del repositorio, previsualice el sitio en su navegador:

```bash
quarto preview
```

3. Para compilar la versión estática en `_site/`:

```bash
quarto render
```

> **Nota:** la carpeta `_fuente/` (material de referencia histórico) está excluida de Git y del proceso de compilación de Quarto.
