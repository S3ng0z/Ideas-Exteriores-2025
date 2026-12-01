# Casetas · Sistema SIP SmartFit — rediseño de la colección

Fecha: 2026-12-01  
URL: https://www.ideas-exteriores.com/collections/sip-smartfit-sheds  
Template: `collection.sip-smartfit.json` (nueva; antes plantilla genérica `collection.json`, compartida)  
Sección: `sections/ie-model-collection.liquid` (compartida con Estudios y oficinas · Sistema SIP MaxSpace)

## Diagnóstico AS-IS

| Hallazgo | Regla |
|---|---|
| Quick-add «Añadir» en 6 modelos cuyas fichas son solo de presupuesto. | AC-F05, V-02 |
| Filtro de precio y ordenación para 6 productos. | AC-F18 |
| Título como H3, sin H1 ni introducción. | Accesibilidad / SEO |
| «Productos relacionados» con casas de 55–162 m² al pie. | Coherencia de familia |
| Sin comparativa BASIC/STANDARD ni exclusiones. | PF-06 |

## Decisiones

- Plantilla propia (no se toca `collection.json`, que usan otras colecciones).
- Misma estructura y contenido técnico que MaxSpace (niveles y alcance idénticos según las fichas), con huella 4,5 × 3,5 m, seis diseños y alternativas por tamaño: CompactKit, MaxSpace, Minicasas.
- La sección normaliza la medida de la tarjeta: «4.5M x 3.5 m» → «4,5 m × 3,5 m» (sin cambiar el título del producto en Admin).

Rollback: `templateSuffix = ""`.
