# NORA 89 m² · casa de panel SIP en `product.panel-sip-enhance`

Fecha: 2026-12-06 · Estado del producto: **DRAFT**

## Alcance
- Producto nuevo `nora-sip-house-89-m2` (Shopify ID 16303910879576) con la plantilla `panel-sip-enhance`, mismo patrón que ALICE, FORMENTERA, NAIARA y CADAQUÉS.
- Fuente única de datos: *Ficha técnico-comercial NORA* (sistema SIP). Sin referencias a proveedor.
- Carga: `docs/product-migrations/2026-12-06-nora-sip-house.json` (entrada de `productSet`).
- Los productos anteriores `nora` (KIT-SIP) y `home-sip-nora-89sqm-terrace` (HOME-SIP) no se tocan.

## Datos
- Variantes «Nivel de equipamiento»: BASIC 49.537 €, STANDARD 78.320 €, PASSIVE 156.640 € (precios vigentes de HOME-SIP NORA 89 m²).
- 89 m² de superficie comercial · planta baja 66,2 m² (4 recintos) · altillo 25,9 m² (19,6 + 6,3 de escalera) · 2 dormitorios · 1 baño · terraza en L de 42,9 m².
- Cotas generales 13,05 × 5,55 m; terraza lateral de 2,00 m. Cotas en centímetros.
- Cubierta a dos aguas (70 %, ≈ 35°), cumbrera longitudinal F2–F4; 4,00 m al alero, ≈ 5,94 m a cumbrera; 2,55 m libres en planta baja.
- La tabla no lleva total general: la suma de plantas del plano (92,1 m²) no es la superficie comercial (89 m²); cada planta muestra su subtotal.

## Validación de arquitectura
- Plantilla y secciones `ie-sip-model-*` dirigidas por metacampos: sin cambios de código. Planta baja, altillo y distribución en el selector de vistas.

## Medios (vinculados)
- Galería en orden: render F1+F2 (portada), F1, F4+F3, distribución amueblada (planta baja y altillo), plano de planta baja, plano del altillo; todas con texto alternativo.
- `sip_plan_image` → planta baja · `sip_loft_image` → altillo · `sip_layout_image` → distribución amueblada · `sip_datasheet` → `Ficha_Tecnico_Comercial_NORA.pdf`.
- Archivos referenciados sin copia (`fileUpdate`); dimensiones verificadas frente a los originales.
