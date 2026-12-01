# Homepage — correcciones de auditoría SEO (2026-12-01)

| Aviso | Causa | Acción |
|---|---|---|
| Title Tag 66 caracteres | Título fijado en snippets/meta-tags.liquid | «Casas prefabricadas de madera y casetas \| Ideas Exteriores» (58) |
| Heading Structure: 1 nivel saltado | snippets/resource-card.liquid pintaba `<h4>` en las tarjetas del menú/buscador, presentes en el HTML de todas las páginas (salto h1/h2 → h4) | Título de tarjeta como `<p>`; tipografía h4 replicada con `:where()` (especificidad 0): aspecto idéntico |
| Amount of Content 656 palabras | Contenido de la home sin bloques explicativos | Nueva sección `ie-home-guide`: 4 criterios + 6 preguntas visibles (sin acordeón) + JSON-LD FAQPage (~370 palabras) |
| Robots.txt no detectado | Falso positivo: Shopify sirve /robots.txt (con Sitemap) automáticamente; el auditor no pudo leerlo (protección anti-bots) | Sin cambios. No se crea robots.txt.liquid para no alterar las reglas por defecto de Shopify |

Limpieza adicional: eliminado en snippets/text.liquid el parche que sustituía el texto del hero por una versión antigua.
