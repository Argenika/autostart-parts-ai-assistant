"""
settings.py — Configuración del proyecto
Las credenciales reales se cargan desde .env (nunca en el código)
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    TELEGRAM_TOKEN: str = os.getenv("TELEGRAM_TOKEN", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    DATABASE_URL:   str = os.getenv("DATABASE_URL", "mysql+pymysql://user:pass@localhost/autostart")

    def validate(self):
        missing = [k for k, v in vars(self).items() if not v]
        if missing:
            raise ValueError(f"Missing config: {missing}")
