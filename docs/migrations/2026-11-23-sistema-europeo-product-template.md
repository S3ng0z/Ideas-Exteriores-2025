# Sistema Europeo · plantilla de modelo `product.sistema-europeo`

**Fecha:** 2026-11-23  
**Ámbito:** Shopify Theme + Shopify Admin  
**Rama:** `main`  
**Piloto:** BURGAS (IE-SE-01) · documentos comunes IE-SE-02 y IE-SE-03

## Objetivo

Plantilla única y reutilizable para los ~15 modelos del Sistema Europeo. La página traslada a la web la estructura de la documentación técnico-comercial: ficha del modelo (IE-SE-01), memoria de calidades (IE-SE-02) y guía de compra (IE-SE-03).

## Análisis de negocio

- El precio publicado corresponde a la **configuración de referencia en suministro de kit**. Transporte, descarga, montaje, base, instalaciones, proyecto y licencias quedan fuera salvo presupuesto aceptado. La página lo hace visible junto al precio, en «Qué incluye» y en «Compra e instalación».
- Pared de 34 mm sin aislar = uso estacional. El aviso «Uso durante todo el año» evita que el precio de referencia se lea como vivienda permanente.
- «Sistema Europeo» es denominación comercial, no norma ni certificación. No se declaran U, energía, acústica ni fuego (se justifican en proyecto).
- Superficies a ejes de muro: no se presentan como útil ni construida.
- Imágenes del fabricante = renders: etiqueta «Render» y nota de imágenes. Sin referencias al proveedor.

## Arquitectura (validada con el Diseño Técnico)

- **Un template por línea, sin templates por modelo.** Un modelo nuevo se publica asignando `sistema-europeo` y rellenando metafields.
- **Datos del modelo → metafields `custom.eu_*` del producto.** Contenido común del sistema → ajustes y bloques de sección (editable en el Theme Editor).
- Componentes con prefijo `ie-`, CSS encapsulado en `.ie-eu` (sin `!important`, sin estilos globales), una sola hoja `assets/ie-eu-model.css`.
- Tokens «Natural Precision»: Source Serif 4 500 (titulares) + Manrope 400–600 (interfaz y datos); Forest #566236 como acción; Bone/Stone como superficies; radios 4/8/pill; retícula 12/8/4 (7/5 en cabecera y planta).
- Accesibilidad: un H1, tablas con `th`/`scope`, chips con texto (no solo color), foco visible, `aria-pressed` en galería y conmutador de plano, `prefers-reduced-motion`.
- SEO: `structured_data` de Product y JSON-LD `FAQPage`.

### Secciones

| Orden | Archivo | Datos |
|---|---|---|
| 1 | `ie-european-product-showcase` | Título, imágenes, precio · `eu_subtitle`, `eu_short_description`, `eu_dimensions`, `eu_interior_area`, `eu_terrace_area`, `eu_layout`, `eu_wall_height`. Incluye navegación interna y CTA fijo en móvil. |
| 2 | `ie-european-product-plan` | `eu_rooms` (json), `eu_plan_image`, `eu_layout_image` (o imágenes con alt «plano» / «amueblad»). |
| 3 | `ie-european-product-specs` | `eu_specs` (json), `eu_options` (json). Compatibilidad con `eu_wall`, `eu_roof`, `eu_insulation`. |
| 4 | `ie-european-product-inclusions` | Bloques comunes (partida, situación, condiciones). |
| 5 | `ie-european-product-purchase` | Ajustes y bloques comunes (modalidades, precio, 8 pasos). |
| 6 | `ie-european-product-docs` | `eu_datasheet` (PDF) + URLs comunes IE-SE-02/03. Solo muestra documentos publicados. |
| 7 | `ie-european-product-faq` | Bloques comunes + cierre con presupuesto. |

Retirados: `sections/ie-european-product-guide.liquid` y `assets/ie-european-product-showcase.css` (solo los usaba esta plantilla).

## Shopify Admin (BURGAS) · aplicado el 2026-11-23

Aplicado con la Admin API (conector Shopify), sin token local:

- 16 definiciones de metafield `custom.eu_*` (Producto), con nombre «Sistema Europeo · …».
- Files: IE-SE-01 (ficha BURGAS), IE-SE-02 (memoria de calidades) e IE-SE-03 (guía de compra), importados desde `docs/catalogo/sistema-europeo/`.
- Producto `BURGAS` (`/products/burgas`): `templateSuffix: sistema-europeo`, `ACTIVE`, publicado en Online Store; 4 imágenes con alt (render frontal, render posterior, distribución amueblada, plano acotado); metafields de la ficha IE-SE-01; `eu_datasheet`, `eu_plan_image`, `eu_layout_image` enlazados.
- Precio de la variante: 0,00 € (sin PVP aprobado). La cabecera muestra «Precio según configuración». Al aprobar el PVP basta con fijar el precio de la variante: la plantilla pasa a «Desde X €» con su alcance.
- URLs de IE-SE-02 / IE-SE-03 guardadas en `templates/product.sistema-europeo.json` (sección `docs`).

Datos de origen: `docs/product-migrations/2026-11-23-burgas-sistema-europeo.json`. El script `apply-sistema-europeo-model.mjs` queda como alternativa para modelos siguientes con token de Admin.

## QA

- Theme Check: 0 incidencias en los archivos `ie-european-*` y en la plantilla.
- Render local con datos de BURGAS a 1440 px y 390 px: galería, conmutador de plano, navegación interna (scroll-spy) y CTA móvil verificados.
- Pendiente tras publicar: revisión en tienda real (Theme Editor, LCP de la imagen principal, formulario de contacto con `?modelo=`).

## Nuevo modelo del Sistema Europeo

1. Duplicar el JSON de BURGAS con los datos de la ficha IE-SE-01 del modelo.
2. Imágenes en orden: render principal, render secundario, distribución amueblada, plano acotado.
3. Ejecutar el script. No hace falta tocar el theme.

## ALDAN · aplicado el 2026-11-23

- Producto `ALDAN` (`/products/aldan`): `sistema-europeo`, `ACTIVE`, publicado en Online Store; 4 imágenes (render frontal, render lateral, distribución amueblada, plano acotado); datos de la ficha IE-SE-01 en `docs/product-migrations/2026-11-23-aldan-sistema-europeo.json`.
- IE-SE-02 e IE-SE-03: sin cambios (mismo PDF); se reutilizan los publicados.
- Precio de la variante: 0,00 € (sin PVP aprobado) → «Precio según configuración».

### Campos por modelo añadidos a la plantilla (opcionales)

| Metafield | Uso | Si está vacío |
|---|---|---|
| `custom.eu_terrace_label` | Etiqueta del dato «Terraza cubierta» / «Porche cubierto» | «Terraza cubierta» |
| `custom.eu_plan_caption` | Pie del plano (unidades de cota) | Ajuste de sección (milímetros) |
| `custom.eu_plan_note` | Nota de superficies (a ejes / entre muros) | Ajuste de sección (a ejes) |

Recintos en `eu_rooms` sin `n` → la tabla oculta la columna Nº (planos sin numeración).

Regla Shopify: los ajustes `url` no admiten `default` distinto de `/collections` o `/collections/all`; los enlaces se fijan en la plantilla.

## CATALAN · aplicado el 2026-11-23

- Producto `CATALAN` (`/products/catalan`): `sistema-europeo`, `ACTIVE`, publicado en Online Store; 4 imágenes (render frontal, fachada y hastial, distribución amueblada, plano acotado); datos de IE-SE-01 en `docs/product-migrations/2026-11-23-catalan-sistema-europeo.json`.
- Dato de cabecera combinado: `eu_terrace_label` «Cochera · porche» / `eu_terrace_area` «17,6 · 2,7 m²». Recintos numerados (1–8, T1–T2): columna Nº visible. Pie y nota del plano: los comunes (milímetros, a ejes).
- Imagen excluida: render de la cochera con vehículo y matrícula con marca de terceros (no figura en IE-SE-01).
- IE-SE-02 / IE-SE-03 sin cambios. Precio 0,00 € (sin PVP aprobado) → «Precio según configuración».
- Sin cambios de theme: el modelo se publica solo con datos.

## DUERO · aplicado el 2026-11-23

- Producto `DUERO` (`/products/duero`): `sistema-europeo`, `ACTIVE`, publicado en Online Store; 4 imágenes (render frontal, hastial y porche, distribución amueblada, plano acotado); datos de IE-SE-01 en `docs/product-migrations/2026-11-23-duero-sistema-europeo.json`.
- Los renders están en simetría respecto al plano: se indica en el texto alternativo de las imágenes y en `eu_plan_note` («la disposición válida es la del plano»).
- Pared de referencia 34 mm (uso estacional); recintos numerados 1–6 + T. IE-SE-02 / IE-SE-03 sin cambios. Precio 0,00 € → «Precio según configuración». Sin cambios de theme.

## Rediseño editorial · 2026-11-24 (piloto BURGAS)

Regla editorial de la familia: MODELO → USO → DISTRIBUCIÓN → CONFIGURACIÓN → ALCANCE → DOCUMENTACIÓN → SIGUIENTE PASO.
Cada dato se cuenta como «qué es → qué significa → qué comprobar». Tuteo en toda la plantilla.

| Campo por modelo | Qué escribir | Si falta |
|---|---|---|
| `eu_subtitle` | Frase de posicionamiento: tipo, uso y rasgo principal («Una casa compacta de una planta con…») | Sin subtítulo |
| `eu_short_description` | Distribución factual, sin adjetivos de valor | Sin introducción |
| `eu_plan_heading` / `eu_plan_intro` | Para qué sirve la distribución de este modelo | Textos comunes de la sección |
| `eu_specs[].value` / `.detail` | `value`: primera lectura comprensible · `detail`: precisión técnica | Una sola lectura |
| `eu_use_note` | Nota de uso con el espesor real de pared del modelo | Nota común sin espesor |

Pendiente: aplicar los campos a ALDAN, CATALAN y DUERO (hoy usan los textos comunes, coherentes pero menos específicos).

## EBRO · completado el 2026-11-26

- Producto creado por S3ng0z (datos en `docs/product-migrations/2026-11-26-ebro-sistema-europeo.json`, revisados contra IE-SE-01: correctos; ya con campos editoriales del piloto BURGAS).
- Completado: publicación en Online Store (`/products/ebro`), orden de imágenes 1 frontal · 2 hastial y porche · 3 distribución amueblada · 4 plano, textos alternativos (la plantilla los usa para distinguir render / plano), `eu_plan_image` y `eu_layout_image`.
- Fuentes en `docs/catalogo/sistema-europeo/ebro/`. IE-SE-02 / IE-SE-03 sin cambios. Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.
- Checklist para próximos modelos: tras `productSet`, verificar siempre publicación en Online Store, orden y alt de imágenes y los dos campos de imagen del plano.

## FORTUNA · aplicado el 2026-11-26

- Producto `FORTUNA` (`/products/fortuna`): `sistema-europeo`, `ACTIVE`, publicado en Online Store; 4 imágenes con alt (render frontal, porche y fachada lateral, distribución amueblada, plano); `eu_plan_image` y `eu_layout_image` enlazados; campos editoriales del piloto BURGAS incluidos desde el alta.
- Datos de IE-SE-01 en `docs/product-migrations/2026-11-26-fortuna-sistema-europeo.json`. Porche publicado como intervalo 10,2–10,7 m² (calculado con las cotas): el plano rotula 10,99 m², cifra que no resulta de sus cotas; se explica en `eu_plan_note`, como en la ficha.
- Altura de pared 2.770 mm (cubierta a un agua). IE-SE-02 / IE-SE-03 sin cambios. Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.

## GDANSK · aplicado el 2026-11-26

- Producto `GDANSK` (`/products/gdansk`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes con alt; plano y distribución enlazados; campos editoriales desde el alta. Datos en `docs/product-migrations/2026-11-26-gdansk-sistema-europeo.json`.
- «Dimensiones máximas» = 12,00 × 9,97 m (con porche). La ficha rotula 12,00 × 7,97 m como cuerpo sin porche; se detalla en especificaciones.
- Recintos sin numerar en el plano (tabla sin columna Nº); cotas en centímetros (`eu_plan_caption`); renders con porche prolongado ante un dormitorio, indicado en alt y en `eu_plan_note`. Pared de referencia 44 mm (opción 68 mm). Cubierta a varias aguas.

### Regla de textos alternativos (corrección 2026-11-26)

La plantilla trata como dibujo (sin recorte y sin etiqueta «Render») toda imagen cuyo alt contenga «plano» o «distribuci». En los renders **no** usar esas palabras: escribir «planta de referencia». Corregidos los alt de los renders de DUERO y GDANSK; revisados los 7 modelos.

## GILA · aplicado el 2026-11-26

- Producto `GILA` (`/products/gila`, `gid://shopify/Product/16272597549400`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt (renders sin «plano»/«distribuci»); plano y distribución enlazados; ficha IE-SE-01 (`GenericFile/75528286339416`). Datos en `docs/product-migrations/2026-11-26-gila-sistema-europeo.json`.
- «Dimensiones máximas» 5,87 × 6,92 m = cotas totales del plano con porche (sin discrepancia con la ficha).
- Recintos numerados (1–3) con superficies del plano a ejes; suma 32,05 m². El plano no dibuja el baño: queda dentro del recinto 3 («Salón y cocina, con baño»), indicado en `eu_plan_note`. Porche no rotulado: 5.610 × 1.010 mm = 5,67 m².
- Configuración de referencia: pared 34 mm sin aislar, uso estacional (`eu_use_note`); opción 44 mm, necesaria para aislar paredes. Carpinterías Silver line. Planta amueblada girada respecto al plano (indicado en alt).

## KARE · aplicado el 2026-11-26

- Producto `KARE` (`/products/kare`, `gid://shopify/Product/16272600727896`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt (renders sin «plano»/«distribuci»); `eu_plan_image` y `eu_layout_image` enlazados; ficha IE-SE-01 (`GenericFile/75528305508696`). Datos en `docs/product-migrations/2026-11-26-kare-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/kare/`.
- «Dimensiones máximas» 9,86 × 12,66 m = cuerpo 9.864 × 11.864 mm + terraza de 800 mm (suma de cotas). La ficha rotula 9,86 × 11,86 m como cuerpo sin terraza; ambas cifras en especificaciones y en la descripción.
- Recintos sin numerar (tabla sin columna Nº), superficies rotuladas: suma 108,68 m². Terraza no rotulada: 9.728 × 800 mm = 7,78 m² (`eu_terrace_label` «Terraza»: la ficha no la declara cubierta). Cotas en milímetros y centímetros (`eu_plan_caption`).
- Configuración de referencia: pared 44 mm sin aislar (opción 68 mm), cubierta a un agua con tela asfáltica, carpinterías gama Superior (opción Premium). `eu_use_note` sin calificar el uso como estacional: recoge la recomendación de la ficha (aislar para uso prolongado).
- Planta amueblada girada respecto al plano (terraza a la izquierda): indicado en alt y `eu_plan_note`. IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.
- QA en tienda: H1, cifras de cabecera, 8 secciones, tabla de recintos y descarga de la ficha verificados en `https://www.ideas-exteriores.com/products/kare`.
## Plantilla: campos opcionales para modelos sin plano acotado (2026-11-26)

Retrocompatibles: si faltan, la página se comporta como antes.

- `custom.eu_dimensions_label` / `custom.eu_height_label`: rótulos de las cifras de cabecera (por defecto «Dimensiones máximas» / «Altura de pared»).
- `custom.eu_plan_views` (json): `figure_label`, `plan_label`, `layout_label`, `layout_caption` del bloque de planta (p. ej. «Planta baja» / «Planta alta»).
- `custom.eu_rooms` sin `area`: tabla de dos columnas (`head`, `rooms[].detail`, `exterior[].detail`), sin totales.
- Las imágenes del bloque de planta usan su propio texto alternativo; el ajuste de la sección queda como respaldo.

## MANITOBA · aplicado el 2026-11-26

- Producto `MANITOBA` (`/products/manitoba`, `gid://shopify/Product/16272605380952`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt (renders sin «plano»/«distribuci»); `eu_plan_image` y `eu_layout_image` enlazados; ficha IE-SE-01 (`GenericFile/75528337129816`). Datos en `docs/product-migrations/2026-11-26-manitoba-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/manitoba/`.
- «Dimensiones máximas» 8,00 × 7,00 m = cotas totales del plano con el porche incluido (sin discrepancia con la ficha). Entre ejes 7.705 × 6.740 mm.
- Recintos numerados 1–5 + T, superficies del plano a ejes; suma 43,15 m². Porche cubierto rotulado 8,90 m² (no se recalcula). Zona de día = recintos 3 + 5 (19,57 m²), indicado en `eu_plan_intro` y `eu_plan_note`.
- Configuración de referencia: pared 34 mm sin aislar, uso estacional (`eu_use_note`); opción 44 mm, necesaria para aislar paredes. Cubierta a dos aguas con tégola; carpinterías Silver line. Planta amueblada con la misma orientación que el plano.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme (campos opcionales de GIZA no necesarios).
- QA en tienda: H1, cifras de cabecera, 8 secciones, tabla de recintos con Nº y descarga de la ficha verificados.

## MILK · aplicado el 2026-11-26

- Producto `MILK` (`/products/milk`, `gid://shopify/Product/16272612393304`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt (renders sin «plano»/«distribuci»); `eu_plan_image` y `eu_layout_image` enlazados; ficha IE-SE-01 (`GenericFile/75528375370072`). Datos en `docs/product-migrations/2026-11-26-milk-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/milk/`.
- **Primer modelo sin terraza ni porche.** Regla para los siguientes: no rellenar `eu_terrace_area` ni `eu_terrace_label` (la cabecera oculta la cifra) y omitir `exterior` en `eu_rooms` (la plantilla no pinta la tabla exterior). Indicarlo en `eu_plan_note` y en la descripción. Verificado en tienda: sin cifra vacía ni fila exterior. Sin cambios de theme.
- «Dimensiones máximas» 9,00 × 9,00 m = cotas totales del plano (entre ejes 8.665 × 8.665 mm). Recintos numerados 1–8, a ejes; suma 75,35 m². Distribuidor (8) abierto a la zona de día (1).
- Configuración de referencia: pared 44 mm sin aislar (opción 68 mm), cubierta a dos aguas con tégola, carpinterías gama Superior. Renders con terraza pavimentada, escalones y mobiliario ajenos al modelo: indicado en alt. Planta amueblada con la misma orientación que el plano.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración».

## GIZA · aplicado el 2026-11-26

- Producto `GIZA` (`/products/giza`, `gid://shopify/Product/16272604430680`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; ficha IE-SE-01 (`GenericFile/75528329822552`). Datos en `docs/product-migrations/2026-11-26-giza-sistema-europeo.json`.
- Primer modelo de dos plantas y sin plano acotado: usa los campos opcionales de la plantilla (huella del cuerpo 6,0 × 7,4 m, altura total 6.478 mm, conmutador «Planta baja / Planta alta», tabla de espacios por planta sin superficies). No se publican superficies hasta disponer del plano acotado.

### Regla de Liquid (corrección 2026-11-26)

No aplicar filtros dentro de los argumentos de `image_tag` (p. ej. `alt: x | default: y`): Shopify rechaza la sección sin avisar y la sincronización de GitHub no la sube. Asignar antes a una variable. Si un commit se rechaza, los ficheros que no cambien en el siguiente commit no se reenvían: hay que volver a tocarlos. Verificar siempre el `checksumMd5` del tema publicado tras cada push que afecte a `sections/`.

## LENA · aplicado el 2026-11-26

- Producto `LENA` (`/products/lena`, `gid://shopify/Product/16272614293848`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes con alt; plano y distribución enlazados; ficha IE-SE-01 (`GenericFile/75528384676184`). Datos en `docs/product-migrations/2026-11-26-lena-sistema-europeo.json`.
- 5,08 × 6,16 m con porche; recintos 17,72 m²; porche 11,09 m² por cotas (el plano rotula 11,43 m²). El plano numera con «2» la zona de día y el baño: se conserva la numeración y se explica en `eu_plan_note`. Pared 34 mm (uso estacional), opción 44 mm. Cubierta a un agua con lámina asfáltica.

## Plantilla: tabla de recintos por plantas (2026-11-30)

Retrocompatible. En `custom.eu_rooms.rooms` se admiten filas `{"group":"Planta baja"}` (encabezado de grupo) y `{"name":"Suma planta baja","area":"…","subtotal":true}` (subtotal). La columna Nº y la de superficie se activan si cualquier fila las lleva (antes se miraba solo la primera).

## MODERNA · aplicado el 2026-11-30

- Producto `MODERNA` (`/products/moderna`, `gid://shopify/Product/16284134211928`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt (renders sin «plano»/«distribuci»); `eu_plan_image` y `eu_layout_image` enlazados; ficha IE-SE-01 (`GenericFile/75611582136664`). Datos en `docs/product-migrations/2026-11-30-moderna-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/moderna/`.
- Sin terraza ni porche (regla MILK): sin `eu_terrace_*` y sin `exterior` en `eu_rooms`. Recintos sin numerar (sin columna Nº), suma rotulada 48,30 m²; zona de día 33,90 m². Plano acotado en centímetros (`eu_plan_caption`).
- 9,13 × 5,38 m = cotas totales del plano (913,4 × 538,0 cm). Pared 34 mm sin aislar, uso estacional; opción 44 mm, necesaria para aislar paredes. Cubierta a dos aguas asimétrica con tégola; carpinterías Silver line (la ficha no detalla número ni medidas: no se publican).
- Galería en el orden de la ficha: portada en perspectiva (fachada trasera + hastial del dormitorio), luego frontal de la fachada trasera. Planta amueblada con la misma orientación que el plano.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.
- QA: WebFetch bloqueado por `robots.txt` y la tienda no es accesible desde el entorno; verificado con captura del tema publicado (`theme_screenshot`, móvil): cifras de cabecera sin terraza, tabla de 4 recintos con 48,30 m², secciones completas.

## NASSER · aplicado el 2026-11-30

- Producto `NASSER` (`/products/nasser`, `gid://shopify/Product/16284135293272`): `sistema-europeo`, `ACTIVE`, publicado; 6 imágenes con alt; ficha IE-SE-01 (`GenericFile/75611597865304`). Datos en `docs/product-migrations/2026-11-30-nasser-sistema-europeo.json`.
- Dos plantas con plano acotado cada una: el bloque de planta conmuta «Planta baja / Planta alta» entre los dos planos acotados; las plantas amuebladas quedan en la galería (posiciones 3 y 4, que muestran las 4 primeras imágenes).
- Tabla agrupada por plantas con subtotales (36,71 + 36,55 = 73,26 m²); terraza en L 25,38 m² (rotulada). 9,07 × 7,51 m con terraza; pared 68 mm sin alternativa de espesor; altura de muro 3.120 mm.
- Sincronización del tema verificada por `checksumMd5` (plan y CSS).

## Plantilla: medida en lugar de superficie (2026-11-30)

Retrocompatible. Una fila de `custom.eu_rooms` (recintos o exterior) con `"dim":"596 × 198 cm"` muestra esa medida en lugar de «… m²». Para porches o balcones sin superficie publicada.

## OSLO 4×4 · aplicado el 2026-11-30

- Producto `OSLO 4×4` (`/products/oslo-4x4`, `gid://shopify/Product/16284137488728`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt; `eu_plan_image` (plano) y `eu_layout_image` (render interior) enlazados; ficha IE-SE-01 (`GenericFile/75611632206168`). Datos en `docs/product-migrations/2026-11-30-oslo-4x4-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/oslo-4x4/`.
- **Primer modelo tipo cabina** (envolvente curva, pared única de 42 mm). Sin cambios de theme; campos opcionales: `eu_height_label` «Altura» (2.830 mm, altura indicada por el fabricante, no altura de muro) y `eu_plan_views.layout_label` «Interior» con su `layout_caption` (la tercera imagen es un render interior, no una planta amueblada). `product_type` «Cabina de madera · Sistema Europeo».
- Opciones propias de la ficha: versión con alero y terraza (otras bajo consulta), pared 42 mm sin opción (opción vacía → «—»), aislamiento y otros acabados bajo estudio. Sin gamas de carpintería ni canalones.
- 6,36 × 4,06 m = cotas totales con terraza. Superficies rotuladas: interior 14,62 m² (= cotas a ejes 3.674 × 3.980 mm), terraza 10,09 m² (incluye la parte bajo el alero). Uso estacional.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración».

### QA: limitación de `theme_screenshot` (2026-11-30)

La captura de `theme_screenshot` muestra los **valores por defecto** de los campos leídos con `| default:` (`eu_terrace_label`, `eu_height_label`, `eu_plan_heading`, `eu_plan_intro`, `eu_use_note`, `eu_plan_views`), también en modelos ya verificados como MANITOBA. La tienda real los pinta bien (verificado con WebFetch en MANITOBA y OSLO 4×4). No usar la captura para validar esos rótulos: comprobar en la tienda real o leer los metafields por Admin API.

## OKA · aplicado el 2026-11-30

- Producto `OKA` (`/products/oka`, `gid://shopify/Product/16284137849176`): `sistema-europeo`, `ACTIVE`, publicado; 5 imágenes; ficha IE-SE-01 (`GenericFile/75611637580120`). Datos en `docs/product-migrations/2026-11-30-oka-sistema-europeo.json`.
- Dos plantas en un único plano acotado: conmutador «Plano acotado / Planta baja amueblada»; planta alta amueblada en la galería. Cabecera «Cuerpo de la casa 5,96 × 5,96 m» (sin porche) y «Porche y balcón 1,98 m de fondo» (sin superficie publicada; filas `dim` 596 × 198 cm). Recintos 33,96 + 11,30 = 45,26 m².

## PAMPLONA 4×4 · aplicado el 2026-11-30

- Producto `PAMPLONA 4×4` (`/products/pamplona-4x4`, `gid://shopify/Product/16284138832216`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes (incluye render interior); ficha IE-SE-01 (`GenericFile/75611666940248`). Datos en `docs/product-migrations/2026-11-30-pamplona-4x4-sistema-europeo.json`.
- Cabina de un espacio en arco, sin baño ni cocina. Cabecera con `eu_interior_label` «Superficie en planta» 14,85 m² (11,24 m² con altura ≥ 1,6 m, como desglose en la tabla) y `eu_height_label` «Altura total» 2.530 mm (dato del fabricante). Pared 42 mm sin aislar, uso estacional.

### Sincronización (2026-11-30)

Un push simultáneo con otra sesión dejó sin sincronizar `sections/ie-european-product-plan.liquid` aunque el código era válido. Se reenvió tocando el fichero; comprobado por `checksumMd5`.

## PAMPLONA 4×6 · aplicado el 2026-11-30

- Producto `PAMPLONA 4×6` (`/products/pamplona-4x6`, `gid://shopify/Product/16284139946328`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes; ficha IE-SE-01 (`GenericFile/75611706655064`). Datos en `docs/product-migrations/2026-11-30-pamplona-4x6-sistema-europeo.json`. Sin cambios de plantilla.
- Cabina de dos recintos (sala 12,02 m² y recinto posterior 7,84 m²; 15,03 m² con altura ≥ 1,6 m, desglosados por recinto). Cabecera «Cabina con alero 5,94 × 4,13 m» (sin terraza). Los renders son los de PAMPLONA 4×4 (lo indica la ficha): los alt avisan de que no muestran la longitud del modelo. El recinto posterior no tiene uso asignado y no se presenta como baño ni cocina.

## OSLO 4×6 · aplicado el 2026-11-30

- Producto `OSLO 4×6` (`/products/oslo-4x6`, `gid://shopify/Product/16284139913560`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt; plano y planta amueblada enlazados; ficha IE-SE-01 (`GenericFile/75611706065240`). Datos en `docs/product-migrations/2026-11-30-oslo-4x6-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/oslo-4x6/`.
- Patrón OSLO 4×4 (cabina, pared única 42 mm, `eu_height_label` «Altura» 2.830 mm del fabricante). Cabecera con `eu_dimensions_label` «Cabina con alero» 5,94 × 4,06 m sin terraza, como la ficha (no se calcula cota total con terraza). Recintos 1–3 + T rotulados (19,48 + 10,09 m²); terraza de 2.500 mm de fondo.
- **Renders exteriores reutilizados de OSLO 4×4** (lo declara la ficha): avisado en alt, descripción y `eu_plan_note`. Planta amueblada real, misma orientación que el plano.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.
- QA en la tienda real (WebFetch): rótulos de cabecera propios, tabla con Nº y suma, opciones con «—» en pared, aviso de renders y ficha enlazada.

## TEIDE · aplicado el 2026-11-30

- Producto `TEIDE` (`/products/teide`, `gid://shopify/Product/16284142797144`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes; plano y distribución enlazados; ficha IE-SE-01 (`GenericFile/75611778122072`). Datos en `docs/product-migrations/2026-11-30-teide-sistema-europeo.json`. Sin cambios de plantilla.
- Sin terraza ni porche (regla MILK). 8,00 × 6,25 m = cotas totales (entre ejes 7.705 × 5.985 mm); recintos 1–4, suma 46,32 m². Pared 34 mm sin aislar (uso estacional), opción 44 mm; carpinterías Silver line; altura de muro 2.430 mm.

## ROND XL · aplicado el 2026-11-30

- Producto `ROND XL` (`/products/rond-xl`, `gid://shopify/Product/16284142928216`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt; plano y planta amueblada enlazados; ficha IE-SE-01 (`GenericFile/75611782480216`). Datos en `docs/product-migrations/2026-11-30-rond-xl-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/rond-xl/`.
- Patrón MANITOBA: casa compacta con porche esquinero bajo la cubierta. 6,00 × 5,80 m = cotas totales con porche (entre ejes 5.740 × 5.540 mm). Recintos 1–3 + T a ejes: 25,91 m²; porche rotulado 6,02 m². Pared 34 mm (uso estacional), opción 44 mm; tégola; Silver line.
- Galería en el orden de la ficha: portada = render frontal (plataforma y escalones ajenos al modelo, indicado en alt). Planta amueblada con la misma orientación que el plano.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración». Sin cambios de theme.
- QA en la tienda real (WebFetch): cifras y rótulos de cabecera, encabezado propio de la planta, tabla con Nº y suma 25,91 m², ficha enlazada.

## VAN XL · aplicado el 2026-11-30

- Producto `VAN XL` (`/products/van-xl`, `gid://shopify/Product/16284144304472`): `sistema-europeo`, `ACTIVE`, publicado; 4 imágenes; plano y distribución enlazados; ficha IE-SE-01 (`GenericFile/75611808727384`). Datos en `docs/product-migrations/2026-11-30-van-xl-sistema-europeo.json`. Sin cambios de plantilla.
- 6,75 × 5,76 m con porche; recintos 32,83 m² (sin columna Nº: el plano no numera, aunque la ficha sí); porche 5,17 m² por cotas (430,8 × 120 cm). Cotas parciales que no suman las totales y cota de 405,2 cm en revisión: indicado en `eu_plan_note`. Pared 34 mm (uso estacional), opción 44 mm; Silver line.

## VOLTA · aplicado el 2026-11-30

- Producto `VOLTA` (`/products/volta`, `gid://shopify/Product/16284144632152`): `sistema-europeo`, `ACTIVE`, publicado en Tienda online; 4 imágenes con alt; plano y planta amueblada enlazados; ficha IE-SE-01 (`GenericFile/75611815510360`). Datos en `docs/product-migrations/2026-11-30-volta-sistema-europeo.json`; fuentes en `docs/catalogo/sistema-europeo/volta/`.
- **Primer modelo en ángulo.** Sin cambios de theme: `eu_dimensions_label` «Longitud de las alas» con «7,19 · 6,03 m» (no hay rectángulo envolvente acotado). Plano con cotas exteriores en centímetros y en su orientación original; no acota la anchura del ala de salón ni la terraza (`eu_plan_caption`).
- **Terraza sin superficie publicada** (en verificación): cabecera «Terraza: Tarima», como la ficha; sin fila `exterior` en `eu_rooms`; indicado en `eu_plan_note`. Regla para casos así: no calcular ni estimar la superficie.
- Recintos 1–4 con un decimal (rotulados): 48,3 m². Pared 44 mm (opción 68 mm), sin calificar el uso como estacional; cubierta a varias aguas con tégola; carpinterías gama Superior con medidas de la ficha.
- IE-SE-02 / IE-SE-03 sin cambios (mismo MD5). Precio 0,00 € → «Presupuesto según configuración».
- QA en la tienda real (WebFetch): cifras y rótulos de cabecera, encabezado y pie de planta propios, tabla 1–4 sin fila exterior, ficha enlazada.

## PVP · Modalidad A (suministro de kit) · aplicado el 2026-11-30

Precios tomados de la web del proveedor el 30/11/2026 (configuración base; el proveedor los marca como provisionales). Campaña Black Friday activa: `price` = precio vigente y `compareAtPrice` = precio sin promoción. **Al terminar la campaña hay que revisar los 24 precios.** Cabinas: versión «con terraza y alero».

| Modelo | PVP (€) | Tachado (€) |
|---|---:|---:|
| ALDAN | 33.363 | 39.250 |
| BURGAS | 16.380 | 19.271 |
| CATALAN | 49.982 | — |
| DUERO | 24.989 | 29.399 |
| EBRO | 37.323 | 43.909 |
| FORTUNA | 14.234 | 16.746 |
| GDANSK | 44.995 | 49.994 |
| GILA | 13.734 | 21.129 |
| GIZA | 31.486 | 37.042 |
| KARE | 45.942 | 51.047 |
| LENA | 8.813 | 13.558 |
| MANITOBA | 15.448 | 18.174 |
| MILK | 32.884 | 38.687 |
| MODERNA | 13.777 | 16.208 |
| NASSER | 54.591 | — |
| OKA | 43.642 | — |
| OSLO 4×4 | 13.193 | 15.521 |
| OSLO 4×6 | 18.140 | 21.341 |
| PAMPLONA 4×4 | 11.868 | 13.962 |
| PAMPLONA 4×6 | 15.139 | 17.811 |
| ROND XL | 9.425 | 14.500 |
| TEIDE | 15.566 | 18.313 |
| VAN XL | 12.768 | 15.021 |
| VOLTA | 29.748 | 34.998 |

## Colecciones del Sistema Europeo · 2026-11-30

- Colecciones: `casas-sistema-europeo` (18 modelos, plantilla `collection.sistema-europeo-casas`) y `minicasas-y-cabanas-sistema-europeo` (6 modelos, plantilla `collection.sistema-europeo-minicasas`).
- Patrón de la página de referencia `/collections/wpc-decking` (`collection.wpc-protech-decking`): sección editorial encima del listado + `main-collection` con la misma configuración (imagen apaisada en lugar de cuadrada, por los renders 3:2).
- Nueva sección reutilizable `sections/ie-european-collection-hub.liquid` (textos en ajustes y bloques `criterion` / `guide` / `faq`; sin URLs por defecto en el esquema). CSS `assets/ie-european-collection-hub.css`, derivado de `ie-wpc-protech-hub.css` y acotado a `.ie-euc-scope`; los ajustes del listado usan `body:has(.ie-euc-scope)` en lugar de la clase `collection-<handle>`, para no depender del handle.
- Migas: metafields `custom.n1`/`n2` de cada colección (Productos › Viviendas en madera), como `light-frame-houses`.

## Títulos y URL con superficie interior · 2026-11-30

- Los 24 productos del Sistema Europeo pasan a «MODELO 00,0 m²» (título, H1, miga de pan y SEO title) y a handle `modelo-00-0-m2` (p. ej. `volta-48-3-m2`, `pamplona-4x4-14-85-m2`, `ebro-79-m2`). Superficie = `custom.eu_interior_area`.
- GIZA no tiene `eu_interior_area` (sin plano acotado): se usa 52,3 m² (total de las dos plantas, 52,33 m², según prensa sectorial). Pendiente de confirmar con la ficha del proveedor.
- Redirecciones 301: `/products/<modelo>-timber-*` y `/products/<modelo>` apuntan directamente al nuevo handle (sin cadenas).
- Símbolo € a la derecha en todo el tema: las salidas `| money` y `| money_with_currency` pasan a `| money | remove: '€' | strip | append: ' €'` (con espacio duro), y el `data-money-format` del filtro de precio se transforma igual. Funciona con el formato actual de la tienda (`€{{amount_with_comma_separator}}`) y seguirá bien si se cambia a `{{amount_with_comma_separator}} €` en Configuración › General. El checkout y los correos usan el formato de la tienda: para ellos hay que cambiarlo en el admin (no hay API).
