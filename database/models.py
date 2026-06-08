"""
models.py — Modelos de base de datos
Estructura genérica — los datos reales son propietarios
"""

from sqlalchemy import Column, Integer, String, Boolean, Float, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from config.settings import Settings

Base = declarative_base()
settings = Settings()


class Part(Base):
    __tablename__ = "parts"

    id               = Column(Integer, primary_key=True)
    article          = Column(String(50), unique=True, nullable=False)
    name             = Column(String(200), nullable=False)
    part_type        = Column(String(100))           # filtro_aceite, frenos...
    brand            = Column(String(50))            # KAMAZ, MAZ, Cummins...
    compatible_models = Column(String(500))          # "KAMAZ_740 MAZ_5440..."
    price            = Column(Float)
    in_stock         = Column(Boolean, default=False)

    def to_dict(self):
        return {
            "article":          self.article,
            "name":             self.name,
            "part_type":        self.part_type,
            "brand":            self.brand,
            "compatible_models": self.compatible_models,
            "price":            self.price,
            "in_stock":         self.in_stock
        }


class Compatibility(Base):
    """Compatibilidades cruzadas entre modelos de camión"""
    __tablename__ = "compatibility"

    id           = Column(Integer, primary_key=True)
    source_model = Column(String(50))   # modelo que el cliente pide
    target_model = Column(String(50))   # modelo compatible alternativo
    notes        = Column(String(200))  # observaciones técnicas


engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def get_session():
    return SessionLocal()


def init_db():
    """Crea las tablas si no existen"""
    Base.metadata.create_all(engine)
