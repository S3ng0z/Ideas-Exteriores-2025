# JÁVEA 44,93 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `javea-sip-house-45-m2` (Shopify ID 16304416031064) con la plantilla `panel-sip-enhance`, mismo patrón que el resto de modelos SIP.
- Fuente única de datos: *Ficha técnico-comercial JÁVEA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-javea-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC, STANDARD y PASSIVE a 0 € → «Según presupuesto» (sin precio en la ficha ni producto HOME-SIP equivalente).
- 44,93 m² de recintos interiores (4 recintos) · 1 dormitorio doble · 1 baño completo · vestíbulo de acceso lateral.
- Exterior: porche frontal de 12,11 m² (T1).
- Dimensiones máximas con el porche 7,50 × 11,60 m; cotas del plano en centímetros.
- Cubierta principal a dos aguas con cumbrera longitudinal, pendiente 70 % (≈ 35°), chapa de junta alzada antracita; vestíbulo con cubierta plana al 2 %. 2,95 m al alero, ≈ 4,84 m a cumbrera, ≈ 3,05 m en vestíbulo, 2,55 m libres (valores de diseño de referencia).
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Sin cambios de código: plantilla y secciones `ie-sip-model-*` dirigidas por metacampos.

## Medios (vinculados)
- Galería en orden: render frontal y lateral (portada), vista frontal con porche y acceso lateral, vista posterior y lateral, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_JAVEA.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
