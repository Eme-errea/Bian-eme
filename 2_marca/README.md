# Marca

| Archivo | Qué es |
|---|---|
| [Pulso_Manual_de_marca.pdf](Pulso_Manual_de_marca.pdf) | **El manual de marca vigente (v4, diciembre 2026).** Concepto, arquetipos, valores, tono, fragancias, logo, color, tipografía, dirección de arte, el objeto y pendientes. |
| [AUDIENCIA.md](AUDIENCIA.md) | La audiencia en detalle y qué implica para precio, contenido e influencers. |
| [manual/](manual/) | La fuente editable del manual (no hace falta abrirla para leerlo). |

## Cómo se actualiza el manual

El PDF **no se edita directamente**: sale de [manual/manual.html](manual/manual.html).

1. Se cambia el texto en `manual/manual.html` (cada página es un bloque `<section class="page">`).
2. Se regenera el PDF: `python3 2_marca/manual/generar_pdf.py`
3. Se sube todo junto al repo.

Lo más simple: pedírselo a Claude ("cambiá X en el manual") y lo hace completo.

## Historial

- **v4 · dic 2026** — Página "El objeto" nueva (frasco de vidrio 15 ml con hook, funda de cuero con iniciales, etiqueta sticker, 4 modelos). Colores de funda negro `#171717` y camel `#C58C5C`. Pendientes actualizados. Ahora se genera desde este repo.
- **v3 · oct 2026** — Primera versión completa (armada en ChatGPT). Está en [9_archivo/](../9_archivo/Pulso_Manual_de_marca_v3.pdf).
