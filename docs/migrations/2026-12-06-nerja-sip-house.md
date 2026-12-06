# NERJA 33 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `nerja-sip-house-33-m2` (Shopify ID 16303922741592) con la plantilla `panel-sip-enhance`, mismo patrón que los modelos SIP anteriores.
- Fuente única de datos: *Ficha técnico-comercial NERJA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-nerja-sip-house.json` (entrada de `productSet`).

## Datos
- Sin precio publicado: BASIC, STANDARD y PASSIVE a 0 € → «según presupuesto».
- 33,00 m² de recintos interiores (4 recintos) · 1 dormitorio · 1 baño con ducha · exterior 5,30 × 7,50 m · terraza opcional 3,00 × 2,00 m · sin altillo.
- Cubierta a un agua (12 %, ≈ 7°), lado alto F4 y bajo F2; 3,05 / 3,69 m; 2,60 m libres. Chapa de acero galvanizado nervada en antracita.
- Ventanas de PVC blanco con doble acristalamiento.
- Terraza opcional: en la tabla figura como 6,00 m² (3,00 × 2,00 m) para mantener la unidad de la columna; en la métrica y las especificaciones se muestra en dimensiones, como en la ficha.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código.

## Medios (vinculados)
- Galería en orden: NERJA_4 render F1+F2 con terraza (portada), NERJA_3 F1, NERJA_5 F4+F3, NERJA_2 distribución amueblada, NERJA_1 plano; todas con texto alternativo.
- `sip_plan_image` → plano · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_NERJA.pdf`.
- Archivos referenciados sin copia (`fileUpdate`).
