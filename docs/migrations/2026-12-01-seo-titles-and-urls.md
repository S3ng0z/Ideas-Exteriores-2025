# Títulos SEO, metadescripciones y URL del catálogo

Fecha: 2026-12-01 · Base: doc 04 (keyword map). URL siempre en inglés (decisión de negocio; el doc 04 proponía slugs en español).

## Reglas
- Título: «keyword dominante: diferenciador | IDEAS EXTERIORES», 45–66 caracteres.
- Metadescripción: 139–156 caracteres; qué es, para qué, cómo comparar, llamada a la acción.
- Sin nº de modelos ni precios (caducan); sí medidas. «A medida» solo en Casetas a medida.

## Cambios de URL (301 automática desde la antigua)
| Antes | Ahora |
|---|---|
| /pages/timber-homes-and-modules | /pages/timber-homes |
| /pages/bespoke-wooden-pergolas | /pages/wooden-pergolas |
| /pages/bespoke-wooden-porches | /pages/wooden-porches |

- Eliminada la redirección previa /pages/timber-homes → /pages/timber-homes-and-modules (habría creado un bucle). Se mantiene /pages/viviendas-en-madera → /pages/timber-homes.
- El nombre del archivo de plantilla (`page.timber-homes-and-modules.json`) no cambia: la plantilla se asigna por `templateSuffix`, no por handle.
- Tema: URL y búsquedas `pages['…']` actualizadas en 14 archivos (hubs, home, colecciones, galería, llms.txt).
- Menús y metafields de migas de pan (`n2_url`) actualizados en Admin.

## Títulos aplicados (18 páginas)
Productos · Viviendas · Casas Sistema Europeo · Casas entramado ligero · Casas SIP · MaxSpace · Casetas · Minicasas · SmartFit · CompactKit · Poolhouse · Casetas a medida · Estructuras de jardín · Pérgolas · Porches · Cenadores · Tarima natural · Tarima WPC. Detalle en la conversación del 2026-12-01.

## Excepciones de SEO en el tema
`snippets/meta-tags.liquid` sobrescribía título y descripción de 4 páginas del alcance (timber-products, wooden-gazebos, light-frame-houses, sip-panel-houses), ignorando Admin. Eliminadas: el SEO de esas páginas vuelve a gobernarse desde Shopify Admin.
Quedan excepciones por handle para la home y para páginas de sistemas y servicios (fuera de este alcance); recomendación: migrarlas a Admin y vaciar el snippet de excepciones.
