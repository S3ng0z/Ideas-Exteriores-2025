# 2026-12-06 · Casas panel SIP: PVP de mercado, títulos y SEO

Alcance: los 15 modelos de la plantilla `panel-sip-enhance` (todos siguen en DRAFT).

## 1. Regla de precio

**Revisión 06-12-2026:** tarifa única fijada por negocio (475 / 950 / 1.475 €/m² sin IVA,
coeficientes ×1,00 / ×2,00 / ×3,11 sobre BASIC). Sustituye a la propuesta inicial
de 460 / 650 / 820 €/m².

Precio de **suministro de kit**, igual para todos los modelos, aplicado a la superficie
interior exacta de la ficha y redondeado a 100 €. La tienda publica con IVA incluido
(`taxesIncluded: true`), así que la tarifa sin IVA se multiplica por 1,21.

| Nivel | €/m² sin IVA | €/m² con IVA 21 % | Alcance (memoria de calidades) |
|---|---|---|---|
| BASIC | 475 | 574,75 | Panel SIP 124 mm, madera estructural, carpinterías; aislamiento de cubierta, control de vapor y revestimiento según modelo |
| STANDARD | 950 | 1.149,50 | BASIC + lana mineral interior y revestimiento de madera tratada |
| PASSIVE | 1.475 | 1.784,75 | STANDARD + lana mineral en fachada ventilada |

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

Posicionamiento: BASIC se sitúa en la franja alta del kit estructural; STANDARD y PASSIVE
se acercan al precio de vivienda SIP terminada aunque se venden como suministro, por lo que
la comunicación debe dejar claro el alcance de cada nivel.

**Pendiente:** validar los €/m² contra el coste real del proveedor antes de publicar.
La hoja «Análisis comercial, compras y pricing» no tiene costes todavía.

### Cambios respecto a la tarifa anterior

- ALICE, ELISA, NORA y NAIARA tenían 556,60 / 880 / 1.760 €/m² con IVA; pasan a
  574,75 / 1.149,50 / 1.784,75 €/m².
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
| JÁVEA 45 m² | 44,93 | 25.800 € | 51.600 € | 80.200 € | `javea-prefab-sip-house-45-m2` |
| MORAIRA 70 m² | 70,0 | 40.200 € | 80.500 € | 124.900 € | `moraira-prefab-sip-house-70-m2` |
| DENIA 86 m² | 86,5 | 49.700 € | 99.400 € | 154.400 € | `denia-prefab-sip-house-86-m2` |
| CALPE 44 m² | 44,0 | 25.300 € | 50.600 € | 78.500 € | `calpe-prefab-sip-house-44-m2` |
| BEGUR 42 m² | 42,22 | 24.300 € | 48.500 € | 75.400 € | `begur-prefab-sip-house-42-m2` |
| NERJA 33 m² | 33,0 | 19.000 € | 37.900 € | 58.900 € | `nerja-prefab-sip-house-33-m2` |
| SAARISEL 71 m² | 71,5 | 41.100 € | 82.200 € | 127.600 € | `saarisel-prefab-sip-house-71-m2` |
| NORDVIK 56 m² | 56,0 | 32.200 € | 64.400 € | 99.900 € | `nordvik-prefab-sip-house-56-m2` |
| ELISA 77 m² | 77,0 | 44.300 € | 88.500 € | 137.400 € | `elisa-prefab-sip-house-77-m2` |
| NORA 89 m² | 89,0 | 51.200 € | 102.300 € | 158.800 € | `nora-prefab-sip-house-89-m2` |
| CADAQUÉS 65 m² | 64,71 | 37.200 € | 74.400 € | 115.500 € | `cadaques-prefab-sip-house-65-m2` |
| ALTEA 84 m² | 84,2 | 48.400 € | 96.800 € | 150.300 € | `altea-prefab-sip-house-84-m2` |
| NAIARA 56 m² | 56,0 | 32.200 € | 64.400 € | 99.900 € | `naiara-prefab-sip-house-56-m2` |
| FORMENTERA 80 m² | 80,15 | 46.100 € | 92.100 € | 143.000 € | `formentera-prefab-sip-house-80-m2` |
| ALICE 117 m² | 117,0 | 67.200 € | 134.500 € | 208.800 € | `alice-prefab-sip-house-117-m2` |
