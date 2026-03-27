# Base de datos de razas - ThecanesCM
# Precio en RD$ salvo indicación contraria

BREEDS = {
    "pomerania": {
        "nombres": ["pomerania", "pomeranian", "pom"],
        "precio": "Desde RD$35,000",
        "escalar": False,
        "precio_msg": "🐾 *Pomerania*\n💰 Precio: Desde RD$35,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Pomerania — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (1.5 – 3.5 kg)\n"
            "😊 *Temperamento:* Juguetón, curioso, muy apegado a su dueño. Tiene carácter aunque sea pequeño.\n"
            "✂️ *Cuidados:* Cepillado frecuente (3x por semana mínimo), su pelaje es denso. Necesita socialización desde cachorro para no volverse ansioso.\n"
            "🏠 *Ideal para:* Apartamentos o casas, familias con niños mayores.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "yorkie": {
        "nombres": ["yorkie", "yorkshire", "yorkshire terrier"],
        "precio": "Desde RD$35,000",
        "escalar": False,
        "precio_msg": "🐾 *Yorkshire Terrier (Yorkie)*\n💰 Precio: Desde RD$35,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Yorkshire Terrier (Yorkie) — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (2 – 3.5 kg)\n"
            "😊 *Temperamento:* Valiente, afectuoso, un poco terco. Muy leal a su familia.\n"
            "✂️ *Cuidados:* Pelo largo requiere cepillado diario o corte regular. Poco pelo de muda, ideal si hay alergias.\n"
            "🏠 *Ideal para:* Apartamentos, personas que buscan compañía constante.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "shih_tzu": {
        "nombres": ["shih tzu", "shitzu", "shih-tzu", "shitsu"],
        "precio": "Macho desde RD$25,000 / Hembra desde RD$29,000",
        "escalar": False,
        "precio_msg": "🐾 *Shih Tzu*\n💰 Precio:\n• Macho: Desde RD$25,000\n• Hembra: Desde RD$29,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Shih Tzu — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (4 – 8 kg)\n"
            "😊 *Temperamento:* Tranquilo, cariñoso, muy sociable. Excelente con niños y adultos mayores.\n"
            "✂️ *Cuidados:* Pelaje largo necesita cepillado frecuente o corte cada 6-8 semanas. Ojo con el área de los ojos, propensa a irritación.\n"
            "🏠 *Ideal para:* Apartamentos, familias con niños, personas mayores.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "shihpoo": {
        "nombres": ["shihpoo", "shih poo", "shih-poo"],
        "precio": "Desde RD$19,000",
        "escalar": False,
        "precio_msg": "🐾 *Shihpoo*\n💰 Precio: Desde RD$19,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Shihpoo — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (3 – 6 kg)\n"
            "😊 *Temperamento:* Juguetón, inteligente y muy cariñoso. Mezcla lo mejor del Shih Tzu y el Poodle.\n"
            "✂️ *Cuidados:* Bajo nivel de muda. Cepillado 2-3 veces por semana. Corte cada 8 semanas.\n"
            "🏠 *Ideal para:* Apartamentos, personas con alergias leves.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "maltipoo": {
        "nombres": ["maltipoo", "malti poo", "malti-poo"],
        "precio": "Desde RD$19,000",
        "escalar": False,
        "precio_msg": "🐾 *Maltipoo*\n💰 Precio: Desde RD$19,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Maltipoo — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (2 – 5 kg)\n"
            "😊 *Temperamento:* Dulce, juguetón, muy adaptable. Le encanta el contacto humano.\n"
            "✂️ *Cuidados:* Poco o nada de muda. Cepillado frecuente para evitar nudos. Corte regular.\n"
            "🏠 *Ideal para:* Apartamentos, familias, personas con alergias.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "husky": {
        "nombres": ["husky", "husky siberiano", "siberian husky"],
        "precio": "Desde RD$18,000",
        "escalar": False,
        "precio_msg": "🐾 *Husky Siberiano*\n💰 Precio: Desde RD$18,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Husky Siberiano — Info general*\n\n"
            "📏 *Tamaño:* Mediano-Grande (20 – 27 kg)\n"
            "😊 *Temperamento:* Energético, independiente, sociable. Necesita actividad física diaria o se vuelve destructivo.\n"
            "✂️ *Cuidados:* Pelaje doble que muda mucho 2 veces al año. Cepillado frecuente. No le sienta bien el calor extremo — en RD necesita espacio fresco.\n"
            "🏠 *Ideal para:* Casas con patio, personas activas.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "bulldog_frances": {
        "nombres": ["bulldog frances", "bulldog francés", "french bulldog", "frenchie", "bulldog franc"],
        "precio": "Sin pedigree desde RD$35,000 / Con pedigree desde RD$50,000",
        "escalar": True,
        "precio_msg": (
            "🐾 *Bulldog Francés*\n\n"
            "El precio varía según la línea de sangre y si incluye pedigree.\n\n"
            "Para darte el precio exacto, dinos:\n"
            "1️⃣ ¿Buscas uno *con pedigree* o *sin pedigree*?\n"
            "2️⃣ ¿Tienes preferencia de color o características específicas?\n\n"
            "Un asesor te responde en breve con toda la info 🙌"
        ),
        "info": (
            "🐾 *Bulldog Francés — Info general*\n\n"
            "📏 *Tamaño:* Pequeño-Mediano (8 – 14 kg)\n"
            "😊 *Temperamento:* Tranquilo, juguetón, muy apegado a la familia. No necesita mucho ejercicio.\n"
            "✂️ *Cuidados:* Limpieza de pliegues de la cara (a diario idealmente). Sensible al calor — no dejarlo expuesto mucho tiempo en el sol de RD. Propenso a problemas respiratorios.\n"
            "🏠 *Ideal para:* Apartamentos, familias, personas que buscan perro tranquilo.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "bulldog_ingles": {
        "nombres": ["bulldog ingles", "bulldog inglés", "english bulldog", "bulldog ingl"],
        "precio": "Sin pedigree desde RD$35,000 / Con pedigree desde RD$50,000",
        "escalar": True,
        "precio_msg": (
            "🐾 *Bulldog Inglés*\n\n"
            "El precio varía según la línea de sangre y si incluye pedigree.\n\n"
            "Para darte el precio exacto, dinos:\n"
            "1️⃣ ¿Buscas uno *con pedigree* o *sin pedigree*?\n"
            "2️⃣ ¿Tienes preferencia de color o características específicas?\n\n"
            "Un asesor te responde en breve con toda la info 🙌"
        ),
        "info": (
            "🐾 *Bulldog Inglés — Info general*\n\n"
            "📏 *Tamaño:* Mediano (22 – 25 kg)\n"
            "😊 *Temperamento:* Leal, tranquilo, algo terco. Muy bueno con niños. Bajo nivel de energía.\n"
            "✂️ *Cuidados:* Limpieza de pliegues faciales diaria. Muy sensible al calor — necesita ambiente fresco. Propenso a problemas respiratorios y articulares.\n"
            "🏠 *Ideal para:* Apartamentos o casas, familias, personas mayores.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "rottweiler": {
        "nombres": ["rottweiler", "rott", "rotweiler"],
        "precio": "Desde RD$18,000",
        "escalar": False,
        "precio_msg": "🐾 *Rottweiler*\n💰 Precio: Desde RD$18,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Rottweiler — Info general*\n\n"
            "📏 *Tamaño:* Grande (35 – 60 kg)\n"
            "😊 *Temperamento:* Leal, protector, inteligente. Necesita entrenamiento firme desde cachorro.\n"
            "✂️ *Cuidados:* Pelaje corto, fácil mantenimiento. Necesita ejercicio diario. Socialización temprana es clave.\n"
            "🏠 *Ideal para:* Casas con patio, dueños con experiencia en perros grandes.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "chow_chow": {
        "nombres": ["chow chow", "chow-chow", "chow"],
        "precio": "Desde RD$18,000",
        "escalar": False,
        "precio_msg": "🐾 *Chow Chow*\n💰 Precio: Desde RD$18,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Chow Chow — Info general*\n\n"
            "📏 *Tamaño:* Mediano-Grande (20 – 32 kg)\n"
            "😊 *Temperamento:* Independiente, reservado, muy leal a su dueño principal. No es el más sociable con extraños.\n"
            "✂️ *Cuidados:* Pelaje abundante — cepillado frecuente. Sensible al calor. Necesita socialización temprana.\n"
            "🏠 *Ideal para:* Casas, personas que respetan su espacio e independencia.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "pekines": {
        "nombres": ["pekines", "pekines", "pekingese", "pekinés"],
        "precio": "Desde RD$20,000",
        "escalar": False,
        "precio_msg": "🐾 *Pekingese (Pekinés)*\n💰 Precio: Desde RD$20,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Pekinés — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (3 – 6 kg)\n"
            "😊 *Temperamento:* Digno, afectuoso con su familia, algo independiente. Carácter fuerte para su tamaño.\n"
            "✂️ *Cuidados:* Pelaje largo necesita cepillado regular. Limpieza de pliegues faciales. Sensible al calor.\n"
            "🏠 *Ideal para:* Apartamentos, personas mayores, ambiente tranquilo.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "cocker": {
        "nombres": ["cocker", "cocker spaniel", "coker"],
        "precio": "Desde RD$30,000",
        "escalar": False,
        "precio_msg": "🐾 *Cocker Spaniel*\n💰 Precio: Desde RD$30,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Cocker Spaniel — Info general*\n\n"
            "📏 *Tamaño:* Mediano (9 – 14 kg)\n"
            "😊 *Temperamento:* Alegre, cariñoso, muy sociable. Excelente con niños.\n"
            "✂️ *Cuidados:* Pelaje sedoso requiere cepillado frecuente y corte regular. Orejas largas propensas a infecciones — limpiarlas semanalmente.\n"
            "🏠 *Ideal para:* Familias, casas o apartamentos con espacio.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "pug": {
        "nombres": ["pug", "carlino"],
        "precio": "Desde RD$20,000",
        "escalar": False,
        "precio_msg": "🐾 *Pug*\n💰 Precio: Desde RD$20,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Pug — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (6 – 8 kg)\n"
            "😊 *Temperamento:* Juguetón, gracioso, muy sociable. Le encanta estar con la familia.\n"
            "✂️ *Cuidados:* Limpieza de pliegues de la cara a diario. Muy sensible al calor — requiere ambiente fresco en RD. Propenso a problemas respiratorios.\n"
            "🏠 *Ideal para:* Apartamentos, familias con niños.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "american_bully": {
        "nombres": ["american bully", "bully", "american bully xl"],
        "precio": "Desde RD$35,000",
        "escalar": False,
        "precio_msg": "🐾 *American Bully*\n💰 Precio: Desde RD$35,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *American Bully — Info general*\n\n"
            "📏 *Tamaño:* Mediano-Grande (30 – 60 kg según variedad)\n"
            "😊 *Temperamento:* Afectuoso, leal, excelente con niños. Contrario a su apariencia, es muy dócil con la familia.\n"
            "✂️ *Cuidados:* Pelaje corto, bajo mantenimiento. Necesita ejercicio moderado y socialización desde cachorro.\n"
            "🏠 *Ideal para:* Casas, familias que buscan perro de compañía y protección.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "chihuahua": {
        "nombres": ["chihuahua", "chihuahue", "chiwa", "chiwawa"],
        "precio": "Desde RD$14,000",
        "escalar": False,
        "precio_msg": "🐾 *Chihuahua*\n💰 Precio: Desde RD$14,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Chihuahua — Info general*\n\n"
            "📏 *Tamaño:* Muy pequeño (1 – 3 kg)\n"
            "😊 *Temperamento:* Valiente, vivaz, muy apegado a su dueño. Puede ser territorial si no se socializa bien.\n"
            "✂️ *Cuidados:* Versión pelo corto: mínimo. Versión pelo largo: cepillado semanal. Sensible al frío.\n"
            "🏠 *Ideal para:* Apartamentos, personas que buscan compañía constante.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "pastor_aleman": {
        "nombres": ["pastor aleman", "pastor alemán", "german shepherd", "pastor"],
        "precio": "Desde RD$17,000",
        "escalar": False,
        "precio_msg": "🐾 *Pastor Alemán*\n💰 Precio: Desde RD$17,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Pastor Alemán — Info general*\n\n"
            "📏 *Tamaño:* Grande (22 – 40 kg)\n"
            "😊 *Temperamento:* Inteligente, leal, protector. Uno de los perros más entrenables del mundo.\n"
            "✂️ *Cuidados:* Muda abundante — cepillado frecuente. Necesita ejercicio diario y estimulación mental.\n"
            "🏠 *Ideal para:* Casas con espacio, dueños activos, familias con experiencia.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "pastor_belga": {
        "nombres": ["pastor belga", "belgian malinois", "malinois", "mali"],
        "precio": "Desde RD$25,000",
        "escalar": False,
        "precio_msg": "🐾 *Pastor Belga (Malinois)*\n💰 Precio: Desde RD$25,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Pastor Belga — Info general*\n\n"
            "📏 *Tamaño:* Grande (20 – 30 kg)\n"
            "😊 *Temperamento:* Muy energético, inteligente, intenso. Necesita trabajo o actividad constante — no es perro de sofá.\n"
            "✂️ *Cuidados:* Pelaje mediano, cepillado semanal. Ejercicio diario intenso obligatorio.\n"
            "🏠 *Ideal para:* Dueños activos, con experiencia en perros, con espacio.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "maltes": {
        "nombres": ["maltes", "maltés", "bichon maltes", "bichon maltés", "bichon"],
        "precio": "Desde RD$35,000",
        "escalar": False,
        "precio_msg": "🐾 *Maltés / Bichon Maltés*\n💰 Precio: Desde RD$35,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Maltés — Info general*\n\n"
            "📏 *Tamaño:* Muy pequeño (2 – 4 kg)\n"
            "😊 *Temperamento:* Alegre, cariñoso, muy sociable. Le encanta ser el centro de atención.\n"
            "✂️ *Cuidados:* Pelo blanco largo que requiere cepillado diario o corte frecuente. Casi no muda.\n"
            "🏠 *Ideal para:* Apartamentos, familias, personas con alergias leves.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "doberman": {
        "nombres": ["doberman", "dobermann", "dóberman"],
        "precio": "Desde RD$18,000",
        "escalar": False,
        "precio_msg": "🐾 *Doberman*\n💰 Precio: Desde RD$18,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Doberman — Info general*\n\n"
            "📏 *Tamaño:* Grande (27 – 45 kg)\n"
            "😊 *Temperamento:* Inteligente, leal, protector. Con buena socialización es afectuoso con la familia.\n"
            "✂️ *Cuidados:* Pelaje corto, bajo mantenimiento. Necesita ejercicio diario y entrenamiento consistente.\n"
            "🏠 *Ideal para:* Casas, dueños con experiencia, personas activas.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "golden": {
        "nombres": ["golden retriever", "golden", "golden retriver"],
        "precio": "Desde RD$30,000",
        "escalar": False,
        "precio_msg": "🐾 *Golden Retriever*\n💰 Precio: Desde RD$30,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Golden Retriever — Info general*\n\n"
            "📏 *Tamaño:* Grande (25 – 35 kg)\n"
            "😊 *Temperamento:* Amigable, paciente, excelente con niños. Uno de los perros de familia más populares del mundo.\n"
            "✂️ *Cuidados:* Pelaje doble que muda bastante. Cepillado 3x por semana. Necesita ejercicio diario.\n"
            "🏠 *Ideal para:* Familias, casas con patio, personas activas.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "labrador": {
        "nombres": ["labrador", "labrador retriever", "lab", "labrador retriver"],
        "precio": "Desde RD$30,000",
        "escalar": False,
        "precio_msg": "🐾 *Labrador Retriever*\n💰 Precio: Desde RD$30,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Labrador Retriever — Info general*\n\n"
            "📏 *Tamaño:* Grande (25 – 36 kg)\n"
            "😊 *Temperamento:* Alegre, energético, muy entrenable. Excelente con niños y adultos mayores.\n"
            "✂️ *Cuidados:* Pelaje corto pero muda bastante. Necesita ejercicio diario — sin actividad puede volverse destructivo.\n"
            "🏠 *Ideal para:* Familias activas, casas con espacio.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "caniche": {
        "nombres": ["caniche", "poodle", "french poodle", "pudel", "poodle toy", "poodle miniatura"],
        "precio": "Desde $1,500 hasta $4,000 USD",
        "escalar": True,
        "precio_msg": (
            "🐾 *Caniche / Poodle*\n\n"
            "El precio varía según la variedad, color y línea de sangre.\n\n"
            "Para darte el precio exacto, dinos:\n"
            "1️⃣ ¿Buscas *Toy* (muy pequeño) o *Miniatura*?\n"
            "2️⃣ ¿Tienes preferencia de color?\n\n"
            "Un asesor te responde en breve con toda la info 🙌"
        ),
        "info": (
            "🐾 *Caniche / Poodle — Info general*\n\n"
            "📏 *Tamaño:* Toy (2-4 kg) / Miniatura (4-7 kg)\n"
            "😊 *Temperamento:* Muy inteligente, alegre, fácil de entrenar. Uno de los perros más listos.\n"
            "✂️ *Cuidados:* Pelo rizado que no muda pero crece rápido — corte profesional cada 6-8 semanas. Ideal para personas con alergias.\n"
            "🏠 *Ideal para:* Apartamentos, familias, personas con alergias.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "dachshund": {
        "nombres": ["dachshund", "salchicha", "teckel", "dackel", "dachshun"],
        "precio": "Desde RD$30,000",
        "escalar": False,
        "precio_msg": "🐾 *Dachshund (Salchicha)*\n💰 Precio: Desde RD$30,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Dachshund (Salchicha) — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (3 – 9 kg)\n"
            "😊 *Temperamento:* Curioso, valiente, algo terco. Muy leal a su familia.\n"
            "✂️ *Cuidados:* Según variedad (pelo corto, largo o duro). Evitar que salte mucho — su columna es frágil.\n"
            "🏠 *Ideal para:* Apartamentos, familias sin escaleras pronunciadas.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "pitbull": {
        "nombres": ["pitbull", "pit bull", "american pitbull", "american pit bull terrier", "pit"],
        "precio": "Desde RD$16,000",
        "escalar": False,
        "precio_msg": "🐾 *American Pitbull Terrier*\n💰 Precio: Desde RD$16,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *American Pitbull Terrier — Info general*\n\n"
            "📏 *Tamaño:* Mediano (14 – 30 kg)\n"
            "😊 *Temperamento:* Leal, enérgico, muy afectuoso con su familia. Con buena socialización es excelente con niños.\n"
            "✂️ *Cuidados:* Pelaje corto, bajo mantenimiento. Necesita ejercicio diario y entrenamiento consistente desde cachorro.\n"
            "🏠 *Ideal para:* Dueños activos con experiencia, casas con espacio.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "beagle": {
        "nombres": ["beagle"],
        "precio": "Desde RD$30,000",
        "escalar": False,
        "precio_msg": "🐾 *Beagle*\n💰 Precio: Desde RD$30,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Beagle — Info general*\n\n"
            "📏 *Tamaño:* Mediano (9 – 14 kg)\n"
            "😊 *Temperamento:* Curioso, alegre, sociable. Muy bueno con niños. Puede ser vocal (ladra y aúlla).\n"
            "✂️ *Cuidados:* Pelaje corto, fácil mantenimiento. Necesita ejercicio diario — tiene instinto de rastreo fuerte.\n"
            "🏠 *Ideal para:* Familias activas, casas con jardín.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "dogo": {
        "nombres": ["dogo", "dogo argentino", "dogo argentin"],
        "precio": "Desde RD$40,000",
        "escalar": False,
        "precio_msg": "🐾 *Dogo Argentino*\n💰 Precio: Desde RD$40,000\n\n¿Te interesa apartar uno? Escríbenos y un asesor te atiende de inmediato 🙌",
        "info": (
            "🐾 *Dogo Argentino — Info general*\n\n"
            "📏 *Tamaño:* Grande (35 – 45 kg)\n"
            "😊 *Temperamento:* Leal, protector, valiente. Muy apegado a su familia. Requiere dueño con experiencia.\n"
            "✂️ *Cuidados:* Pelaje corto blanco, bajo mantenimiento. Necesita ejercicio diario y socialización temprana.\n"
            "🏠 *Ideal para:* Casas con espacio, dueños experimentados.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
    "schnauzer": {
        "nombres": ["schnauzer", "schnauzer miniatura", "mini schnauzer", "schnauzer mini"],
        "precio": "Varía según factores",
        "escalar": True,
        "precio_msg": (
            "🐾 *Schnauzer Miniatura*\n\n"
            "El precio varía según la línea de sangre, color y características.\n\n"
            "Para darte el precio exacto, dinos:\n"
            "1️⃣ ¿Tienes preferencia de color (sal y pimienta, negro, blanco)?\n"
            "2️⃣ ¿Buscas con pedigree o sin pedigree?\n\n"
            "Un asesor te responde en breve 🙌"
        ),
        "info": (
            "🐾 *Schnauzer Miniatura — Info general*\n\n"
            "📏 *Tamaño:* Pequeño (5 – 8 kg)\n"
            "😊 *Temperamento:* Inteligente, alerta, valiente para su tamaño. Muy leal y fácil de entrenar.\n"
            "✂️ *Cuidados:* Pelaje duro que necesita corte profesional cada 6-8 semanas. Casi no muda.\n"
            "🏠 *Ideal para:* Apartamentos, familias, personas activas.\n\n"
            "¿Quieres saber el precio o tienes otra pregunta? 😊"
        ),
    },
}

# Mensaje de bienvenida
WELCOME_MSG = (
    "¡Hola! 👋 Bienvenido a *ThecanesCM* 🐾\n\n"
    "Soy tu asistente virtual. Puedo ayudarte con:\n\n"
    "🔍 *Precios* de nuestras razas disponibles\n"
    "📋 *Información* sobre características y cuidados de cualquier raza\n\n"
    "¿Sobre qué raza te gustaría saber? Escribe el nombre y te ayudo de inmediato 😊"
)

# Mensaje cuando no se encuentra la raza
NOT_FOUND_MSG = (
    "Hmm, no encontré información para esa raza en este momento 🤔\n\n"
    "Puede que no la tengamos disponible actualmente o que el nombre esté escrito diferente.\n\n"
    "¿Quieres que un asesor te ayude directamente? Escribe *asesor* y te conectamos 🙌"
)

# Mensaje para conectar con asesor
ADVISOR_MSG = (
    "Perfecto, en breve un asesor de *ThecanesCM* se pone en contacto contigo 🙌\n\n"
    "Horario de atención: Lunes a Sábado de 9am a 7pm 🕘"
)
