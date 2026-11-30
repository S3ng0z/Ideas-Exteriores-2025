# Productos — rediseño del hub raíz

Fecha: 2026-11-30  
URL: https://www.ideas-exteriores.com/pages/timber-products  
Template: `page.timber-products.json` (exclusiva; copia previa en `docs/backups/2026-11-30-page.timber-products-before.json`)  
Sección: `sections/ie-timber-homes-hub.liquid` (compartida con Viviendas, Casetas y Estructuras de jardín)

## Diagnóstico AS-IS

| Hallazgo | Impacto | Regla |
|---|---|---|
| Las tarjetas saltaban directamente a colecciones y no enlazaban a los tres hubs (Viviendas, Casetas, Estructuras). | El nivel intermedio de decisión quedaba fuera del recorrido; breadcrumbs y journey incoherentes. | 03 IA §5.4/§6, P2 |
| Faltaban Sistema Europeo (casas y minicasas: 24 modelos). | Familias activas sin entrada desde el catálogo raíz. | REQ-009 |
| Tarima WPC enlazada a `/collections/wpc-protech-decking` (la colección es `wpc-decking`). | Enlace roto o redirigido. | P4 |
| CTA principal a `/collections/all`. | Listado indiferenciado de todo el catálogo, contrario a «task-first». | PF-01, §14.10 |
| Nombres no homogéneos y sin datos de catálogo. | Sin precalificación. | P5 |

## Decisiones

- Tres tarjetas, una por hub: Viviendas de madera, Casetas de madera, Estructuras de jardín (bloque `page_family`).
- `page_family` admite ahora `collections` (collection_list): suma modelos y calcula el precio «desde» en vivo; `models_add` (productos sueltos, p. ej. Poolhouse) y `models_suffix` («+ a medida»).
- Estructuras de jardín muestra «Según solución» en «Desde» porque mezcla €/m² (tarimas) con precios por unidad y proyectos.
- `models_label` y `price_label` dejan de tener valor por defecto (Estructuras de jardín los fija explícitamente).
- Alternativas: Sistemas constructivos, Servicios, Trabajos realizados.

## Despliegue

Push a `main` + SEO de la página. Rollback: restaurar la copia de `docs/backups`.
