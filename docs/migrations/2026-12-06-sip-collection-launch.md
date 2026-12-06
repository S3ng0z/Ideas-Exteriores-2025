# 2026-12-06 · Lanzamiento de la nueva gama SIP y rediseño de la colección

## Productos
- A borrador (9): HOME-SIP ALICE 117, LUNA 129, CAMELIA 163, LAIA 106, ARLET 187,
  ELISA 77, NAIARA 56, NORA 89 y VALERIA 97 m² (`home-sip-*-terrace`).
- Activados y publicados en Tienda online, POS, Shop y Google (15): JÁVEA, MORAIRA,
  DENIA, CALPE, BEGUR, NERJA, SAARISEL, NORDVIK, ELISA, NORA, CADAQUÉS, ALTEA,
  NAIARA, FORMENTERA y ALICE (plantilla `panel-sip-enhance`).
- Los 15 ya estaban en la colección; los HOME-SIP siguen en ella pero, en borrador,
  no se muestran en la tienda.

## Colección `gid://shopify/Collection/662870196568`
- Handle: `sip-panel-houses` → `prefab-sip-panel-houses` (redirección 301 automática).
- Título SEO: «Casas prefabricadas de panel SIP: modelos y precios | IDEAS EXTERIORES» (70).
- Metadescripción (147): «Casas prefabricadas de madera con panel SIP: 15 modelos de una
  planta, de 33 a 117 m², con planos y tres niveles. Kit desde 19.000 €, IVA incluido.»
- Orden: precio ascendente (antes «más vendidos», sin datos para la nueva gama).
- La plantilla sigue siendo `collection.sip-panel-houses` (template suffix).

## Tema
- `sections/ie-sip-collection.liquid` rehecha: cabecera con cifras dinámicas (modelos,
  rango de m² desde `custom.sip_area`, precio mínimo), niveles, alcance del kit, proceso,
  guías, FAQ y CTA. JSON-LD `CollectionPage` + `ItemList` y `FAQPage`.
- `assets/ie-sip-collection.css` reescrita (prefijo `ie-sipc`).
- Desacople del handle: condiciones por `collection.template_suffix` y clase de body
  `collection-tpl-<suffix>` (`layout/theme.liquid`); CSS compartido actualizado.
- Enlaces y selectores de colección del tema apuntan a `prefab-sip-panel-houses`.
- Tarjeta de producto: línea de distribución (`custom.sip_layout`) en esta colección.

## Pendiente fuera del tema
- Menú principal: el enlace «CASAS DE MADERA · SISTEMA SIP» es de tipo URL
  (`/collections/sip-panel-houses`); funciona por la redirección 301, pero conviene
  re-enlazarlo a la colección en Tienda online → Navegación.

## Revisión de diseño (márgenes)
- Unificados los márgenes laterales: todo el contenido usa el margen del tema
  (`--page-margin`: 16 px móvil / 40 px escritorio) y un ancho máximo común de 1.600 px,
  también para la cuadrícula (antes 32/24 px en las secciones propias y 2.400 px en la cuadrícula).
- Barra de filtros a «ancho de página» (`filter_width: centered`); antes iba a sangre y
  sin margen interior, pegada al borde.
- Cuadrícula en móvil con el mismo margen que el texto (`full_width_on_mobile: false`).
- Título de tarjeta con tipografía propia sin mayúsculas forzadas (el preset H5 del tema
  convertía «m²» en «M²»).
