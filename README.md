# AutoStart Parts AI Assistant

> Telegram bot con IA para búsqueda inteligente de piezas industriales (KAMAZ, MAZ, MADARA, Cummins).
> Desarrollado de forma remota como proyecto freelance para **ООО АВТОСТАРТ** (Rusia, 2026).
> Código propietario — este README documenta la arquitectura y funcionalidad del sistema.

---

## ¿Qué problema resuelve?

Una empresa distribuidora de piezas para camiones pesados (KAMAZ, MAZ, MADARA, Cummins) manejaba su catálogo de forma manual. Los clientes y mecánicos tenían que llamar por teléfono o conocer el código exacto de la pieza para hacer un pedido.

**Problemas reales:**

- Miles de referencias técnicas difíciles de memorizar
- Compatibilidades cruzadas entre modelos no siempre documentadas
- Clientes que describen la pieza con lenguaje informal, no con códigos
- Tiempo de respuesta lento dependiente de disponibilidad humana

**Solución:** Un Telegram bot disponible 24/7 que entiende lenguaje natural en ruso y responde con piezas disponibles, alternativas compatibles y disponibilidad en stock.

---

## ¿Cómo funciona?

```
Cliente en Telegram
        │
        ▼
  Escribe en lenguaje natural
  "нужен фильтр масла для КАМАЗа 740"
  ("necesito filtro de aceite para KAMAZ 740")
        │
        ▼
┌───────────────────────┐
│   Telegram Bot API    │  ← python-telegram-bot
└───────────────────────┘
        │
        ▼
┌───────────────────────┐
│  Procesamiento IA     │  ← OpenAI API
│  - Extrae intención   │     Entiende la consulta
│  - Identifica modelo  │     aunque esté mal escrita
│  - Detecta tipo pieza │     o use lenguaje informal
└───────────────────────┘
        │
        ▼
┌───────────────────────┐
│  Catálogo / Base de   │  ← Consulta al inventario
│  datos de piezas      │     de la empresa
└───────────────────────┘
        │
        ▼
┌───────────────────────┐
│  Motor de             │  ← Compatibilidades cruzadas
│  compatibilidad       │     entre modelos de camión
└───────────────────────┘
        │
        ▼
  Respuesta al cliente:
   Pieza encontrada + precio + stock
   Alternativas compatibles si no hay stock
   Pregunta de aclaración si la consulta es ambigua
```

---

## Funcionalidades principales

### Búsqueda por lenguaje natural

El cliente no necesita saber el código exacto. Puede escribir:

- _"фильтр для камаза"_ (filtro para kamaz)
- _"тормозные колодки МАЗ 5440"_ (pastillas de freno MAZ 5440)
- _"что подходит вместо 740.1012010?"_ (¿qué sustituye a 740.1012010?)

### Sugerencias de compatibilidad

Cuando una pieza no está en stock, el bot sugiere automáticamente referencias compatibles para otros modelos del mismo fabricante o equivalentes de otras marcas (MADARA, Cummins).

### Consulta de disponibilidad en tiempo real

Responde con disponibilidad actual, precio orientativo y tiempo estimado de entrega.

### Multiidioma

Responde en ruso (idioma principal de los clientes) con arquitectura preparada para ampliar a otros idiomas.

---

## Stack tecnológico

| Tecnología          | Uso                                           |
| ------------------- | --------------------------------------------- |
| Python 3.11         | Lenguaje principal                            |
| python-telegram-bot | Integración con Telegram Bot API              |
| OpenAI API          | Procesamiento de lenguaje natural e intención |
| MySQL               | Base de datos del catálogo de piezas          |
| SQLAlchemy          | ORM para consultas a la base de datos         |
| dotenv              | Gestión segura de credenciales                |
| Docker              | Contenedorización para despliegue             |

---

## Estructura del proyecto

```
autostart-parts-ai-assistant/
│
├── bot/
│   ├── main.py              # Entrada principal del bot
│   ├── handlers.py          # Manejadores de mensajes Telegram
│   └── keyboards.py         # Teclados interactivos Telegram
│
├── ai/
│   ├── interpreter.py       # Procesamiento de lenguaje natural con OpenAI
│   └── compatibility.py     # Motor de compatibilidad entre modelos
│
├── database/
│   ├── models.py            # Modelos SQLAlchemy
│   └── queries.py           # Consultas al catálogo de piezas
│
├── config/
│   └── settings.py          # Configuración general
│
├── config_example.env       # Plantilla de variables de entorno
├── requirements.txt         # Dependencias
├── Dockerfile               # Contenedor para despliegue
└── README.md
```

---

## Instalación (demo genérica)

```bash
# 1. Clona el repositorio
git clone https://github.com/Argenika/autostart-parts-ai-assistant
cd autostart-parts-ai-assistant

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Configura variables de entorno
cp config_example.env .env
# Edita .env con tus credenciales:
# TELEGRAM_TOKEN=tu_token_de_botfather
# OPENAI_API_KEY=tu_api_key
# DATABASE_URL=mysql+pymysql://user:pass@host/dbname

# 4. Ejecuta el bot
python bot/main.py
```

---

## Ejemplo de interacción real

```
 Cliente:
нужен фильтр масла для КАМАЗа, двигатель 740

 AutoStart Bot:
 Buscando filtros de aceite compatibles con motor KAMAZ 740...

 Encontrado:
• Filtro aceite 740.1012010-05 — En stock ✓
• Filtro aceite 740.1012010 (original) — En stock ✓

 Alternativas compatibles:
• Mann-Filter W 962/4 — compatible KAMAZ 740 — En stock ✓

 ¿Quieres que te prepare presupuesto?
```

---

## Contexto técnico relevante

Este proyecto aborda un problema de **gestión de catálogos técnicos complejos con referencias cruzadas**, un desafío presente también en sectores como:

- Aeronáutica y aerospace (gestión de componentes certificados)
- Industria ferroviaria
- Maquinaria industrial pesada

La arquitectura de búsqueda semántica sobre catálogos técnicos es directamente transferible a sistemas de inventario de componentes en proyectos de ingeniería de alta exigencia.

---

## Estado del proyecto

En uso por el cliente  
 Código propietario — desarrollado bajo acuerdo de confidencialidad  
 Este README documenta arquitectura y funcionalidad a efectos de portfolio

---

## Desarrollado por

**Angelina Lepeshko** — Full-Stack Developer · Valencia  
[github.com/Argenika](https://github.com/Argenika) · [LinkedIn](https://linkedin.com/in/angelina-lepeshko-b9a410329/) · [Portfolio](https://angelinalepeshko.netlify.app)
