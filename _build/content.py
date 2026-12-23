"""All text for the generated pages. Edit here, then run: python3 _build/build.py"""

PHONE = "786-368-3883"

# Keep False until FDACS shows the termite/WDO category on license JB500877. Advertising a category
# the business isn't authorized for is a violation (s. 482.161(1)(h), F.S.). True brings back the
# WDO page, menu links, form choice, FAQ answer and policy wording.
WDO_LIVE = False

UI = {
    "en": {
        "home": "Home", "services": "Services", "about": "About", "faq": "FAQ", "menu": "Menu", "skip": "Skip to content", "motion_off": "Pause animation", "motion_on": "Play animation", "contact": "Contact",
        "call_now": f"Call Now: {PHONE}", "free_quote": "Get a Free Quote", "learn_more": "More about", "legal": "Policies", "updated": "Last updated",
        "signs": "Signs you need us", "tips": "How to help prevent them",
        "how_eyebrow": "How it works", "how_title": "Our 3-step approach",
        "steps": [
            ("Inspect", "We figure out exactly what you're dealing with, where it's coming from and how big the problem is."),
            ("Treat", "We target the problem areas inside and outside your home with the right treatment for your situation."),
            ("Follow up", "We check back on the problem and give you tips to help keep pests away."),
        ],
        "band": "<strong>Ready to get rid of them?</strong> Call or text us for a free estimate. Hablamos español.",
        "band_btn": f"Call {PHONE}",
        "other": "Other services",
        "areas": "Serving Broward, Miami-Dade and all of South Florida",
        "mb_call": "Call Now", "mb_quote": "Free Quote",
    },
    "es": {
        "home": "Inicio", "services": "Servicios", "about": "Nosotros", "faq": "Preguntas", "menu": "Menú", "skip": "Ir al contenido", "motion_off": "Pausar animación", "motion_on": "Reanudar animación", "contact": "Contacto",
        "call_now": f"Llame ya: {PHONE}", "free_quote": "Presupuesto gratis", "learn_more": "Más sobre", "legal": "Políticas", "updated": "Última actualización:",
        "signs": "Señales de que nos necesita", "tips": "Cómo prevenirlas",
        "how_eyebrow": "Cómo trabajamos", "how_title": "Nuestro método en 3 pasos",
        "steps": [
            ("Inspeccionamos", "Identificamos exactamente qué plaga tiene, de dónde viene y qué tan grande es el problema."),
            ("Tratamos", "Atacamos las áreas problemáticas dentro y fuera de su casa con el tratamiento adecuado para su situación."),
            ("Damos seguimiento", "Volvemos a revisar el problema y le damos consejos para ayudar a mantener las plagas lejos."),
        ],
        "band": "<strong>¿Listo para deshacerse de ellas?</strong> Llámenos o envíe un texto para un presupuesto gratis.",
        "band_btn": f"Llame al {PHONE}",
        "other": "Otros servicios",
        "areas": "Servimos Broward, Miami-Dade y todo el Sur de Florida",
        "mb_call": "Llamar ya", "mb_quote": "Presupuesto",
    },
}

# Order matches the service cards on the homepage (icons are reused from there).
SERVICES = [
    {
        "en": {
            "slug": "roaches-ants", "name": "Roaches & Ants",
            "h1": "Roach & Ant Control in Broward & Miami-Dade",
            "intro": "South Florida's heat and humidity make roaches and ants a year-round problem. We find where they're getting in and where they're nesting, then treat those places inside and out.",
            "signs": ["Roaches running when you turn on the lights",
                      "Droppings that look like pepper or coffee grounds in cabinets and drawers",
                      "Trails of ants along counters, baseboards or windows",
                      "Small piles of dirt or ant mounds along your foundation"],
            "tips": ["Wipe up crumbs and spills, and don't leave pet food out overnight",
                     "Store food in sealed containers",
                     "Fix leaky pipes and faucets, since roaches need water",
                     "Seal gaps around pipes, doors and windows"],
        },
        "es": {
            "slug": "cucarachas-y-hormigas", "name": "Cucarachas y hormigas",
            "h1": "Control de cucarachas y hormigas en Broward y Miami-Dade",
            "intro": "El calor y la humedad del Sur de Florida hacen que las cucarachas y las hormigas sean un problema todo el año. Encontramos por dónde entran y dónde anidan, y tratamos esos lugares dentro y fuera de la casa.",
            "signs": ["Cucarachas que corren cuando enciende la luz",
                      "Excremento parecido a pimienta o café molido en gabinetes y gavetas",
                      "Filas de hormigas en encimeras, zócalos o ventanas",
                      "Montoncitos de tierra u hormigueros junto a los cimientos"],
            "tips": ["Limpie migajas y derrames, y no deje comida de mascotas afuera de noche",
                     "Guarde los alimentos en envases bien cerrados",
                     "Repare tuberías y grifos que goteen, porque las cucarachas necesitan agua",
                     "Selle las aberturas alrededor de tuberías, puertas y ventanas"],
        },
    },
    {
        "en": {
            "slug": "rodent-control", "name": "Rodent Control",
            "h1": "Rodent Control in Broward & Miami-Dade",
            "intro": "Rats and mice chew wires, contaminate food and multiply fast. We inspect your home for entry points, trap and remove the rodents, and seal the openings we find to help keep them from coming back.",
            "signs": ["Droppings in cabinets, attics or garages",
                      "Scratching or running sounds in walls or ceilings at night",
                      "Chewed food packaging, wires or wood",
                      "Grease marks along walls where rodents travel"],
            "tips": ["Trim tree branches and palm fronds away from your roof",
                     "Keep garbage in bins with tight lids",
                     "Store pet food and birdseed in sealed containers",
                     "Close gaps around pipes, vents and garage doors"],
        },
        "es": {
            "slug": "control-de-roedores", "name": "Control de roedores",
            "h1": "Control de roedores en Broward y Miami-Dade",
            "intro": "Las ratas y los ratones muerden cables, contaminan los alimentos y se multiplican rápido. Inspeccionamos su casa en busca de puntos de entrada, atrapamos y retiramos los roedores, y sellamos las aberturas que encontramos para ayudar a que no regresen.",
            "signs": ["Excremento en gabinetes, áticos o garajes",
                      "Ruidos de arañazos o pasos en paredes o techos por la noche",
                      "Empaques de comida, cables o madera mordidos",
                      "Manchas de grasa en las paredes por donde pasan"],
            "tips": ["Pode las ramas y pencas de palma lejos del techo",
                     "Mantenga la basura en botes con tapa bien cerrada",
                     "Guarde la comida de mascotas y el alpiste en envases sellados",
                     "Cierre las aberturas alrededor de tuberías, rejillas y puertas de garaje"],
        },
    },
    {
        "en": {
            "slug": "mosquitoes", "name": "Mosquitoes",
            "h1": "Mosquito Control in Broward & Miami-Dade",
            "intro": "Mosquitoes breed in even small amounts of standing water, and in South Florida that means most of the year. We treat the shady, humid spots where they rest and help you get rid of breeding sites so you can enjoy your yard again.",
            "signs": ["Bites every time you step outside, especially at dawn and dusk",
                      "Mosquitoes resting in shrubs and shady corners",
                      "Standing water in planters, gutters or toys",
                      "Larvae (\"wigglers\") in birdbaths or buckets"],
            "tips": ["Dump standing water at least once a week: plant saucers, buckets, toys and tarps",
                     "Change birdbath and pet water often",
                     "Keep gutters clear so water drains",
                     "Repair torn window and door screens"],
        },
        "es": {
            "slug": "mosquitos", "name": "Mosquitos",
            "h1": "Control de mosquitos en Broward y Miami-Dade",
            "intro": "Los mosquitos se reproducen hasta en pequeñas cantidades de agua estancada, y en el Sur de Florida eso es casi todo el año. Tratamos los lugares húmedos y con sombra donde descansan y le ayudamos a eliminar los criaderos para que vuelva a disfrutar de su patio.",
            "signs": ["Picaduras cada vez que sale, sobre todo al amanecer y al atardecer",
                      "Mosquitos posados en arbustos y rincones con sombra",
                      "Agua estancada en macetas, canaletas o juguetes",
                      "Larvas en bebederos de pájaros o cubetas"],
            "tips": ["Vacíe el agua estancada al menos una vez por semana: platos de macetas, cubetas, juguetes y lonas",
                     "Cambie seguido el agua de los bebederos de pájaros y de las mascotas",
                     "Mantenga las canaletas limpias para que el agua corra",
                     "Repare los mosquiteros rotos de puertas y ventanas"],
        },
    },
    {
        "en": {
            "slug": "spiders", "name": "Spiders & Crawling Insects",
            "h1": "Spider & Crawling Insect Control in Broward & Miami-Dade",
            "intro": "Spiders, silverfish, earwigs and other crawlers sneak in through tiny gaps. We treat around the outside of your home to create a barrier, and inside where they hide, to help keep them out.",
            "signs": ["Webs in corners, eaves, garages and window frames",
                      "Silverfish in bathrooms, closets or stored boxes",
                      "Bugs gathering around doors and windows at night",
                      "Insects in damp areas like laundry rooms"],
            "tips": ["Knock down webs and vacuum corners regularly",
                     "Cut clutter and use plastic bins instead of cardboard boxes",
                     "Run a dehumidifier in damp rooms",
                     "Keep mulch and plants a little away from the walls of your home"],
        },
        "es": {
            "slug": "aranas", "name": "Arañas e insectos rastreros",
            "h1": "Control de arañas e insectos rastreros en Broward y Miami-Dade",
            "intro": "Las arañas, los pececillos de plata, las tijeretas y otros insectos rastreros se cuelan por aberturas muy pequeñas. Tratamos alrededor de su casa para crear una barrera, y por dentro donde se esconden, para ayudar a mantenerlos afuera.",
            "signs": ["Telarañas en rincones, aleros, garajes y marcos de ventanas",
                      "Pececillos de plata en baños, clósets o cajas guardadas",
                      "Insectos que se juntan alrededor de puertas y ventanas por la noche",
                      "Bichos en áreas húmedas como el cuarto de lavado"],
            "tips": ["Quite las telarañas y aspire los rincones con frecuencia",
                     "Reduzca el desorden y use cajas plásticas en vez de cartón",
                     "Use un deshumidificador en cuartos húmedos",
                     "Mantenga el mantillo y las plantas un poco alejados de las paredes"],
        },
    },
    {
        "en": {
            "slug": "bed-bugs", "name": "Bed Bugs",
            "h1": "Bed Bug Treatment in Broward & Miami-Dade",
            "intro": "Bed bugs hide in mattresses, furniture and cracks, and they spread easily. We inspect carefully to find where they're hiding and build a treatment plan, with follow-up visits to check on the results.",
            "signs": ["Itchy bites in lines or clusters, often on arms, legs or neck",
                      "Small rusty or dark spots on sheets and mattress seams",
                      "Tiny shed skins or eggs around the bed frame",
                      "A musty smell in heavy infestations"],
            "tips": ["Check hotel beds and luggage racks when you travel",
                     "Wash and dry travel clothes on high heat when you get home",
                     "Inspect used furniture before bringing it inside",
                     "Use mattress and box spring encasements"],
        },
        "es": {
            "slug": "chinches-de-cama", "name": "Chinches de cama",
            "h1": "Tratamiento de chinches de cama en Broward y Miami-Dade",
            "intro": "Las chinches se esconden en colchones, muebles y grietas, y se propagan con facilidad. Inspeccionamos con cuidado para encontrar dónde están y armamos un plan de tratamiento, con visitas de seguimiento para revisar los resultados.",
            "signs": ["Picaduras en línea o en grupos, a menudo en brazos, piernas o cuello",
                      "Manchitas oscuras o color óxido en sábanas y costuras del colchón",
                      "Pieles mudadas o huevecillos alrededor de la cama",
                      "Olor a humedad en infestaciones grandes"],
            "tips": ["Revise la cama y el portamaletas del hotel cuando viaje",
                     "Lave y seque la ropa del viaje a alta temperatura al llegar",
                     "Inspeccione los muebles usados antes de meterlos a la casa",
                     "Use fundas protectoras para colchón y base"],
        },
    },
    {
        "en": {
            "slug": "preventive-treatments", "name": "Preventive Treatments",
            "h1": "Preventive Pest Treatments in Broward & Miami-Dade",
            "intro": "The easiest pest problem is the one you never have. With regular visits for homes and businesses, we inspect and treat on a schedule that works for you, so problems can be caught early.",
            "signs_title": "Who it's for", "tips_title": "What a visit includes",
            "signs": ["Homeowners who want to stay ahead of seasonal pests",
                      "Families who've dealt with roaches, ants or rodents before",
                      "Rental properties and landlords between tenants",
                      "Restaurants, offices and other businesses"],
            "tips": ["Inspection inside and around your property",
                     "Exterior barrier treatment around the foundation",
                     "Treatment of problem areas inside as needed",
                     "Advice on anything we spot that could invite pests"],
        },
        "es": {
            "slug": "tratamientos-preventivos", "name": "Tratamientos preventivos",
            "h1": "Tratamientos preventivos contra plagas en Broward y Miami-Dade",
            "intro": "El problema de plagas más fácil es el que nunca llega. Con visitas regulares para casas y negocios, inspeccionamos y tratamos en un horario que le convenga, para poder detectar los problemas a tiempo.",
            "signs_title": "¿Para quién es?", "tips_title": "Qué incluye cada visita",
            "signs": ["Dueños de casa que quieren adelantarse a las plagas de cada temporada",
                      "Familias que ya han tenido problemas con cucarachas, hormigas o roedores",
                      "Propiedades de alquiler y arrendadores entre inquilinos",
                      "Restaurantes, oficinas y otros negocios"],
            "tips": ["Inspección dentro y alrededor de su propiedad",
                     "Tratamiento de barrera exterior alrededor de los cimientos",
                     "Tratamiento de las áreas problemáticas por dentro cuando haga falta",
                     "Consejos sobre cualquier cosa que veamos que pueda atraer plagas"],
        },
    },
]

SHORT = {'en': ['Indoor and outdoor treatments aimed at roaches, ants, and the colonies behind them.', 'Inspection, trapping, and sealing entry points to help keep rats and mice out.', 'Yard treatments to cut down on mosquitoes, plus help finding where they breed.', 'Perimeter barriers for spiders, silverfish, earwigs, and other uninvited guests.', 'A thorough inspection, then a treatment plan built around what we find.', 'Regular visits for homes and businesses to help keep pests away, on a schedule that works for you.'], 'es': ['Tratamientos dentro y fuera de la casa contra cucarachas, hormigas y las colonias que las originan.', 'Inspección, trampas y sellado de entradas para ayudar a mantener afuera las ratas y los ratones.', 'Tratamientos en el patio para reducir los mosquitos, y ayuda para encontrar dónde se crían.', 'Barreras alrededor de la casa contra arañas, pececillos de plata, tijeretas y otros visitantes no deseados.', 'Una inspección a fondo y un plan de tratamiento según lo que encontremos.', 'Visitas regulares para casas y negocios que ayudan a mantener las plagas lejos, con un horario que le convenga.']}


PAGES = {
    "services": {
        "en": {"path": "/services/", "title": "Pest Control Services in Broward & Miami-Dade | 110 Pest Control",
               "desc": "Roach, ant, rodent, mosquito, spider and bed bug control, preventive treatments, WDO inspections and building service across South Florida. Free estimates.",
               "h1": "What we take care of", "lead": "Whatever is bugging you, we'll inspect, treat, and follow up."},
        "es": {"path": "/es/servicios/", "title": "Servicios de control de plagas en Broward y Miami-Dade | 110 Pest Control",
               "desc": "Control de cucarachas, hormigas, roedores, mosquitos, arañas y chinches, tratamientos preventivos, inspecciones WDO y servicio para edificios en el Sur de Florida.",
               "h1": "De qué nos encargamos", "lead": "Sea cual sea la plaga, inspeccionamos, tratamos y damos seguimiento."},
    },
    "wdo": {
        "en": {"path": "/services/wdo-inspections/", "nav": "WDO inspections",
               "title": "WDO & Termite Inspections in Broward & Miami-Dade | 110 Pest Control",
               "desc": "Licensed WDO (termite) inspections for home sales in Broward, Miami-Dade and South Florida, reported on the official Florida form. Call 786-368-3883.",
               "h1": "WDO inspections for home sales",
               "lead": "Buying, selling or refinancing? We check the home for termites and other wood-destroying organisms and put what we find on Florida's official report.",
               "short": "WDO inspections", "cta": "Request a WDO inspection", "band": "<strong>Closing soon?</strong> Call or text us the address and your closing date.",
               "blocks": [
                   ("Who usually asks for one", ["Buyers, before they commit to a home", "Lenders, as part of the loan", "Sellers who want no surprises at closing", "Realtors, title companies and real estate attorneys"]),
                   ("What we look for", ["Subterranean and drywood termites", "Powderpost and old house borer beetles", "Wood-decaying fungus", "Visible damage and signs of past treatment"]),
               ],
               "aside_t": "We inspect. We don't sell termite treatment.",
               "aside": "If we find something, it goes on the report and you decide which company treats it. We don't earn anything from what gets treated.",
               "order_t": "What to send us", "order": ["The property address", "Your closing date, if there is one", "Who can let us in, and when", "Who should receive the report"],
               "note": "A WDO inspection covers the parts of the home that are visible and accessible that day. It isn't a guarantee against hidden or future damage."},
        "es": {"path": "/es/servicios/inspecciones-wdo/", "nav": "Inspecciones WDO",
               "title": "Inspecciones WDO y de termitas en Broward y Miami-Dade | 110 Pest Control",
               "desc": "Inspecciones WDO (termitas) con licencia para la compra y venta de casas en Broward, Miami-Dade y el Sur de Florida, en el formulario oficial de Florida.",
               "h1": "Inspecciones WDO para compra y venta",
               "lead": "¿Va a comprar, vender o refinanciar? Revisamos la casa en busca de termitas y otros organismos que destruyen la madera, y anotamos lo que encontramos en el informe oficial de Florida.",
               "short": "inspecciones WDO", "cta": "Pedir una inspección WDO", "band": "<strong>¿Cierra pronto?</strong> Llámenos o envíe un texto con la dirección y la fecha de cierre.",
               "blocks": [
                   ("Quién suele pedirla", ["Compradores, antes de comprometerse con una casa", "Bancos y prestamistas, como parte del préstamo", "Vendedores que no quieren sorpresas en el cierre", "Agentes, compañías de título y abogados de bienes raíces"]),
                   ("Qué buscamos", ["Termitas subterráneas y de madera seca", "Escarabajos que perforan la madera", "Hongos que pudren la madera", "Daños visibles y señales de tratamientos anteriores"]),
               ],
               "aside_t": "Inspeccionamos. No vendemos tratamiento de termitas.",
               "aside": "Si encontramos algo, queda en el informe y usted decide qué compañía lo trata. No ganamos nada con lo que se trate.",
               "order_t": "Qué nos debe enviar", "order": ["La dirección de la propiedad", "La fecha de cierre, si ya la tiene", "Quién nos puede abrir y cuándo", "Quién debe recibir el informe"],
               "note": "Una inspección WDO cubre las partes de la casa que están visibles y accesibles ese día. No es una garantía contra daños ocultos o futuros."},
    },
    "commercial": {
        "en": {"path": "/commercial/", "nav": "Property managers",
               "title": "Pest Control for Apartments, Condos & HOAs in South Florida | 110 Pest Control",
               "desc": "Pest control for apartment buildings, condos, HOAs, restaurants and offices in Broward and Miami-Dade. Licensed, insured and bilingual. Request a property quote.",
               "h1": "Pest control for the whole building",
               "lead": "Apartments, condos, HOAs, restaurants and offices. You deal directly with the family that runs the company, and your residents can talk to us in English or Spanish.",
               "short": "building service", "cta": "Request a property quote", "band": "<strong>Tell us about the property.</strong> Call or text and we'll set up a time to see it.",
               "blocks": [
                   ("Where we work", ["Apartment and condo units", "Hallways, trash rooms, laundry and other common areas", "Building exteriors and entry points", "Restaurants, offices and other businesses"]),
                   ("When to call us", ["Residents keep reporting roaches or ants", "A unit is turning over between tenants", "Bed bugs or rodents have shown up in one unit", "You want regular visits instead of emergencies"]),
               ],
               "aside_t": "One unit's problem is the building's problem.",
               "aside": "Roaches, rodents and bed bugs move through walls, pipes and hallways. Treating one door at a time rarely ends it, so we look at the units around it too.",
               "order_t": "What to send us for a quote", "order": ["How many units or square feet", "The city and property type", "What residents or staff are seeing", "How often you'd like service"],
               "note": "Need our license or proof of insurance for your file? Ask and we'll send it."},
        "es": {"path": "/es/comercial/", "nav": "Edificios y negocios",
               "title": "Control de plagas para apartamentos, condominios y HOA | 110 Pest Control",
               "desc": "Control de plagas para edificios de apartamentos, condominios, HOA, restaurantes y oficinas en Broward y Miami-Dade. Con licencia, seguro y servicio en español.",
               "h1": "Control de plagas para todo el edificio",
               "lead": "Apartamentos, condominios, HOA, restaurantes y oficinas. Usted trata directamente con la familia que dirige la compañía, y sus residentes pueden hablar con nosotros en español o en inglés.",
               "short": "servicio para edificios", "cta": "Pedir presupuesto para una propiedad", "band": "<strong>Cuéntenos de la propiedad.</strong> Llame o envíe un texto y buscamos una hora para verla.",
               "blocks": [
                   ("Dónde trabajamos", ["Unidades de apartamentos y condominios", "Pasillos, cuartos de basura, lavandería y otras áreas comunes", "Exteriores del edificio y puntos de entrada", "Restaurantes, oficinas y otros negocios"]),
                   ("Cuándo llamarnos", ["Los residentes siguen reportando cucarachas u hormigas", "Una unidad queda vacía entre inquilinos", "Aparecieron chinches o roedores en una unidad", "Prefiere visitas regulares en vez de emergencias"]),
               ],
               "aside_t": "El problema de una unidad es el problema del edificio.",
               "aside": "Las cucarachas, los roedores y las chinches se mueven por paredes, tuberías y pasillos. Tratar una sola puerta casi nunca lo resuelve, por eso también revisamos las unidades vecinas.",
               "order_t": "Qué enviarnos para el presupuesto", "order": ["Cuántas unidades o pies cuadrados", "La ciudad y el tipo de propiedad", "Lo que ven los residentes o el personal", "Con qué frecuencia quiere el servicio"],
               "note": "¿Necesita nuestra licencia o prueba de seguro para su archivo? Pídala y se la enviamos."},
    },
    "contact": {
        "en": {"path": "/contact/", "title": "Contact Us for a Free Quote | 110 Pest Control Services",
               "desc": "Call or text 786-368-3883 or send us a message for a free pest control estimate in Broward, Miami-Dade and South Florida.",
               "h1": "Get your free quote", "lead": "Call or text for the fastest answer, or tell us what's going on and we'll get back to you."},
        "es": {"path": "/es/contacto/", "title": "Contáctenos para un presupuesto gratis | 110 Pest Control Services",
               "desc": "Llame o envíe un texto al 786-368-3883, o escríbanos para un presupuesto gratis de control de plagas en Broward, Miami-Dade y el Sur de Florida.",
               "h1": "Pida su presupuesto gratis", "lead": "Llame o envíe un texto para una respuesta más rápida, o cuéntenos qué pasa y le respondemos."},
    },
    "thanks": {
        "en": {"path": "/thanks/", "title": "We got your request | 110 Pest Control Services", "desc": "Thanks for your request.",
               "h1": "Got it. We'll be in touch.", "lead": "Your request is on its way to us. If it can't wait, call or text and you'll get a person."},
        "es": {"path": "/es/gracias/", "title": "Recibimos su solicitud | 110 Pest Control Services", "desc": "Gracias por su solicitud.",
               "h1": "Listo. Nos pondremos en contacto.", "lead": "Su solicitud ya va en camino. Si no puede esperar, llame o envíe un texto y le atiende una persona."},
    },
}

HOME = {
    "en": {
        "title": "110 Pest Control Services | Licensed & Insured Pest Control in South Florida",
        "desc": "Family-owned, licensed and insured pest control in Broward and Miami-Dade, serving all of South Florida. Hablamos español. Call 786-368-3883 for a free quote.",
        "eyebrow": "Serving South Florida",
        "h1": 'Most companies give 100%. <span>We give you 110%.</span>',
        "lead": "Pest control for homes and businesses, from the family that treats your home like their own.",
        "trust": ["Licensed &amp; insured, FL #JB500877", "Family owned", "Free estimates", "Hablamos español"],
        "scene": "3D model of a South Florida home with palm trees, two technicians spraying the bushes, ants walking to the front door and a ladybug flying above the roof",
        "svc_h": "What we take care of", "svc_all": "See all services",
        "doors_h": "Running a building, or closing on a home?",
        "about_h": "Why “110”?", "about_p": "Giving 100% isn't enough. That extra 10% is in the details:",
        "about_list": ["Showing up when we say we will", "Explaining what we're doing and why", "Treating your home like it's our own", "Checking back after the treatment"],
        "about_team": "110 Pest Control Services is a husband-and-wife team. When you call, you talk to us, and we're the ones who show up at your door. We're licensed by the State of Florida and insured.",
        "bug_h": "Why a ladybug?", "bug_p": "Ladybugs are natural pest controllers. They eat aphids, mites and other bugs that damage plants, which is why gardeners and farmers welcome them. Our ladybug isn't a pest, she's our mascot.",
        "area_h": "Serving all of South Florida", "area_p": "Based in Broward and Miami-Dade, with service from Palm Beach to Key Largo.",
        "areas": ["Broward County", "Miami-Dade County", "Palm Beach County", "Upper Keys"],
        "faq_h": "Questions we get a lot",
    },
    "es": {
        "title": "110 Pest Control Services | Control de Plagas con Licencia y Seguro en el Sur de Florida",
        "desc": "Control de plagas familiar, con licencia y seguro, en Broward y Miami-Dade, con servicio en todo el Sur de Florida. Llame al 786-368-3883 para un presupuesto gratis.",
        "eyebrow": "Servimos el Sur de Florida",
        "h1": 'La mayoría da el 100%. <span>Nosotros le damos el 110%.</span>',
        "lead": "Control de plagas para casas y negocios, de una familia que trata su casa como si fuera la propia.",
        "trust": ["Con licencia y seguro, FL #JB500877", "Negocio familiar", "Presupuestos gratis", "Español e inglés"],
        "scene": "Modelo 3D de una casa del Sur de Florida con palmeras, dos técnicos fumigando los arbustos, hormigas camino a la puerta y una mariquita volando sobre el techo",
        "svc_h": "De qué nos encargamos", "svc_all": "Ver todos los servicios",
        "doors_h": "¿Administra un edificio o está por cerrar una casa?",
        "about_h": "¿Por qué “110”?", "about_p": "Dar el 100% no es suficiente. Ese 10% extra está en los detalles:",
        "about_list": ["Llegar cuando decimos que vamos a llegar", "Explicarle qué hacemos y por qué", "Cuidar su casa como si fuera la nuestra", "Volver a revisar después del tratamiento"],
        "about_team": "110 Pest Control Services es un equipo de esposo y esposa. Cuando llama, habla con nosotros, y somos nosotros quienes llegamos a su puerta. Tenemos licencia del Estado de la Florida y estamos asegurados.",
        "bug_h": "¿Por qué una mariquita?", "bug_p": "Las mariquitas controlan plagas de forma natural. Se comen los áfidos, los ácaros y otros insectos que dañan las plantas, por eso los jardineros y agricultores las reciben con gusto. Nuestra mariquita no es una plaga, es nuestra mascota.",
        "area_h": "Servimos todo el Sur de Florida", "area_p": "Con base en Broward y Miami-Dade, y servicio desde Palm Beach hasta Key Largo.",
        "areas": ["Condado de Broward", "Condado de Miami-Dade", "Condado de Palm Beach", "Upper Keys"],
        "faq_h": "Preguntas frecuentes",
    },
}

# id, link target (service index or page key), quote-form key, then name / where / line per language

FAQ = {
    "en": [
        ("How much does it cost?", "It depends on the pest, the size of the place and how far it has spread. Estimates are free, so call, text or send the form and we'll give you a price before any work starts."),
        ("Do I have to sign up for regular visits?", "No. We do one-time treatments, and regular preventive visits if you'd like ongoing help keeping pests away."),
        ("I have kids or pets. What should I tell you?", "Tell us before we start, including fish tanks and birds. We'll explain what we're using, where, and how long to stay out of the treated areas. You can also ask for the product name, its active ingredient and the safety information from its label."),
        ("Do you treat termites?", "We do WDO inspections, which cover termites, and report what we find. We don't do termite treatments."),
        ("What areas do you cover?", "Mostly Broward and Miami-Dade, and we go from Palm Beach down to Key Largo."),
        ("When can I reach you?", "Our regular hours are 7 AM to 8 PM. If you need an early morning, evening or weekend visit, ask and we'll work it out."),
        ("¿Hablan español?", "Sí. Puede llamar, enviar un texto o escribir por WhatsApp en español."),
    ],
    "es": [
        ("¿Cuánto cuesta?", "Depende de la plaga, del tamaño del lugar y de cuánto se haya extendido. El presupuesto es gratis: llame, envíe un texto o llene el formulario y le damos un precio antes de empezar."),
        ("¿Tengo que contratar visitas regulares?", "No. Hacemos tratamientos de una sola vez, y visitas preventivas regulares si quiere ayuda continua para mantener las plagas lejos."),
        ("Tengo niños o mascotas. ¿Qué les digo?", "Avísenos antes de empezar, también si tiene peceras o pájaros. Le explicamos qué usamos, dónde y cuánto tiempo hay que mantenerse fuera de las áreas tratadas. También puede pedir el nombre del producto, su ingrediente activo y la información de seguridad de la etiqueta."),
        ("¿Tratan termitas?", "Hacemos inspecciones WDO, que incluyen termitas, e informamos lo que encontramos. No hacemos tratamientos de termitas."),
        ("¿Qué zonas cubren?", "Sobre todo Broward y Miami-Dade, y vamos desde Palm Beach hasta Key Largo."),
        ("¿En qué horario atienden?", "Nuestro horario regular es de 7 AM a 8 PM. Si necesita una visita temprano, de noche o en fin de semana, pregunte y buscamos la manera."),
        ("Do you speak English?", "Yes. Call, text or message us on WhatsApp in English or Spanish."),
    ],
}

# quote-form choices: key used in links (?pest=key), then label per language
CHOICES = [("roaches", "Roaches / Ants", "Cucarachas / Hormigas"), ("rodents", "Rodents", "Roedores"), ("mosquitoes", "Mosquitoes", "Mosquitos"),
           ("spiders", "Spiders / Other insects", "Arañas / Otros insectos"), ("bedbugs", "Bed bugs", "Chinches de cama"),
           ("preventive", "Preventive treatments", "Tratamientos preventivos"), ("wdo", "WDO inspection (home sale)", "Inspección WDO (compra o venta)"),
           ("commercial", "Building or business", "Edificio o negocio"), ("unsure", "Not sure", "No estoy seguro")]
SERVICE_KEYS = ["roaches", "rodents", "mosquitoes", "spiders", "bedbugs", "preventive"]

if not WDO_LIVE:
    PAGES.pop("wdo")
    CHOICES = [c for c in CHOICES if c[0] != "wdo"]
    PAGES["services"]["en"]["desc"] = "Roach, ant, rodent, mosquito, spider and bed bug control, preventive treatments and building service across South Florida. Free estimates."
    PAGES["services"]["es"]["desc"] = "Control de cucarachas, hormigas, roedores, mosquitos, arañas y chinches, tratamientos preventivos y servicio para edificios en el Sur de Florida."
    HOME["en"]["doors_h"], HOME["es"]["doors_h"] = "Running a building or a business?", "¿Administra un edificio o un negocio?"
    FAQ["en"] = [(q, "No. We don't offer termite treatments or termite inspections.") if "termites" in q else (q, a) for q, a in FAQ["en"]]
    FAQ["es"] = [(q, "No. No ofrecemos tratamientos ni inspecciones de termitas.") if "termitas" in q else (q, a) for q, a in FAQ["es"]]
