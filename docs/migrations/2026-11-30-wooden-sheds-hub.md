# Casetas de madera — rediseño del hub

Fecha: 2026-11-30  
URL: https://www.ideas-exteriores.com/pages/wooden-sheds-and-outbuildings  
Template: `page.wooden-sheds.json` (ya era exclusiva de esta página)  
Sección: `sections/ie-timber-homes-hub.liquid` (compartida con Viviendas en madera; antes `ie-sheds-hub`)  
Referencia: `/pages/timber-homes-and-modules` (2026-11-30).

## Diagnóstico AS-IS

| Hallazgo | Impacto | Regla |
|---|---|---|
| Tarjeta «Casetas de entramado ligero» enlazada a `casetas-de-entramado-ligero`, cuyos 8 productos están en **borrador**. | Colección vacía en público: callejón sin salida. | V-11, gate de publicación |
| Faltaba `european-timber-mini-houses-and-cabins` (6 modelos, 14,6–25,9 m²). | Familia activa sin entrada desde su hub. | REQ-009 |
| Poolhouse y estudios como enlaces de texto; sin datos comparables. | Sin precalificación desde el hub. | P5, REQ-013 |
| SEO con «A MEDIDA» como reclamo principal. | Contradice catálogo curado. | REQ-032, AC-06 |
| Sección propia (`ie-sheds-hub`) con textos fijos en Liquid. | Dos hubs Habitables con código y estructura distintos. | AC-16 |

## Decisiones

- Se reutiliza la sección de Viviendas, ampliada de forma retrocompatible:
  - bloque `product_family` para un modelo único (Poolhouse Oasis+), con precio y nº de modelos en vivo;
  - bloque `alternative` para rutas secundarias (Casetas a medida, Estudios y oficinas, Viviendas).
  - El precálculo se indexa por `block.id` (antes por handle de colección).
- Familias principales: Minicasas y cabañas · Sistema Europeo, Casetas · Sistema SIP SmartFit, Casetas · Sistema SIP CompactKit, Poolhouse Oasis+ · Madera y aluminio. Nomenclatura homogénea con Viviendas.
- «Casetas a medida» se mantiene como **ruta secundaria** (alternativa), no como familia de catálogo (03 IA, AC-06).
- Medidas: automáticas para minicasas (m² en título); texto para SmartFit (4,5 × 3,5 m), CompactKit (3,5 × 3 – 4 × 3 m) y Poolhouse (según configuración).
- Sin prestaciones cuantitativas; avisos de uso residencial, licencias y alcance del precio.

## Validación técnica

- Theme Check: 0 incidencias (40 settings, límite 40).
- Viviendas en madera sigue funcionando con los mismos bloques (solo usa `family`).
- `ie-sheds-hub.liquid` y `ie-sheds-hub.css` quedan sin uso; se pueden retirar en una limpieza posterior.

## Despliegue

Push a `main` (sincronización con el tema `Ideas-Exteriores-2025/main`) + SEO de la página sin «a medida».
Rollback: `git revert` del commit.

## Incidencia de despliegue (resuelta)

La sincronización GitHub → Shopify rechazó la sección sin aviso en GitHub: el nombre de bloque
«Modelo destacado (producto)» superaba el **máximo de 25 caracteres** de Shopify. Theme Check no lo detecta.
Diagnóstico: subida de prueba a un tema no publicado (Dawn) con `theme_commit`, que devuelve el error exacto;
archivo de prueba eliminado después. Regla para futuras secciones: nombres de bloque ≤ 25 caracteres.
