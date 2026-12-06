# MORAIRA 70 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `moraira-sip-house-70-m2` (Shopify ID 16304415998296) con la plantilla `panel-sip-enhance`, mismo patrón que los modelos SIP anteriores.
- Fuente única de datos: *Ficha técnico-comercial MORAIRA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-moraira-sip-house.json` (entrada de `productSet`).

## Datos
- Sin precio publicado: BASIC, STANDARD y PASSIVE a 0 € → «según presupuesto».
- 70,00 m² de recintos interiores (6 recintos; zona de día 28,80 m²) · 3 dormitorios · 1 baño completo · exterior 10,00 × 8,00 m · terraza frontal 4,00 × 2,50 m · sin altillo.
- Cubierta a un agua (8 %, ≈ 4,6°) con caída de F1 hacia F3; 3,05 m en F3 y 3,69 m en F1; 2,60 m libres. Chapa de acero galvanizado gris oscuro.
- Terraza: en la tabla figura como 10,00 m² (4,00 × 2,50 m) para mantener la unidad de la columna; en la métrica y las especificaciones se muestra en dimensiones, como en la ficha.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código.

## Medios (vinculados)
- Galería en orden: MORAIRA_3 render F1+F2 (portada), MORAIRA_2 F1, MORAIRA_4 F3+F4, MORAIRA_1 distribución amueblada, MORAIRA_5 plano; todas con texto alternativo.
- `sip_plan_image` → plano · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_MORAIRA.pdf`.
- Asignación verificada byte a byte frente a los originales. Archivos referenciados sin copia (`fileUpdate`).
