from sqlalchemy import or_, text
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError

from database import SessionLocal, engine, init_db
from models import Libro


def limpiar_texto(texto: str) -> str:
    """Limpia espacios sobrantes."""
    return texto.strip()


def pedir_estado_lectura(mensaje: str = "Estado de lectura (1. leido / 2. no leido): ") -> str:
    """Solicita y valida el estado de lectura."""
    while True:
        opcion = input(mensaje).strip()
        if opcion == "1":
            return "leido"
        if opcion == "2":
            return "no leido"
        print("Opción inválida. Escriba 1 para 'leido' o 2 para 'no leido'.")


def mostrar_libros(libros: list[Libro]) -> None:
    """Imprime una lista de libros en formato tabular."""
    if not libros:
        print("No hay libros para mostrar.")
        return

    print(f"{'ID':<5}{'TÍTULO':<30}{'AUTOR':<25}{'GÉNERO':<20}{'ESTADO'}")
    print("-" * 95)
    for libro in libros:
        print(
            f"{libro.id:<5}{libro.titulo[:28]:<30}{libro.autor[:23]:<25}"
            f"{libro.genero[:18]:<20}{libro.estado_lectura}"
        )


def agregar_libro() -> None:
    """Agrega un nuevo libro a la base de datos."""
    print("\n--- Agregar nuevo libro ---")
    titulo = limpiar_texto(input("Título: "))
    autor = limpiar_texto(input("Autor: "))
    genero = limpiar_texto(input("Género: "))
    estado_lectura = pedir_estado_lectura()

    if not titulo or not autor or not genero:
        print("Todos los campos son obligatorios.")
        return

    with SessionLocal() as session:
        try:
            libro = Libro(
                titulo=titulo,
                autor=autor,
                genero=genero,
                estado_lectura=estado_lectura,
            )
            session.add(libro)
            session.commit()
            print("Libro agregado correctamente.")
        except IntegrityError:
            session.rollback()
            print("No se pudo guardar el libro por un error de integridad.")
        except SQLAlchemyError as error:
            session.rollback()
            print(f"Ocurrió un error al guardar el libro: {error}")


def ver_libros() -> None:
    """Muestra todos los libros registrados."""
    print("\n--- Listado de libros ---")
    with SessionLocal() as session:
        try:
            libros = session.query(Libro).order_by(Libro.id).all()
            if not libros:
                print("No hay libros registrados.")
                return
            mostrar_libros(libros)
        except SQLAlchemyError as error:
            print(f"No fue posible consultar los libros: {error}")


def buscar_libros() -> None:
    """Busca libros por título, autor o género."""
    print("\n--- Buscar libros ---")
    criterio = limpiar_texto(input("Escriba título, autor o género a buscar: "))

    if not criterio:
        print("Debe escribir un criterio de búsqueda.")
        return

    patron = f"%{criterio}%"

    with SessionLocal() as session:
        try:
            resultados = (
                session.query(Libro)
                .filter(
                    or_(
                        Libro.titulo.like(patron),
                        Libro.autor.like(patron),
                        Libro.genero.like(patron),
                    )
                )
                .order_by(Libro.id)
                .all()
            )

            if not resultados:
                print("No se encontraron libros con ese criterio.")
                return

            print(f"\nSe encontraron {len(resultados)} resultado(s):")
            mostrar_libros(resultados)
        except SQLAlchemyError as error:
            print(f"No fue posible realizar la búsqueda: {error}")


def obtener_libro_por_id(libro_id: int) -> Libro | None:
    """Obtiene un libro por su ID."""
    with SessionLocal() as session:
        return session.get(Libro, libro_id)


def actualizar_libro() -> None:
    """Actualiza la información de un libro existente."""
    print("\n--- Actualizar libro ---")
    ver_libros()

    try:
        libro_id = int(input("\nIngrese el ID del libro a actualizar: ").strip())
    except ValueError:
        print("Debe ingresar un ID válido.")
        return

    with SessionLocal() as session:
        try:
            libro = session.get(Libro, libro_id)
            if not libro:
                print("No existe un libro con ese ID.")
                return

            print("Deje el campo vacío si no desea cambiarlo.")
            nuevo_titulo = limpiar_texto(input(f"Nuevo título [{libro.titulo}]: ")) or libro.titulo
            nuevo_autor = limpiar_texto(input(f"Nuevo autor [{libro.autor}]: ")) or libro.autor
            nuevo_genero = limpiar_texto(input(f"Nuevo género [{libro.genero}]: ")) or libro.genero

            cambiar_estado = limpiar_texto(
                input(f"¿Desea cambiar el estado de lectura actual ({libro.estado_lectura})? (s/n): ")
            ).lower()
            if cambiar_estado == "s":
                nuevo_estado = pedir_estado_lectura()
            else:
                nuevo_estado = libro.estado_lectura

            libro.titulo = nuevo_titulo
            libro.autor = nuevo_autor
            libro.genero = nuevo_genero
            libro.estado_lectura = nuevo_estado

            session.commit()
            print("Libro actualizado correctamente.")
        except IntegrityError:
            session.rollback()
            print("No se pudo actualizar el libro por un error de integridad.")
        except SQLAlchemyError as error:
            session.rollback()
            print(f"Ocurrió un error al actualizar el libro: {error}")


def eliminar_libro() -> None:
    """Elimina un libro existente."""
    print("\n--- Eliminar libro ---")
    ver_libros()

    try:
        libro_id = int(input("\nIngrese el ID del libro a eliminar: ").strip())
    except ValueError:
        print("Debe ingresar un ID válido.")
        return

    with SessionLocal() as session:
        try:
            libro = session.get(Libro, libro_id)
            if not libro:
                print("No existe un libro con ese ID.")
                return

            confirmacion = limpiar_texto(input(f"¿Seguro que desea eliminar '{libro.titulo}'? (s/n): ")).lower()
            if confirmacion != "s":
                print("Operación cancelada.")
                return

            session.delete(libro)
            session.commit()
            print("Libro eliminado correctamente.")
        except SQLAlchemyError as error:
            session.rollback()
            print(f"No fue posible eliminar el libro: {error}")


def mostrar_menu() -> None:
    """Muestra el menú principal."""
    print("\n===== BIBLIOTECA PERSONAL - MÓDULO 3 =====")
    print("1. Agregar nuevo libro")
    print("2. Actualizar información de un libro")
    print("3. Eliminar libro existente")
    print("4. Ver listado de libros")
    print("5. Buscar libros")
    print("6. Salir")


def preparar_aplicacion() -> bool:
    """Verifica la conexión y crea las tablas."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        init_db()
        return True
    except OperationalError as error:
        print("No fue posible conectarse a MariaDB.")
        print("Revise el host, puerto, usuario, contraseña y nombre de la base de datos.")
        print(f"Detalle técnico: {error}")
        return False
    except SQLAlchemyError as error:
        print(f"Ocurrió un error al preparar la base de datos: {error}")
        return False


def main() -> None:
    """Función principal del programa."""
    if not preparar_aplicacion():
        return

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            actualizar_libro()
        elif opcion == "3":
            eliminar_libro()
        elif opcion == "4":
            ver_libros()
        elif opcion == "5":
            buscar_libros()
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
