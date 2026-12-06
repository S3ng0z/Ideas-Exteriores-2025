# ELISA 77 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `elisa-sip-house-77-m2` (Shopify ID 16303910977880) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE, FORMENTERA, NAIARA, ALTEA y CADAQUÉS.
- Fuente única de datos: *Ficha técnico-comercial ELISA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-elisa-sip-house.json` (entrada de `productSet`).
- No sustituye a `home-sip-elisa-77sqm-terrace` (activo, `casas-sip`) ni a `elisa` (KIT-SIP, borrador): ambos siguen intactos.

## Datos
- Variantes «Nivel de equipamiento»: BASIC 42.858 €, STANDARD 67.760 €, PASSIVE 135.520 € (precios vigentes de HOME-SIP ELISA 77 m²).
- 77 m² de superficie comercial; recintos rotulados 70,5 m² (5 recintos) · 3 dormitorios · 1 baño completo · terraza en L de 34,3 m² con porche.
- Ancho exterior 11,05 m; fondo 6,00 m en el cuerpo principal y 3,00 m en el ala. Cotas del plano en centímetros.
- Cubierta plana no transitable con remate perimetral, pendiente 2 %, 3,25 m a coronación, 2,55 m libres (valores de diseño de referencia).
- Colección `sip-panel-houses`; migas n1/n2/n3 como ALICE; SEO propio.

## Validación de arquitectura
- Sin cambios de código: plantilla y secciones `ie-sip-model-*` dirigidas por metacampos.

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), render F1, vista posterior y lateral, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_ELISA.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
