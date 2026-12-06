# CALPE 44 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `calpe-sip-house-44-m2` (Shopify ID 16304170172760) con la plantilla `panel-sip-enhance`, mismo patrón que los modelos SIP anteriores.
- Fuente única de datos: *Ficha técnico-comercial CALPE* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-calpe-sip-house.json` (entrada de `productSet`).

## Datos
- Sin precio publicado: BASIC, STANDARD y PASSIVE a 0 € → «según presupuesto».
- 44,00 m² de recintos interiores (5 recintos) · dormitorio principal e individual · 1 baño completo · exterior 10,00 × 5,00 m · sin altillo · sin terraza.
- Cubierta a un agua (12 %, ≈ 7°) con caída hacia F2; 2,95 / 3,55 m; 2,55 m libres. Lámina impermeable autoprotegida con remate en antracita.
- Ventanas de PVC blanco con doble acristalamiento con cámara.
- Sin metacampos de terraza: la plantilla omite esa métrica. La marquesina y la plataforma exterior de los renders figuran como no incluidas en el alcance del kit.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código.

## Medios (vinculados)
- Galería en orden: CALPE_2 render F1+F2 (portada), CALPE_3 F1, CALPE_1 F3+F4, CALPE_4 distribución amueblada, CALPE_5 plano; todas con texto alternativo.
- `sip_plan_image` → plano · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_CALPE.pdf`.
- Archivos referenciados sin copia (`fileUpdate`).
