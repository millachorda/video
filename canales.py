"""
Un mismo bot para varios canales de YouTube: cada uno con su tema, su estilo y sus archivos.

El canal se elige con la variable de entorno CANAL (por defecto, CurioMind). Para añadir un canal:
copia una entrada, crea su carpeta en canales/<id>/ y conéctalo con
    python conectar_youtube.py client_secret.json <id>
"""
import os

CANALES = {
    "curiomind": {
        "nombre": "CurioMind",
        "carpeta": ".",               # El primer canal guarda sus archivos en la raíz (como siempre)
        "secret_youtube": "YT_REFRESH_TOKEN",
        "particulas": True,
        "estilo_ilustracion": "dark moody palette, night or dusk light, mystery documentary atmosphere",
        # Identidad propia: voz grave y algo más lenta, amarillo, franquicia "Expediente #N"
        "voz": "en-US-AndrewMultilingualNeural", "velocidad": "+4%", "tono": "-2Hz",
        "voces_reserva": ["en-US-BrianMultilingualNeural", "es-ES-AlvaroNeural"],
        "acento": (255, 222, 0), "planos": (2.2, 3.4), "golpes": True, "destellos": True, "marcadores": None,
        "sufijo_titulo": " (caso REAL)",
        # Antes de publicar se comprueba que el caso tenga artículo en la Wikipedia (Gemini a veces se los inventa)
        "verificar_real": True,
        "tiktok": True,               # La cuenta de TikTok conectada es la de este canal
        "partes": 1,                  # Shorts autónomos: cada vídeo, una historia completa
        "serie": ("Este caso real de misterio", "la investigación, las pruebas, los testigos, las teorías…",
                  "cuenta lo que se sabe hoy",
                  "Usa SOLO hechos reales y documentados de este caso; puedes añadir detalles reales conocidos, "
                  "pero no inventes nombres, fechas, cifras ni escenas. Si no hay tantos hechos, profundiza en el "
                  "contexto histórico, la investigación y las teorías publicadas."),
        "etiqueta": "EXPEDIENTE #{n}",
        "color_etiqueta": (220, 30, 45),
        "musica": "misterio",
        "oscuro": True,
        "categoria": "24",            # Entretenimiento
        "tema": "historia de misterio real",
        "ejemplos_gancho": "'Desaparecieron 39 personas en pleno vuelo', "
                           "'Encontraron su diario escrito por otra persona'",
        "ganchos_genericos": ["Este caso sigue sin resolverse.", "Nadie ha conseguido explicar lo que pasó.",
                              "Lo que ocurrió aquí sigue siendo un misterio."],
        "estilo_busquedas": "atmosféricos y oscuros",
        "busquedas_genericas": ["dark forest fog", "abandoned house", "night sky stars", "old documents",
                                "foggy road night", "candle dark", "dark corridor", "storm clouds"],
        "palabras_clave": ["NADIE", "NUNCA", "JAMÁS", "MUERTE", "MUERTOS", "ASESINATO", "DESAPARECIÓ",
                           "DESAPARECIERON", "DESAPARICIÓN", "SANGRE", "CADÁVER", "MISTERIO", "INEXPLICABLE",
                           "SECRETO", "EXTRAÑO", "TERROR", "SEÑAL", "NINGUNA", "NINGÚN"],
        "cierre": [("¿TÚ QUÉ CREES?", True), ("COMENTA TU TEORÍA", False), ("Y SÍGUEME PARA MÁS", False)],
        "hashtags_youtube": "#misterio #casosreales #sinresolver #enigma #shorts",
        "hashtags_tiktok": "#misterio #casosreales #sinresolver #parati #fyp",
        "etiquetas": ["Shorts", "Misterio", "CasosReales", "SinResolver", "Enigma"],
        "encargo_historias": """historias para vídeos cortos de un canal de misterios reales sin resolver.

Reglas:
- Solo casos REALES, muy conocidos y bien documentados (desapariciones, señales, crímenes sin resolver, enigmas históricos). No inventes casos, nombres, fechas ni cifras; si dudas de un dato, no lo incluyas.
- La primera frase tiene que impactar por sí sola (un dato inquietante, no una introducción), cuenta los hechos clave y termina con una pregunta abierta sobre el misterio.""",
    },
    "ysi": {
        "nombre": "¿Y Si…?",
        "carpeta": "canales/ysi",
        "secret_youtube": "YT_REFRESH_TOKEN_YSI",
        "particulas": True,
        "estilo_ilustracion": "bright vivid colors, epic sci-fi and nature scenes, dramatic sky",
        # Voz femenina enérgica, cian, cronómetro en pantalla ("10 MINUTOS", "3 DÍAS")
        # Voz elegida por el usuario: Jorge, humanizado con Chatterbox (expresividad entre 0,4 y 0,6)
        "voz_natural": {"referencia": "es-MX-JorgeNeural", "expresividad": 0.5},
        "voz": "es-MX-JorgeNeural", "velocidad": "+5%", "tono": "+0Hz",
        "voces_reserva": ["en-US-EmmaMultilingualNeural", "es-ES-ElviraNeural"],
        "acento": (0, 220, 255), "planos": (2.0, 3.0), "golpes": True, "destellos": True, "marcadores": "tiempo",
        "sufijo_titulo": "",
        "tiktok": False,
        "partes": 1,
        "serie": ("Este escenario hipotético", "las consecuencias siguientes en orden (segundos, horas, días, "
                  "años…), cada vez más extremas", "cuenta cómo quedaría todo al final",
                  "Usa ciencia real: cifras y hechos científicos conocidos; si algo es incierto, dilo así. "
                  "No inventes datos."),
        "etiqueta": "¿QUÉ PASARÍA SI…?",
        "color_etiqueta": (30, 110, 230),
        "musica": "epica",
        "oscuro": False,
        "categoria": "28",            # Ciencia y tecnología
        "tema": "situación hipotética explicada con ciencia real",
        "ejemplos_gancho": "'¿Y si la Luna desapareciera esta noche?', "
                           "'Si dejaras de dormir, en 11 días pasaría esto'",
        "ganchos_genericos": ["¿Y si esto pasara mañana?", "Esto es lo que pasaría de verdad.",
                              "La ciencia tiene una respuesta inquietante."],
        "estilo_busquedas": "espectaculares (espacio, naturaleza, ciudades, ciencia)",
        "busquedas_genericas": ["earth from space", "city timelapse night", "ocean waves aerial",
                                "galaxy stars", "lightning storm", "volcano eruption", "laboratory science",
                                "sunrise planet"],
        "palabras_clave": ["NADIE", "NUNCA", "TODOS", "PLANETA", "TIERRA", "SOL", "LUNA", "DESAPARECERÍA",
                           "MORIRÍAMOS", "SEGUNDOS", "MINUTOS", "HORAS", "DÍAS", "AÑOS", "MILLONES",
                           "IMPOSIBLE", "CATÁSTROFE"],
        "cierre": [("¿TÚ QUÉ HARÍAS?", True), ("COMÉNTALO", False), ("Y SÍGUEME PARA MÁS", False)],
        "hashtags_youtube": "#quepasariasi #ciencia #curiosidades #ysi #shorts",
        "hashtags_tiktok": "#quepasariasi #ciencia #curiosidades #parati #fyp",
        "etiquetas": ["Shorts", "QuePasariaSi", "Ciencia", "Curiosidades", "Hipotetico"],
        "encargo_historias": """guiones para vídeos cortos de un canal de "¿Qué pasaría si…?" (escenarios hipotéticos explicados con ciencia).

Reglas:
- Cada guion plantea UNA situación hipotética llamativa (la Tierra deja de girar, un humano en Marte sin traje, desaparecen las abejas, nunca duermes, cae un rayo en el mar a tu lado…) y explica paso a paso lo que pasaría según la ciencia real. No inventes datos: usa cifras y hechos científicos conocidos; si algo es incierto, dilo así.
- Cuéntalo como una LÍNEA DE TIEMPO que va a más, con un dato numérico en cada salto, y escribe los tiempos con números: "En 1 segundo…", "A los 10 minutos…", "Tras 3 días…", "En 100 años…" (salen en pantalla como cronómetro).
- Da la respuesta final (cómo acaba todo) antes de terminar: el vídeo tiene que cerrarse solo.
- La primera frase es la pregunta "¿Qué pasaría si…?" o un dato que la haga irresistible, después una progresión que vaya a más (en segundos, en horas, en días…) y termina con una pregunta al espectador.""",
    },
    "decero": {
        "nombre": "De Cero a Millón",
        "carpeta": "canales/decero",
        "secret_youtube": "YT_REFRESH_TOKEN_DECERO",
        "particulas": False,
        "estilo_ilustracion": "bright clean colors, cities, shops, offices and factories, upbeat business mood",
        # Voz de narrador de negocios, verde dinero, rótulo de la marca o "MARCA A VS MARCA B"
        "voz": "en-US-BrianMultilingualNeural", "velocidad": "+8%", "tono": "+0Hz",
        "voces_reserva": ["en-US-AndrewMultilingualNeural", "es-ES-AlvaroNeural"],
        "acento": (60, 230, 120), "planos": (2.0, 3.2), "golpes": True, "destellos": True, "marcadores": None,
        "sufijo_titulo": "",
        "tiktok": False,
        "partes": 1,
        "serie": ("Esta historia real de emprendimiento", "los primeros pasos, los fracasos, las decisiones "
                  "clave, cómo creció…", "cuenta dónde está hoy y qué se puede aprender",
                  "Usa SOLO hechos reales y documentados; no inventes nombres, fechas, cifras ni escenas. "
                  "Escribe las cifras con números (43 dólares, 1.200 millones), no con letras. "
                  "Sin consejos de inversión."),
        "etiqueta": "HISTORIA REAL",
        "color_etiqueta": (20, 160, 80),
        "musica": "epica",
        "oscuro": False,
        "categoria": "27",            # Educación
        "tema": "historia real de una marca o empresa muy conocida",
        # Ganchos que mejor han funcionado en el canal (más de 1.000 visitas cada uno)
        "ejemplos_gancho": "'Salvador Dalí diseñó Chupa Chups en una hora', "
                           "'Con cuatro coches rotos, Lamborghini desafió a Ferrari', "
                           "'McDonald's nació en 1948 con 8 hamburguesas', "
                           "'Nintendo traicionó a Sony en una feria'",
        "ganchos_genericos": ["Empezó sin nada.", "Todos le dijeron que era imposible.",
                              "Así nació una empresa gigante."],
        "estilo_busquedas": "de negocios, dinero, tiendas, fábricas y ciudad (lo que muestre la historia)",
        "busquedas_genericas": ["city skyline", "office work night", "money counting", "startup team",
                                "factory production", "stock market screen", "laptop typing", "shop opening"],
        "palabras_clave": ["NADIE", "NUNCA", "TODOS", "MILLONES", "MILLÓN", "DÓLARES", "EUROS", "QUIEBRA",
                           "FRACASO", "ÉXITO", "IMPOSIBLE", "GARAJE", "DESPEDIDO", "PRIMERA", "IMPERIO"],
        "cierre": [("¿TÚ LO HABRÍAS HECHO?", True), ("COMÉNTALO", False), ("Y SÍGUEME PARA MÁS", False)],
        "hashtags_youtube": "#emprender #emprendedores #negocios #historiasreales #shorts",
        "hashtags_tiktok": "#emprender #emprendedores #negocios #parati #fyp",
        "etiquetas": ["Shorts", "Emprender", "Emprendedores", "Negocios", "HistoriasReales"],
        "encargo_historias": """historias para vídeos cortos de un canal sobre cómo empezaron las marcas y empresas que todo el mundo conoce.

Qué funciona en este canal (los datos lo demuestran):
- REGLA DE ORO: solo marcas que conoce cualquier chaval de 15 años en España y en Latinoamérica. Prohibidas las
  marcas regionales o pequeñas (Panishop, Campofrío, Central Lechera Asturiana, Eroski, Camper, Olivetti, Toni & Guy…):
  esos vídeos no llegan a 200 visitas. Si dudas de si es lo bastante famosa, no lo es.
- Marcas que el público de España usa o conoce SÍ o SÍ: Zara, Mercadona, Chupa Chups, Mango, IKEA, Nike, Adidas y Puma, Apple, Coca-Cola, McDonald's, Netflix, Red Bull, LEGO, Starbucks, Ferrari y Lamborghini, Spotify, Amazon, Nintendo, Samsung, PlayStation, Telepizza, Primark, Rolex… Evita empresas o personas que el gran público no conoce.
- Mezcla tres tipos: cómo empezó una marca famosa desde casi nada; el error que costó miles de millones (Blockbuster y Netflix, Kodak y la cámara digital, Nokia y el smartphone, la discográfica que rechazó a los Beatles…); y rivalidades (Adidas contra Puma, Ferrari contra Lamborghini, Coca-Cola contra Pepsi).
- Lo que más visitas trae es UN DATO SORPRENDENTE Y POCO CONOCIDO de una marca famosa (Dalí diseñó el logo de
  Chupa Chups en una hora, Lamborghini empezó porque Ferrari le despreció, Nintendo traicionó a Sony en una feria).
  Evita las historias que todo el mundo ya se sabe (el garaje de Apple, "cómo nació X") salvo que cuentes un dato
  que casi nadie conoce. Nada de frases vagas ("salvar la música", "empezó con una lata vacía").
- La primera frase lleva el NOMBRE DE LA MARCA y una CIFRA o un contraste brutal en las primeras 8 palabras ("Con solo 43 dólares prestados, Nike…"). Nunca empieces con el año ("En 1976…" o "En mil novecientos…"): la fecha va después.
- Escribe las cifras con números (43 dólares, 1.200 millones, 1976), no con letras.

Reglas:
- Solo hechos REALES y verificables, del nivel de lo que cuenta la Wikipedia: nombres, países, fechas y cifras exactos. Si no estás seguro de un dato, no lo uses; es mejor una historia más corta que un dato falso.
- Cuenta la historia, no des consejos de inversión ni prometas dinero fácil.
- Termina con una pregunta al espectador.""",
    },
    "relatos": {
        "nombre": "Relatos de Med1anoche",
        "carpeta": "canales/relatos",
        "secret_youtube": "YT_REFRESH_TOKEN_RELATOS",
        "activo": True,   # Reconectado el 22-11-2026 (comprobado con probar-canal.yml)
        "particulas": True,
        "estilo_ilustracion": "dark eerie palette with muted purple and blue tones, horror atmosphere, long shadows",
        # Terror: voz española lenta y grave, violeta, planos largos sin golpes ni destellos (dan tensión)
        "voz": "es-ES-AlvaroNeural", "velocidad": "-6%", "tono": "-6Hz",
        "voces_reserva": ["en-US-AndrewMultilingualNeural", "en-US-BrianMultilingualNeural"],
        "acento": (190, 140, 255), "planos": (3.5, 5.0), "golpes": False, "destellos": False, "marcadores": None,
        "sufijo_titulo": "",
        "tiktok": False,
        "partes": 1,
        "aviso": "Relato de ficción: personajes y hechos inventados.",
        "serie": ("Este relato de terror y suspense de ficción", "la tensión que crece, pistas inquietantes y "
                  "giros", "revela el giro final",
                  "Es ficción original: inventa personajes y escenas, pero no uses nombres de personas reales "
                  "ni presentes hechos reales como ciertos. Nada de violencia explícita ni gore: el miedo viene "
                  "de lo que se insinúa."),
        "etiqueta": "RELATO DE FICCIÓN",
        "color_etiqueta": (120, 40, 200),
        "musica": "misterio",
        "oscuro": True,
        "categoria": "24",
        "tema": "relato corto de terror y suspense de ficción",
        "ejemplos_gancho": "'Mi vecino lleva tres días sin parpadear', "
                           "'Las 3:33 y alguien llama desde mi móvil', "
                           "'Si oyes tu nombre en el bosque, no contestes'",
        "ganchos_genericos": ["Esto empezó una noche normal.", "Nunca debí abrir esa puerta.",
                              "Escucha esto antes de dormir."],
        "estilo_busquedas": "nocturnos, oscuros e inquietantes",
        "busquedas_genericas": ["dark hallway night", "old house night", "flickering light", "foggy forest night",
                                "full moon clouds", "empty street night", "door opening dark", "rain window night"],
        "palabras_clave": ["NADIE", "NUNCA", "JAMÁS", "MUERTO", "SANGRE", "OSCURIDAD", "PUERTA", "SOMBRA", "GRITO",
                           "MEDIANOCHE", "SOLO", "SOLA", "DETRÁS", "SILENCIO", "ALGUIEN"],
        "cierre": [("¿QUÉ HABRÍAS HECHO TÚ?", True), ("COMÉNTALO", False), ("Y SÍGUEME PARA MÁS", False)],
        "hashtags_youtube": "#relatos #historiasdeterror #creepypasta #ficcion #shorts",
        "hashtags_tiktok": "#relatos #historiasdeterror #creepypasta #parati #fyp",
        "etiquetas": ["Shorts", "Relatos", "HistoriasDeTerror", "Creepypasta", "Ficcion"],
        "encargo_historias": """relatos cortos de ficción de terror y suspense para un canal de historias inventadas.

Reglas:
- Ficción original: inventa personajes y situaciones (en primera o tercera persona). No uses nombres de personas reales ni presentes hechos reales como si fueran ciertos.
- Miedo psicológico y suspense (algo que no encaja, una presencia, una regla que no se debe romper…), sin violencia explícita ni gore.
- La primera frase tiene que inquietar por sí sola y el final deja un giro o una pregunta inquietante.
- Lo que da miedo es una PRESENCIA o una AMENAZA (alguien que no debería estar, algo que imita a una persona, una
  regla que alguien rompe, una llamada, una visita a medianoche), nunca un aparato raro. PROHIBIDA la fórmula
  "Mi [electrodoméstico/objeto] en [ciudad] hace algo extraño" (tostadoras, routers, impresoras, lavadoras, cajeros,
  felpudos…): esos vídeos no pasan de 30 visitas. No pongas el nombre de la ciudad en la primera frase.
- Varía mucho de un relato a otro: carreteras de noche, bosques, pueblos abandonados, hospitales, campamentos,
  turnos de noche, mensajes de alguien que ya murió, niños que dicen cosas que no deberían saber, "reglas" de un
  trabajo raro, alguien que llama a la puerta y se parece a un familiar…
- Ritmo de miedo: frases cortas y pausas con puntos suspensivos ("La puerta seguía cerrada… pero el pomo giraba.") justo antes del momento más tenso.
- Es ficción ORIGINAL: no adaptes creepypastas ni leyendas ya publicadas.""",
    },
    "datos": {
        "nombre": "Datos Imposibles",
        "carpeta": "canales/datos",
        "secret_youtube": "YT_REFRESH_TOKEN_DATOS",
        "activo": True,   # Conectado el 22-11-2026
        "particulas": False,
        "estilo_ilustracion": "bright colorful palette, fun and surprising, clear simple scenes",
        # Voz femenina española, naranja, lista "DATO 1 / DATO 2 / DATO 3" en pantalla
        "voz": "es-ES-ElviraNeural", "velocidad": "+10%", "tono": "+0Hz",
        "voces_reserva": ["en-US-EmmaMultilingualNeural", "en-US-AvaMultilingualNeural"],
        "acento": (255, 150, 0), "planos": (2.0, 3.0), "golpes": True, "destellos": True, "marcadores": "lista",
        "sufijo_titulo": " 🤯",
        "tiktok": False,
        "partes": 1,
        "serie": ("Este tema de curiosidades reales", "datos cada vez más sorprendentes sobre el mismo tema",
                  "remata con el dato más increíble de todos",
                  "Solo datos REALES y verificables (ciencia, historia, naturaleza, cuerpo humano…); no inventes "
                  "cifras: si dudas de un dato, no lo uses."),
        "etiqueta": "DATO REAL",
        "color_etiqueta": (240, 120, 0),
        "musica": "epica",
        "oscuro": False,
        "categoria": "27",
        "tema": "curiosidad real sorprendente",
        "ejemplos_gancho": "'Tu cuerpo brilla, pero no lo puedes ver', "
                           "'Hay más árboles en la Tierra que estrellas en la galaxia'",
        "ganchos_genericos": ["Esto parece mentira, pero es real.", "Seguro que no sabías esto.",
                              "La ciencia lo confirma."],
        "estilo_busquedas": "llamativos y coloridos (naturaleza, ciencia, cuerpo humano, espacio, animales)",
        "busquedas_genericas": ["colorful nature macro", "human eye closeup", "ocean animals", "galaxy stars",
                                "microscope cells", "ancient ruins aerial", "wild animals", "city timelapse"],
        "palabras_clave": ["NADIE", "NUNCA", "TODOS", "MILLONES", "MILES", "AÑOS", "REAL", "IMPOSIBLE", "MÁS",
                           "CUERPO", "PLANETA", "CEREBRO", "SEGUNDOS", "VECES"],
        "cierre": [("¿CUÁL NO SABÍAS?", True), ("COMÉNTALO", False), ("Y SÍGUEME PARA MÁS", False)],
        "hashtags_youtube": "#datoscuriosos #curiosidades #sabiasque #datos #shorts",
        "hashtags_tiktok": "#datoscuriosos #curiosidades #sabiasque #parati #fyp",
        "etiquetas": ["Shorts", "DatosCuriosos", "Curiosidades", "SabiasQue", "Datos"],
        "encargo_historias": """guiones para vídeos cortos de un canal de datos curiosos reales que parecen imposibles, con el formato "3 datos sobre [tema] que parecen mentira".

Reglas:
- Cada guion trata UN tema (el cuerpo humano, el pulpo, las pirámides, el sueño, la Luna…) y cuenta EXACTAMENTE 3 datos REALES y verificables sobre él, cada uno más sorprendente que el anterior. Empieza cada dato diciendo "Dato 1", "Dato 2" y "Dato 3" (con número; salen en pantalla). No inventes cifras: si dudas de un dato, no lo uses. Evita los mitos populares que circulan como ciertos pero son falsos o exagerados (el 10 % del cerebro, la Gran Muralla vista desde el espacio, el chorro de sangre del corazón…).
- La primera frase es el dato más chocante o una pregunta irresistible y termina con una pregunta al espectador.""",
    },
}

ID = os.environ.get("CANAL") or "curiomind"
if ID not in CANALES:
    raise SystemExit(f"Canal desconocido: {ID}. Opciones: {', '.join(CANALES)}")
ACTUAL = CANALES[ID]


def ruta(archivo):
    """Ruta de un archivo de estado (contador, historias…) del canal actual."""
    os.makedirs(ACTUAL["carpeta"], exist_ok=True)
    return os.path.join(ACTUAL["carpeta"], archivo)
