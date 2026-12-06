# ALTEA 84,2 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `altea-sip-house-84-m2` (Shopify ID 16303880274264) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE, FORMENTERA y NAIARA.
- Fuente única de datos: *Ficha técnico-comercial ALTEA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-altea-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC, STANDARD y PASSIVE a 0 € → se muestran «Según presupuesto» (sin precio publicado en la ficha ni en el catálogo). Al fijar precios en las variantes, la página pasa a «Desde …» sin cambios de código.
- 84,2 m² de recintos interiores (8 recintos) · 2 dormitorios · 1 baño completo · vestidor, cuarto técnico y lavandería, vestíbulo.
- Exteriores: terraza posterior de 24,2 m² (T1) y porche de acceso de 4,3 m² (T2).
- Dimensiones máximas del conjunto 12,46 × 10,73 m; cotas del plano en centímetros (pie de plano en `sip_plan_views`).
- Cubierta plana no transitable con peto, pendiente 2 %, 3,30 m a coronación, 2,60 m libres (valores de diseño de referencia).
- Colección `sip-panel-houses`; migas n1/n2/n3 como ALICE; SEO propio.

## Validación de arquitectura
- Sin cambios de código: la plantilla y las secciones `ie-sip-model-*` cubren el modelo con metacampos (dos exteriores en la tabla de recintos, planta sin altillo, niveles sin precio).

## Medios (vinculados)
- Galería en orden: render F1+F4 (portada), render F1, render F1+F2, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_ALTEA.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
