# Resultados de búsqueda — rediseño (2026-12-01)

## Problemas detectados
- `search-header` pintaba un `<h3>Resultados de la búsqueda</h3>` antes del H1 (salto de jerarquía y título duplicado); el campo no mostraba el término buscado.
- Lista de 2 columnas con miniaturas pequeñas, sin familia ni descripción: «NURU VELA / NURU ARIA…» no dicen qué son ni qué medida tienen.
- Sin ordenación, sin filtro por tipo, paginación por defecto (texto no controlado) y textos fijos en código.
- Estado vacío enlazaba a /collections (listado genérico).

## Solución (una sola sección `ie-search-results`, plantilla `search.json` sin `search-header`)
1. Cabecera: antetítulo, H1 «Resultados para «q»» y buscador propio con el término cargado.
2. Barra: pestañas Todo / Productos / Información y servicios (parámetro `type`), total de resultados y orden (`search.sort_options`, solo si hay >1 producto).
3. Tarjetas de producto en rejilla 4/3/2/1: imagen 4:3, familia (metafield `custom.n3`), nombre, descripción (título SEO sin « | Ideas Exteriores»), precio («Desde» si varía; «Precio bajo presupuesto» si es 0) y «Ver modelo». Sin compra rápida.
4. Páginas: título + extracto.
5. Sin resultados: mensaje con el término, consejo y búsquedas habituales (editables).
6. Explorar: 4 accesos (Viviendas, Casetas, Estructuras de jardín, Sistemas) + enlace de contacto.
7. Paginación propia en español.

Todos los textos y enlaces son editables en el editor de temas. Copias: docs/backups/2026-12-01-ie-search-results.*, -search.json.
