# SAARISEL 71,5 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `saarisel-sip-house-71-m2` (Shopify ID 16303916548440) con la plantilla `panel-sip-enhance`, mismo patrón que el resto de modelos SIP.
- Fuente única de datos: *Ficha técnico-comercial SAARISEL* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-saarisel-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC, STANDARD y PASSIVE a 0 € → «Según presupuesto» (sin precio en la ficha ni producto HOME-SIP equivalente).
- 71,5 m² de recintos interiores (6 recintos) · 2 dormitorios · baño comunicado con sauna de 3,8 m² · recibidor · terraza cubierta de 24,0 m².
- Cotas generales con terraza 12,24 × 10,30 m; cotas del plano en centímetros.
- Cubierta plana no transitable con peto, pendiente 2 % a desagües ocultos, 3,25 m a coronación del peto, 2,55 m libres (valores de diseño de referencia).
- Exclusiones del kit según ficha, incluido el equipamiento de la sauna.
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Sin cambios de código: plantilla y secciones `ie-sip-model-*` dirigidas por metacampos (fila propia «Sauna» en especificaciones).

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), render F1, vista posterior F3+F4, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_SAARISEL.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
