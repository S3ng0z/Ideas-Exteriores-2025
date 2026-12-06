# BEGUR 42,22 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `begur-sip-house-42-m2` (Shopify ID 16303922839896) con la plantilla `panel-sip-enhance`, mismo patrón que el resto de modelos SIP.
- Fuente única de datos: *Ficha técnico-comercial BEGUR* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-begur-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC, STANDARD y PASSIVE a 0 € → «Según presupuesto» (sin precio en la ficha ni producto HOME-SIP equivalente).
- 42,22 m² de recintos interiores (4 recintos) · 2 dormitorios (uno con salida a terraza) · 1 baño completo.
- Exteriores: terraza principal de 17,90 m² (T1) y terraza secundaria de 4,65 m² (T2), con porches de madera.
- Cotas generales 10,36 × 7,95 m; cotas del plano en centímetros.
- Cubierta plana no transitable con remate perimetral, pendiente 2 %, 3,25 m a coronación, 2,55 m libres (valores de diseño de referencia).
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Sin cambios de código: plantilla y secciones `ie-sip-model-*` dirigidas por metacampos (dos exteriores en la tabla de recintos; métrica de terraza «17,90 + 4,65 m²»).

## Medios (vinculados)
- Galería en orden: render del acceso y los porches (portada), render F1, vista posterior y lateral, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_BEGUR.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
