# Estructuras de jardín — rediseño del hub

Fecha: 2026-11-30  
URL: https://www.ideas-exteriores.com/pages/garden-structures-in-wood  
Template: `page.garden-structures-in-wood.json` (nueva; antes `page.producto`, compartida con `timber-services`)  
Sección: `sections/ie-timber-homes-hub.liquid` (compartida con Viviendas y Casetas) · Snippet nuevo: `snippets/ie-th-fact.liquid`

## Diagnóstico AS-IS

| Hallazgo | Impacto | Regla |
|---|---|---|
| Plantilla `page.producto` compartida y contenido en metafield JSON. | Cambios acoplados a otra página. | AC-16 |
| Las 5 tarjetas apuntaban a URLs heredadas (`custom-wooden-pergola`, `custom-wooden-porch`, `/collections/gazebos`, `natural-decking`, `protech-decking`). | Redirecciones o 404; señales SEO divididas. | P4 |
| «A medida» como promesa principal (títulos y meta description). | Contradice el catálogo curado. | REQ-032, AC-06 |
| Sin datos comparables ni guía por uso. | El usuario no puede precalificar. | P5, PF-01 |

## Decisiones

- Territorio **Exterior**: uso primero (sombra/refugio, reunión, suelo) y después la solución.
- Cinco soluciones con nombres homogéneos: Pérgolas · Madera a medida, Porches · Madera a medida, Cenadores · Madera, Tarimas · Madera natural, Tarimas · Composite WPC ProTech.
- Pérgolas y porches no tienen catálogo: nuevo bloque `page_family` (página + imagen de Files) con datos editables («Por proyecto», «Según espacio», «Presupuesto»).
- Cenadores y tarimas: nº de modelos y precio «desde» en vivo. En tarimas el precio se muestra **por m²** (`price_suffix`), coherente con las fichas.
- Etiquetas de columna configurables (`system_heading`, `fact_heading`) y etiqueta por tarjeta (`fact_label`): «Material» y «Medidas / tipo».
- Bloque `use` admite página (`link_1/link_2`) además de colección.
- Rejilla a 3 columnas cuando hay 3, 5 o 6 tarjetas.
- Alternativas: Casetas, Poolhouse Oasis+, Diseño 3D.

## Validación técnica

- Theme Check: único aviso `ExcessiveSettingsCount` (42 > 40). Es una recomendación de Theme Check, no un límite de Shopify: verificado subiendo una sección de 44 ajustes a un tema no publicado.
- Sección validada por Shopify antes del push (subida de prueba a Dawn, eliminada después).
- Viviendas y Casetas no cambian de contenido: los bloques nuevos son opcionales y los valores por defecto mantienen «Sistema constructivo» / «Superficie».

## Despliegue

Push a `main` + Admin: `templateSuffix = garden-structures-in-wood` y SEO sin «a medida».
Rollback: `templateSuffix = producto`.
