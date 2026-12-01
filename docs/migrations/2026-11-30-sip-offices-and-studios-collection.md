# Estudios y oficinas · Sistema SIP — rediseño de la colección

Fecha: 2026-11-30  
URL: https://www.ideas-exteriores.com/collections/sip-offices-and-studios  
Template: `collection.studios-sip.json` (exclusiva; copia previa en `docs/backups/2026-11-30-collection.studios-sip-before.json`)  
Sección nueva: `sections/ie-model-collection.liquid` · CSS: `assets/ie-model-collection.css` (reutiliza `ie-timber-homes-hub.css`)

## Diagnóstico AS-IS

| Hallazgo | Impacto | Regla |
|---|---|---|
| Tarjetas con botón «Añadir» (quick-add al carrito), pero las fichas son de presupuesto (sin carrito). | Compra impulsiva en un modelo `quote`; contradice la ficha. | AC-F05, REQ-015, V-02 |
| Filtro de precio y ordenación para 3 productos. | Ruido sin valor de decisión. | AC-F18, V-10 |
| Secciones intro/outro de `ie-light-frame-collection`, que solo pintan para `light-frame-houses`. | Página reducida a breadcrumb + H1 + rejilla; sin contexto ni alcance. | REQ-014 |
| Sin comparativa BASIC/STANDARD ni exclusiones. | El usuario no puede comparar alcance antes de contactar. | PF-06, P5 |
| Nombre no homogéneo con los hubs. | Inconsistencia de navegación. | — |

## Decisiones

- H1 «Estudios y oficinas · Sistema SIP» (mismo nombre que en Viviendas y Productos). El título de la colección en Admin no se cambia.
- Tarjetas propias sin quick-add; precio por nivel desde `custom.price_basic` / `custom.price_standard` (fuente única: metafields de producto). CTA «Ver el modelo».
- Comparativa de niveles BASIC/STANDARD, alcance incluido / no incluido y criterios (uso diario, base, instalaciones, licencia), según las fichas de producto.
- Sin valores U ni prestaciones térmicas (PF-09): solo composiciones declaradas.
- Alternativas: Casetas SmartFit, Casas SIP, página del Sistema SIP.

## Validación técnica

- Sección autocontenida, `enabled_on: collection`, 39 settings, Theme Check sin incidencias.
- Paginación nativa (24), JSON-LD CollectionPage + ItemList + FAQPage.
- Sin `main-collection`: la colección no necesita filtros con 3 modelos. Si crece por encima de ~8 modelos, valorar reintroducirla sin quick-add.

Rollback: restaurar la copia de `docs/backups`.

## 2026-12-01 · Nombres, URL y SEO de las colecciones SIP

| Colección | Título en Admin | Handle | Título SEO |
|---|---|---|---|
| Estudios y oficinas | ESTUDIOS Y OFICINAS · SISTEMA SIP MAXSPACE | `sip-offices-and-studios` → **`sip-maxspace-studios-and-offices`** (301 automática) | Estudios y oficinas SIP MaxSpace de 6 × 4 m \| IDEAS EXTERIORES |
| SmartFit | CASETAS · SISTEMA SIP SMARTFIT | `sip-smartfit-sheds` (sin cambio: ya es la traducción del nombre) | Casetas SIP SmartFit de 4,5 × 3,5 m \| IDEAS EXTERIORES |
| CompactKit | CASETAS · SISTEMA SIP COMPACTKIT | `sip-compactkit-sheds` (sin cambio) | Casetas SIP CompactKit de 3,5 × 3 y 4 × 3 m \| IDEAS EXTERIORES |

Patrón de handle: `sistema-gama-familia`, en inglés (como `sip-panel-houses`, `european-timber-houses`).
Referencias del tema actualizadas a la nueva URL y nombre visible «Estudios y oficinas · Sistema SIP MaxSpace» en Viviendas, Casetas, Productos y la propia colección.
Menús: enlaces HTTP de las tres colecciones sustituidos por enlaces de tipo colección (siguen cualquier cambio futuro de handle).
