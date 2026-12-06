# NAIARA 56 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `naiara-sip-house-56-m2` (Shopify ID 16303860318552) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE 117 m² y FORMENTERA 80,15 m².
- Fuente única de datos: *Ficha técnico-comercial NAIARA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-naiara-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC 31.169 €, STANDARD 49.280 €, PASSIVE 98.560 € (precios vigentes de HOME-SIP NAIARA 56 m²).
- 56 m² de superficie comercial · 2 dormitorios (doble e individual) · 1 baño (4,5 m²) · terraza en L de 35,5 m².
- Cuerpo 11,05 × 5,55 m; terraza de 1,50 m en el lateral y 2,00 m en el frente. Cotas del plano en centímetros (pie de plano sobrescrito en `sip_plan_views`).
- Cubierta plana no transitable con vuelo frontal, pendiente 2 %, 3,20 m a coronación, 2,60 m libres.
- Colección `sip-panel-houses`; migas n1/n2/n3 como ALICE; SEO propio.
- Recintos sin superficie rotulada en el plano se muestran con «—» (solo el baño y la terraza están rotulados).

## Validación de arquitectura
- La plantilla y las secciones `ie-sip-model-*` son dirigidas por metacampos: NAIARA no requiere cambios de código.
- Secciones vacías no se pintan (planta sin imagen, documentación sin ficha).

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), render F1, render F3+F4, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_NAIARA.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
