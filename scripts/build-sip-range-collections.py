"""Genera las plantillas homogéneas de las tres gamas SIP de jardín.

Una única especificación (RANGES + COMMON) produce:
  templates/collection.sip-compactkit.json  -> /collections/sip-compactkit-sheds
  templates/collection.sip-smartfit.json    -> /collections/sip-smartfit-sheds
  templates/collection.studios-sip.json     -> /collections/sip-maxspace-studios-and-offices
Solo varía lo propio de cada gama (nombre, medidas, nº de diseños, uso). Ejecutar desde la raíz del repo.
"""
import json, re

RANGES = [
  dict(key="compact", file="templates/collection.sip-compactkit.json", handle="sip-compactkit-sheds",
       name="Casetas · Sistema SIP CompactKit", kicker="SIP CompactKit", tier="Gama compacta",
       sizes="3,5 × 3 · 4 × 3 m",
       lead="Casetas SIP CompactKit de 3,5 × 3 m y 4 × 3 m para almacenaje o un espacio auxiliar pequeño en el jardín.",
       n="Cuatro", models_heading="Cuatro diseños en dos medidas",
       models_prefix="SOFÍA mide 3,5 × 3 m; CAMILA, ISABELLA y RENATA, 4 × 3 m. ",
       short="Kits de 3,5 × 3 m y 4 × 3 m para almacenaje o un espacio auxiliar pequeño.", cta="Ver CompactKit"),
  dict(key="smart", file="templates/collection.sip-smartfit.json", handle="sip-smartfit-sheds",
       name="Casetas · Sistema SIP SmartFit", kicker="SIP SmartFit", tier="Gama media",
       sizes="4,5 × 3,5 m",
       lead="Casetas SIP SmartFit de 4,5 × 3,5 m para taller, almacenaje o un estudio ocasional en el jardín.",
       n="Seis", models_heading="Seis diseños de 4,5 × 3,5 m", models_prefix="",
       short="Casetas de 4,5 × 3,5 m para taller, almacenaje o un estudio ocasional.", cta="Ver SmartFit"),
  dict(key="max", file="templates/collection.studios-sip.json", handle="sip-maxspace-studios-and-offices",
       name="Estudios y oficinas · Sistema SIP MaxSpace", kicker="SIP MaxSpace", tier="Gama amplia",
       sizes="6 × 4 m",
       lead="Estudios y oficinas SIP MaxSpace de 6 × 4 m para teletrabajo, estudio o despacho de uso diario en el jardín.",
       n="Tres", models_heading="Tres diseños de 6 × 4 m", models_prefix="",
       short="Módulos de 6 × 4 m para teletrabajo o despacho de uso diario.", cta="Ver MaxSpace"),
]

LEVELS = [
  ("Panel SIP exterior", "124 mm: OSB-3 12 mm + EPS 100 mm + OSB-3 12 mm", "Igual que BASIC"),
  ("Aislamiento interior de muros", "No incluido", "Lana mineral de 72 mm sobre subestructura"),
  ("Espesor total de muro", "124 mm", "196 mm"),
  ("Barrera de vapor", "No incluida", "Incluida"),
  ("Aislamiento de cubierta", "No incluido", "Lana mineral con tablero OSB-3 interior de 12 mm"),
  ("Friso interior de cubierta", "Opcional", "Incluido"),
  ("Cubierta exterior", "Tégola asfáltica", "Tégola asfáltica"),
  ("Ventanas y puertas", "PVC blanco", "PVC blanco"),
]
INCLUDED = ["Panel SIP de muros y estructura de cubierta con vigas y correas", "Interior con placa de yeso y pintura",
            "Tarima exterior maciza tratada de 22 mm con lasur", "Ventanas y puertas de PVC blanco", "Cubierta exterior de tégola asfáltica"]
EXCLUDED = ["Montaje completo de la estructura en obra", "Solera o cimentación", "Instalación eléctrica", "Instalación de fontanería",
            "Transporte, proyecto y licencias, salvo que la propuesta los incluya"]
CRITERIA = [
  ("Uso previsto", "Para almacenaje o uso ocasional basta con BASIC. Si vas a trabajar o pasar tiempo dentro, valora STANDARD: añade aislamiento interior en muros y cubierta."),
  ("Base y montaje", "La solera o cimentación y el montaje completo no están incluidos. Defínelos antes de comparar precios."),
  ("Luz y agua", "Electricidad y fontanería no se incluyen. Prevé acometidas y recorrido de instalaciones desde la vivienda."),
  ("Licencia", "El trámite depende del municipio, de la posición en la parcela y del uso. Consulta la ordenanza antes de decidir."),
]
FAQ = [
  ("¿Qué diferencia hay entre BASIC y STANDARD?", "Comparten panel SIP, cubierta, carpinterías y acabados. STANDARD añade lana mineral en el interior de los muros (de 124 a 196 mm de espesor total), barrera de vapor, aislamiento de cubierta y friso interior."),
  ("¿El precio incluye el montaje?", "No. Según las fichas, el montaje completo de la estructura, la solera o cimentación, la electricidad y la fontanería no están incluidos. Pueden presupuestarse aparte."),
  ("¿Qué diferencia hay entre CompactKit, SmartFit y MaxSpace?", "Las tres gamas usan Sistema SIP y los mismos niveles de acabado; cambia el tamaño: CompactKit de 3,5 × 3 m y 4 × 3 m, SmartFit de 4,5 × 3,5 m y MaxSpace de 6 × 4 m, pensado para estudio u oficina."),
  ("¿Necesito licencia para instalarlo?", "Depende del municipio, de las dimensiones, de la posición en la parcela y del uso. Consulta la ordenanza municipal antes de comprar."),
  ("¿Se puede comprar directamente online?", "No. Son modelos bajo presupuesto: el importe final depende del nivel, la ubicación, la base y el montaje. Solicita presupuesto indicando el modelo elegido."),
  ("¿Puedo usarlo como vivienda?", "No automáticamente. Una caseta o un estudio de jardín no equivale a una vivienda: el uso residencial depende de la normativa urbanística, del proyecto y de las prestaciones justificadas."),
]

def build(r):
    blocks, order = {}, []
    def add(bid, typ, st): blocks[bid] = {"type": typ, "settings": st}; order.append(bid)
    for i, (l, a, b) in enumerate(LEVELS, 1): add(f"level_{i:02d}", "level_row", {"label": l, "value_1": a, "value_2": b})
    for i, t in enumerate(INCLUDED, 1): add(f"in_{i:02d}", "scope_included", {"text": t})
    for i, t in enumerate(EXCLUDED, 1): add(f"out_{i:02d}", "scope_excluded", {"text": t})
    for i, (t, x) in enumerate(CRITERIA, 1): add(f"criterion_{i:02d}", "criterion", {"title": t, "text": x})
    others = [o for o in RANGES if o["key"] != r["key"]]
    for i, o in enumerate(others, 1):
        add(f"alternative_{i:02d}", "alternative", {"index": f"0{i} · {o['tier']}", "title": o["name"], "text": o["short"],
                                                     "link": f"/collections/{o['handle']}", "label": o["cta"]})
    add("alternative_03", "alternative", {"index": "03 · Técnica", "title": "Sistema SIP", "text": "Cómo funciona el panel SIP y cuándo encaja.",
                                          "link": "/pages/sip-panels-system", "label": "Ver el sistema"})
    for i, (q, a) in enumerate(FAQ, 1): add(f"faq_{i:02d}", "faq", {"question": q, "answer": a})
    settings = {
      "eyebrow": f"Gamas SIP de jardín · {r['tier']}", "heading": r["name"],
      "lead": f"<p>{r['lead']} {r['n']} diseños y dos niveles de acabado, BASIC y STANDARD, con el mismo alcance para compararlos.</p>",
      "primary_label": "Ver modelos", "secondary_label": "Pedir presupuesto", "contact_link": "/pages/contact-ideas-exteriores",
      "footprint_label": "Medidas", "footprint_value": r["sizes"],
      "models_eyebrow": "Modelos", "models_heading": r["models_heading"],
      "models_intro": r["models_prefix"] + "Todos comparten Sistema SIP y niveles de acabado; cambia el diseño de cada modelo. Revisa imágenes y detalle en su ficha.",
      "card_kicker": r["kicker"], "card_cta": "Ver el modelo", "level_1_label": "BASIC", "level_2_label": "STANDARD",
      "price_note": "Precios de referencia con IVA según las fichas. No incluyen montaje completo de la estructura, solera o cimentación, instalación eléctrica ni fontanería. Pueden variar con el coste de las materias primas; la propuesta final se confirma por escrito.",
      "levels_eyebrow": "Niveles de acabado", "levels_heading": "BASIC o STANDARD: qué cambia",
      "levels_intro": "Los dos niveles comparten panel SIP, cubierta, carpinterías y acabados. STANDARD añade aislamiento interior en muros y cubierta.",
      "levels_note": "Composiciones según las fichas de producto. Las prestaciones finales dependen de la configuración y de la ubicación.",
      "scope_eyebrow": "Alcance", "scope_heading": "Qué incluye y qué no",
      "scope_intro": "Lo que no está incluido debe presupuestarse aparte o resolverse en obra antes de comparar precios.",
      "guide_eyebrow": "Antes de elegir", "guide_heading": "Lo que conviene revisar primero",
      "guide_intro": "El uso previsto decide el nivel de acabado, la base y las instalaciones. Revisa estos puntos antes de comparar precios.",
      "alternatives_eyebrow": "Otras gamas", "alternatives_heading": "Otras gamas SIP de jardín",
      "alternatives_intro": "Las tres gamas comparten sistema y niveles de acabado; cambian el tamaño y el uso al que se orientan.",
      "faq_eyebrow": "Preguntas frecuentes", "faq_heading": "Dudas habituales antes de presupuestar",
      "cta_eyebrow": "Siguiente paso", "cta_heading": "Elige el modelo. Después, el nivel.",
      "cta_text": "Indícanos el modelo, el nivel que te interesa y la ubicación. Te enviaremos una propuesta con el alcance por escrito.",
      "cta_label": "Pedir presupuesto",
    }
    tpl = {"sections": {"main": {"type": "ie-model-collection", "blocks": blocks, "block_order": order, "settings": settings}}, "order": ["main"]}
    head = f"/* /collections/{r['handle']} · {r['name']}. Generado por scripts/build-sip-range-collections.py: editar allí, no aquí. */\n"
    open(r["file"], "w").write(head + json.dumps(tpl, ensure_ascii=False, indent=2) + "\n")

for r in RANGES: build(r)
print("ok")
