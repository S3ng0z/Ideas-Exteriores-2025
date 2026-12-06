# CADAQUÉS 64,71 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `cadaques-sip-house-65-m2` (Shopify ID 16303891677528) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE, FORMENTERA y NAIARA.
- Fuente única de datos: *Ficha técnico-comercial CADAQUÉS* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-cadaques-sip-house.json` (entrada de `productSet`).

## Datos
- Sin precio publicado: variantes BASIC, STANDARD y PASSIVE a 0 € → la plantilla muestra «según presupuesto» (patrón FORMENTERA).
- 64,71 m² de recintos en planta baja (6 recintos numerados) · 2 dormitorios · 1 baño · terraza frontal de 27,00 m² · espacio diáfano bajo cubierta.
- Cuerpo principal 8,40 × 9,00 m; ancho máximo con vestíbulo 10,40 m; terraza de 3,00 m de fondo. Cotas en centímetros.
- Cubierta a dos aguas (70 %, ≈ 35°), vestíbulo con cubierta plana (2 %); 3,10 m al alero, ≈ 6,04 m a cumbrera; 2,55 m libres en planta baja.
- La superficie del bajo cubierta no se publica: la ficha no la fija y el plano esquemático la indica como prevista y por verificar.
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código. La vista «Bajo cubierta» usa `sip_loft_image`.

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), F1, F3+F4, distribución amueblada, plano de planta baja, plano esquemático bajo cubierta; todas con texto alternativo.
- `sip_plan_image` → planta baja · `sip_loft_image` → bajo cubierta · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_CADAQUES.pdf`.
- Asignación de planos verificada por tamaño de archivo frente a los originales. Archivos referenciados sin copia (`fileUpdate`).
