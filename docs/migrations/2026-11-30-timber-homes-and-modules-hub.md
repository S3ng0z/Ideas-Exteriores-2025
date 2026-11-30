# Viviendas en madera — rediseño del hub

Fecha: 2026-11-30  
URL: https://www.ideas-exteriores.com/pages/timber-homes-and-modules  
Template: `page.timber-homes-and-modules.json` (antes `page.producto`, compartida)  
Sección: `sections/ie-timber-homes-hub.liquid` · CSS: `assets/ie-timber-homes-hub.css` · Snippet: `snippets/ie-th-area.liquid`  
Referencia visual: `/pages/services` y hub de casetas (`ie-sheds-hub`).

## Diagnóstico AS-IS (análisis BA)

| Hallazgo | Impacto | Regla incumplida |
|---|---|---|
| Plantilla `page.producto` compartida con `garden-structures-in-wood` y `timber-services`; contenido en Custom Liquid + metafield `custom.contenido_json`. | Cualquier cambio afecta a 3 páginas; contenido no editable por bloques. | AC-16 (03 IA), REQ-036 |
| Enlaces a colecciones heredadas (`casas-entramado-ligero`, `home-sip`, `sip-maxspace`). | Saltos/redirecciones y señales SEO divididas. | P4 One intent, one landing |
| No aparece la familia Sistema Europeo (`european-timber-houses`, 18 modelos). | Familia activa sin entrada desde su hub padre (los productos ya tienen `n2` → esta página). | REQ-009, AC-05 |
| Mensaje "a medida" en cuerpo y meta description. | Contradice la estrategia de catálogo curado. | REQ-032, AC-06 |
| Sin datos comparables (nº modelos, superficie, precio desde) ni guía por uso. | El usuario debe entrar en cada colección para precalificar. | P5 Comparabilidad, PF-01 Task-first |

## Decisiones funcionales

- Hub de territorio **Habitables → Viviendas**: primero el uso (vivienda habitual, segunda residencia, trabajo en el jardín), después la familia; el sistema constructivo se muestra como **atributo** y enlaza a su página de sistema.
- Cuatro familias canónicas como bloques `collection`: `european-timber-houses`, `light-frame-houses`, `sip-panel-houses`, `sip-offices-and-studios`.
- Tarjetas y comparativa homogéneas (Modelos · Superficie · Desde) **calculadas en vivo** desde la colección (una sola fuente de verdad; sin cifras escritas a mano).
  - Superficie: se extrae de la denominación del producto (`… 46,3 m²`). Para estudios (`6 m x 4 m`) se usa `surface_override`.
  - Precio: mínimo `price_min > 0` de la colección, formato `85.000 €` (€ a la derecha, como el resto del tema).
- CTA primario por página de territorio = "Ver familias" (no presupuesto prematuro, §14.10 IA). Contacto como cierre/fallback.
- Evidencia cerca de la decisión: proyectos y licencias, bases, transporte, garantías.
- Sin prestaciones cuantitativas (U, fuego, acústica): dependen de cada composición validada (PF-09).
- Avisos prudentes: modelo ≠ vivienda legalizada; estudio de jardín ≠ vivienda; "desde" ≠ llave en mano.

## Validación técnica (arquitectura)

- Plantilla dedicada → no se altera `page.producto` ni las otras dos páginas.
- Sección con bloques `family`, `use`, `criterion`, `resource`, `faq`; 37 settings (< 40, Theme Check OK).
- Sin JS. CSS con alcance `.ie-th`, sin overrides globales. Tabla → fichas apiladas en móvil.
- Breadcrumb global (`ie-breadcrumb`) con metafields `n1` existentes → `Inicio / PRODUCTOS / VIVIENDAS EN MADERA`.
- JSON-LD: `CollectionPage` + `ItemList` de familias y `FAQPage` con las preguntas visibles.
- Accesibilidad: un único H1, H2/H3 semánticos, `details/summary`, foco visible, región de tabla con foco y `scope`, `prefers-reduced-motion`.
- Handle conservado (sin migración SEO). El metafield `custom.contenido_json` queda sin uso; no se elimina para permitir rollback.

## Despliegue

1. Push a `main` → sincronización con el tema `Ideas-Exteriores-2025/main`.
2. Admin: `page.templateSuffix = "timber-homes-and-modules"`.
3. Admin: SEO actualizado sin "a medida".

Rollback: `templateSuffix = "producto"`.

## QA

- [ ] Las 4 tarjetas muestran imagen, nº de modelos, superficie y precio coherentes con cada colección.
- [ ] Enlaces de uso hacen scroll a la tarjeta (`#ie-th-family-<handle>`).
- [ ] Sin enlaces a colecciones heredadas.
- [ ] Responsive 375 / 768 / 1280 / 1600.
