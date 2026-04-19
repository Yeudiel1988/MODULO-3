# Módulo 3 - Biblioteca personal con Python, MariaDB y SQLAlchemy

## Descripción del proyecto
Este proyecto adapta la aplicación de biblioteca personal del módulo anterior para trabajar con **MariaDB** como motor de base de datos y con **SQLAlchemy** como ORM. La aplicación funciona desde la consola y permite administrar libros usando un enfoque orientado a objetos.

## Funcionalidades
- Agregar nuevo libro
- Actualizar información de un libro
- Eliminar libro existente
- Ver listado de libros
- Buscar libros por título, autor o género
- Salir del programa correctamente

## Tecnologías utilizadas
- Python 3
- MariaDB
- SQLAlchemy
- PyMySQL
- python-dotenv

## Estructura del proyecto
- `app.py`: menú principal de la aplicación
- `database.py`: configuración de la conexión y sesión ORM
- `models.py`: modelo ORM de la tabla `libros`
- `requirements.txt`: dependencias del proyecto
- `.env.example`: ejemplo de configuración de conexión
- `create_database.sql`: comando para crear la base de datos
- `README.md`: documentación del proyecto
- `schema_reference.sql`: referencia manual de la tabla `libros`
- `.gitignore`: archivos que Git debe ignorar

## 1. Instalación de MariaDB

### Opción recomendada para Windows
1. Descarga el instalador de MariaDB Server desde la documentación oficial de MariaDB.
2. Ejecuta el instalador MSI.
3. Durante la instalación:
   - define la contraseña del usuario `root`
   - deja el puerto por defecto `3306`, salvo que necesites otro
   - finaliza la instalación y verifica que el servicio quede iniciado
4. Abre una terminal o símbolo del sistema y entra al cliente de MariaDB.

Ejemplo para entrar al cliente:

```bash
mariadb -u root -p
```

### Opción para Ubuntu/Debian
1. Sigue la guía oficial de MariaDB para agregar el repositorio adecuado para tu versión.
2. Instala el servidor.
3. Verifica que el servicio esté activo.
4. Ejecuta la configuración inicial de seguridad.

Comandos de referencia:

```bash
sudo apt update
sudo apt install mariadb-server
sudo systemctl start mariadb
sudo systemctl enable mariadb
sudo mariadb-secure-installation
```

> Nota: en Ubuntu/Debian, la documentación oficial recomienda usar el repositorio correcto para tu versión del sistema si deseas una versión específica de MariaDB.

## 2. Crear la base de datos
Una vez dentro de MariaDB, ejecuta:

```sql
CREATE DATABASE IF NOT EXISTS biblioteca_personal
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

También puedes usar el archivo `create_database.sql`.

## 3. Instalar dependencias de Python
En la carpeta del proyecto, ejecuta:

```bash
pip install -r requirements.txt
```

## 4. Configurar la conexión
Crea un archivo llamado `.env` usando como base el archivo `.env.example`.

Contenido de ejemplo:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_contrasena
DB_NAME=biblioteca_personal
```

Si lo prefieres, también puedes usar una cadena completa con la variable `DATABASE_URL`, por ejemplo:

```env
DATABASE_URL=mysql+pymysql://root:tu_contrasena@localhost:3306/biblioteca_personal
```

## 5. Crear las tablas
Tienes dos opciones:

### Opción A: creación automática con SQLAlchemy
No es necesario escribir el `CREATE TABLE` manualmente, porque **SQLAlchemy crea la tabla automáticamente** cuando ejecutas la aplicación por primera vez, siempre que la base de datos ya exista.

### Opción B: creación manual desde MariaDB
Si tu profesor quiere ver el comando manual, puedes ejecutar lo siguiente:

```sql
CREATE TABLE IF NOT EXISTS libros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(120) NOT NULL,
    genero VARCHAR(80) NOT NULL,
    estado_lectura ENUM('leido', 'no leido') NOT NULL DEFAULT 'no leido'
);
```

También dejé ese mismo comando en el archivo `schema_reference.sql`.

## 6. Ejecutar la aplicación
Usa este comando:

```bash
python app.py
```

## 7. Manejo de errores incluido
La aplicación incluye manejo de excepciones para casos como:
- error de conexión a MariaDB
- errores de integridad
- errores generales de SQLAlchemy

## 8. Ejemplo de uso
Al iniciar el programa, verás un menú con opciones para registrar, editar, eliminar, listar y buscar libros.

## 9. Observación
Si la conexión falla, revisa:
- que MariaDB esté encendido
- que el puerto sea correcto
- que el usuario y contraseña sean válidos
- que la base de datos ya haya sido creada
