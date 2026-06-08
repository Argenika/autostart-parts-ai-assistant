"""
Consultas al catálogo de piezas
Código genérico — la conexión real a la BD del cliente es propietaria
"""

from database.models import Part, Compatibility
from sqlalchemy.orm import Session
from database.models import get_session


def search_parts(part_type: str, truck_model: str, article: str = None) -> list:
    """
    Busca piezas en el catálogo por tipo y modelo de camión.
    Si se proporciona artículo, busca coincidencia exacta primero.
    """
    session: Session = get_session()

    try:
        query = session.query(Part).filter(Part.in_stock == True)

        if article:
            # Búsqueda exacta por artículo
            exact = query.filter(Part.article == article).all()
            if exact:
                return [p.to_dict() for p in exact]

        # Búsqueda por tipo de pieza y modelo
        if part_type:
            query = query.filter(Part.part_type.ilike(f"%{part_type}%"))
        if truck_model:
            query = query.filter(
                Part.compatible_models.ilike(f"%{truck_model}%"))

        results = query.limit(5).all()
        return [p.to_dict() for p in results]

    finally:
        session.close()


def get_compatible_parts(part_type: str, truck_model: str) -> list:
    """
    Busca piezas compatibles cuando no hay stock exacto.
    Usa la tabla de compatibilidades cruzadas entre modelos.
    """
    session: Session = get_session()

    try:
        # Busca modelos compatibles con el solicitado
        compatible_models = session.query(Compatibility).filter(
            Compatibility.source_model.ilike(f"%{truck_model}%")
        ).all()

        if not compatible_models:
            return []

        results = []
        for compat in compatible_models:
            parts = session.query(Part).filter(
                Part.part_type.ilike(f"%{part_type}%"),
                Part.compatible_models.ilike(f"%{compat.target_model}%"),
                Part.in_stock == True
            ).limit(2).all()
            results.extend([p.to_dict() for p in parts])

        return results[:5]

    finally:
        session.close()
