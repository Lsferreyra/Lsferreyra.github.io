# Página personal de Lucas Ferreyra

Sitio estático publicado mediante GitHub Pages desde la rama `main` y la raíz del repositorio.

## Actualización del sitio

Los textos se editan en `contenido/` (archivos Markdown). El menú y los índices se definen en `scripts/build.py`. Los estilos están en `assets/style.css`.

Para regenerar las páginas, instalar Python 3.9+ y Pandoc y ejecutar desde la raíz:

```sh
python3 scripts/build.py
python3 scripts/check.py
```

El repositorio conserva los HTML ya generados. Los cambios en la rama de publicación no requieren que GitHub instale Pandoc.

Para agregar una entrada al cuaderno: crear el Markdown correspondiente y actualizar las entradas de `NOTES` en `scripts/build.py`.

Las notas del cuaderno están fechadas e identificadas como borradores; no constituyen resultados de investigación contrastados.

`ludoteca-proyecto-2025.html` conserva el texto de la página de la Ludoteca existente con anterioridad a esta actualización. La página anterior se conserva por separado en el repositorio `Lsferreyra/Lsferreyra`.

La imagen ilustrativa de portada fue generada por IA y podrá reemplazarse por una fotografía propia.
