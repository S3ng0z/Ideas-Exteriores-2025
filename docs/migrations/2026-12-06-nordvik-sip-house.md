# NORDVIK 56 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `nordvik-sip-house-56-m2` (Shopify ID 16303916351832) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE, FORMENTERA, NAIARA, CADAQUÉS y NORA.
- Fuente única de datos: *Ficha técnico-comercial NORDVIK* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-nordvik-sip-house.json` (entrada de `productSet`).

## Datos
- Sin precio publicado: BASIC, STANDARD y PASSIVE a 0 € → «según presupuesto» (patrón FORMENTERA/CADAQUÉS).
- 56,0 m² de recintos interiores (4 recintos) · 2 dormitorios de 11,1 m² · 1 baño con ducha · porche cubierto de 17,3 m² · sin altillo.
- Cotas generales con porche 13,90 × 7,30 m. Cotas en centímetros.
- Cubierta a dos aguas (40 %, ≈ 22°), cumbrera longitudinal F2–F4; 2,85 m al alero, ≈ 4,12 m a cumbrera; 2,55 m libres.
- Ventanas: PVC con doble acristalamiento (la ficha no fija acabado de color).
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código. La etiqueta de terraza se sustituye por «Porche cubierto» vía `sip_terrace_label`.

## Medios (pendiente de vincular)
- Galería: render F2+F1 (portada), F1, F4+F3, distribución amueblada, plano.
- `sip_plan_image`, `sip_layout_image`, `sip_datasheet`.
