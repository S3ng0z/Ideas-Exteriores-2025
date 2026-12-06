# DENIA 86,50 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `denia-sip-house-86-m2` (Shopify ID 16304170467672) con la plantilla `panel-sip-enhance`, mismo patrón que el resto de modelos SIP.
- Fuente única de datos: *Ficha técnico-comercial DENIA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-denia-sip-house.json` (entrada de `productSet`).

## Datos
- Variantes «Nivel de equipamiento»: BASIC, STANDARD y PASSIVE a 0 € → «Según presupuesto» (sin precio en la ficha ni producto HOME-SIP equivalente).
- 86,50 m² de recintos interiores (8 recintos; 37,00 m² de zona de día) · 3 dormitorios, el principal con vestidor · 1 baño · distribuidor y almacenaje.
- Exterior: porche lateral de 4,00 × 3,00 m (T1; 12,00 m² según plano).
- Cuerpo 11,00 × 10,00 m (máximos); cotas del plano en centímetros.
- Cubierta a dos aguas con cumbrera F1–F3, pendiente 32 % (≈ 18°), 3,05 m al alero y 4,81 m a cumbrera, 2,60 m libres, teja mixta cerámica (valores de diseño de referencia).
- Colección `sip-panel-houses`; migas n1/n2/n3; SEO propio.

## Validación de arquitectura
- Sin cambios de código: plantilla y secciones `ie-sip-model-*` dirigidas por metacampos.

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), render F1 con porche, vista posterior y lateral F3+F4, distribución amueblada, plano acotado; todas con texto alternativo descriptivo.
- `sip_plan_image` → plano acotado · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_DENIA.pdf`.
- Archivos subidos por el equipo a Contenido › Archivos y referenciados sin copia (`fileUpdate`).
