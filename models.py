from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Libro(Base):
    """Modelo ORM para la tabla de libros."""

    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(150), nullable=False)
    autor: Mapped[str] = mapped_column(String(120), nullable=False)
    genero: Mapped[str] = mapped_column(String(80), nullable=False)
    estado_lectura: Mapped[str] = mapped_column(
        Enum("leido", "no leido", name="estado_lectura_enum"),
        nullable=False,
        default="no leido",
    )

    def __repr__(self) -> str:
        return (
            f"Libro(id={self.id}, titulo='{self.titulo}', autor='{self.autor}', "
            f"genero='{self.genero}', estado_lectura='{self.estado_lectura}')"
        )
