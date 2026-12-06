# 2026-12-06 · Casas panel SIP: PVP de mercado, títulos y SEO

Alcance: los 15 modelos de la plantilla `panel-sip-enhance` (todos siguen en DRAFT).

## 1. Regla de precio

Precio de **suministro de kit**, igual para todos los modelos, aplicado a la superficie
interior exacta de la ficha y redondeado a 100 €. La tienda publica con IVA incluido
(`taxesIncluded: true`), así que la tarifa sin IVA se multiplica por 1,21.

| Nivel | €/m² sin IVA | €/m² con IVA 21 % | Alcance (memoria de calidades) |
|---|---|---|---|
| BASIC | 460 | 556,60 | Panel SIP 124 mm, madera estructural, carpinterías; aislamiento de cubierta, control de vapor y revestimiento según modelo |
| STANDARD | 650 | 786,50 | BASIC + lana mineral interior y revestimiento de madera tratada |
| PASSIVE | 820 | 992,20 | STANDARD + lana mineral en fachada ventilada |

Siempre aparte: transporte, descarga, montaje, cimentación o base, instalaciones,
proyecto técnico y licencias. PASSIVE es un nivel de aislamiento, no una certificación
Passivhaus ni una vivienda llave en mano.

### Referencias de mercado (España, consultadas el 06-12-2026)

| Referencia | Precio | Alcance |
|---|---|---|
| panelsip.es · kit + transporte | 336 €/m² + IVA | Solo estructura SIP |
| panelsip.es · kit + transporte + cubierta | 410 €/m² + IVA | Estructura + cubierta |
| panelsip.es · casa 60 m² kit + SATE | 35.700 € + IVA (≈ 595 €/m²) | Estructura + envolvente exterior |
| neirohom.es / lacasamodular.es · kit básico | 395 €/m² | Solo paneles SIP |
| tcpansip.es · kit Apolo 40 m² | 10.890 € + IVA (≈ 272 €/m²) | Solo estructura, sin transporte |
| Pineca · SELIA PV 44 m² | 35.946 € IVA incl. (≈ 817 €/m²) | Kit de madera aislado |
| bosqhabitat.es · llave en mano SIP | 1.400–2.200 €/m² | Vivienda terminada |

Posicionamiento: BASIC queda algo por encima de un kit de estructura pura porque incluye
carpinterías y cubierta; STANDARD se alinea con kit + envolvente; PASSIVE queda por debajo
de cualquier vivienda terminada porque sigue siendo suministro.

**Pendiente:** validar los €/m² contra el coste real del proveedor antes de publicar.
La hoja «Análisis comercial, compras y pricing» no tiene costes todavía.

### Cambios respecto a la tarifa anterior

- ALICE, ELISA, NORA y NAIARA tenían 556,60 / 880 / 1.760 €/m² con IVA. BASIC no cambia;
  STANDARD baja a 786,50 y PASSIVE a 992,20 €/m², porque 1.760 €/m² por un kit sin montaje
  superaba el precio de mercado de una vivienda SIP terminada.
- Los otros 11 modelos tenían precio 0 € («según presupuesto»).

## 2. Títulos

Nombre + m² interiores redondeados a entero, sin redondear ,5 al alza (DENIA 86,50 → 86;
SAARISEL 71,5 → 71). Las cifras exactas se mantienen en la ficha y en los metafields `sip_area`.

## 3. SEO

- Título SEO: `NOMBRE xx m² · Casa prefabricada SIP | IDEAS EXTERIORES` (53–59 caracteres).
- Meta descripción: modelo, m², programa, «Kit desde X €, IVA incluido» (145–158 caracteres).
- Handle en inglés `{name}-prefab-sip-house-{m2}-m2`, con redirección 301 desde
  `{name}-sip-house-{m2}-m2` (`redirectNewHandle: true`).

## Textos dependientes actualizados

- Párrafo de precio de la descripción: «desde X € IVA incluido en suministro de kit».
- Nota de `custom.sip_tiers`: «Precios de suministro de kit, IVA incluido…».

## Resultado

| Producto | m² ficha | BASIC | STANDARD | PASSIVE | Handle |
|---|---|---|---|---|---|
| JÁVEA 45 m² | 44,93 | 25.000 € | 35.300 € | 44.600 € | `javea-prefab-sip-house-45-m2` |
| MORAIRA 70 m² | 70,0 | 39.000 € | 55.100 € | 69.500 € | `moraira-prefab-sip-house-70-m2` |
| DENIA 86 m² | 86,5 | 48.100 € | 68.000 € | 85.800 € | `denia-prefab-sip-house-86-m2` |
| CALPE 44 m² | 44,0 | 24.500 € | 34.600 € | 43.700 € | `calpe-prefab-sip-house-44-m2` |
| BEGUR 42 m² | 42,22 | 23.500 € | 33.200 € | 41.900 € | `begur-prefab-sip-house-42-m2` |
| NERJA 33 m² | 33,0 | 18.400 € | 26.000 € | 32.700 € | `nerja-prefab-sip-house-33-m2` |
| SAARISEL 71 m² | 71,5 | 39.800 € | 56.200 € | 70.900 € | `saarisel-prefab-sip-house-71-m2` |
| NORDVIK 56 m² | 56,0 | 31.200 € | 44.000 € | 55.600 € | `nordvik-prefab-sip-house-56-m2` |
| ELISA 77 m² | 77,0 | 42.900 € | 60.600 € | 76.400 € | `elisa-prefab-sip-house-77-m2` |
| NORA 89 m² | 89,0 | 49.500 € | 70.000 € | 88.300 € | `nora-prefab-sip-house-89-m2` |
| CADAQUÉS 65 m² | 64,71 | 36.000 € | 50.900 € | 64.200 € | `cadaques-prefab-sip-house-65-m2` |
| ALTEA 84 m² | 84,2 | 46.900 € | 66.200 € | 83.500 € | `altea-prefab-sip-house-84-m2` |
| NAIARA 56 m² | 56,0 | 31.200 € | 44.000 € | 55.600 € | `naiara-prefab-sip-house-56-m2` |
| FORMENTERA 80 m² | 80,15 | 44.600 € | 63.000 € | 79.500 € | `formentera-prefab-sip-house-80-m2` |
| ALICE 117 m² | 117,0 | 65.100 € | 92.000 € | 116.100 € | `alice-prefab-sip-house-117-m2` |
