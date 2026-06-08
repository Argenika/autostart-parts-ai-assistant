"""
Procesamiento de lenguaje natural con OpenAI API

El sistema prompt instruye al modelo para actuar como asistente técnico
especializado en piezas de camiones industriales.

El modelo recibe el mensaje del cliente y devuelve un JSON estructurado
con la intención extraída, que luego se usa para consultar la base de datos.
"""

import json
import openai
from config.settings import Settings

settings = Settings()
openai.api_key = settings.OPENAI_API_KEY

SYSTEM_PROMPT = """
Eres un asistente técnico especializado en piezas de camiones industriales.
Las marcas que manejamos son: KAMAZ, MAZ, MADARA, Cummins, PAO.

Tu tarea es analizar el mensaje del cliente y extraer la información clave.
Responde SIEMPRE con un JSON válido con este formato exacto:

{
  "part_type": "tipo de pieza en español (ej: filtro_aceite, frenos, embrague)",
  "truck_model": "modelo del camión si se menciona (ej: KAMAZ_740, MAZ_5440)",
  "article": "número de artículo si se menciona, sino null",
  "intent": "search | compatibility | availability",
  "language": "ru | es | en"
}

Si no puedes extraer la información necesaria, responde:
{"error": "query_unclear"}

No añadas texto fuera del JSON. Solo el JSON.
"""


async def interpret_query(user_text: str) -> dict | None:
    """
    Envía el mensaje del usuario a OpenAI y obtiene la intención estructurada.

    OpenAI actúa como intérprete semántico:
    - Entiende lenguaje informal y abreviaciones en ruso
    - Extrae el tipo de pieza aunque esté mal escrito
    - Identifica el modelo del camión del contexto
    - Devuelve JSON estructurado listo para consultar la BD
    """
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",  # Modelo ligero y económico para producción
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
            temperature=0,        # 0 = respuestas consistentes, sin creatividad
            max_tokens=150        # JSON corto, no necesitamos más
        )

        content = response.choices[0].message.content.strip()
        parsed = json.loads(content)

        if "error" in parsed:
            return None

        return parsed

    except (json.JSONDecodeError, openai.OpenAIError) as e:
        print(f"[interpreter] Error: {e}")
        return None
