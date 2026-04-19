CREATE TABLE IF NOT EXISTS libros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(120) NOT NULL,
    genero VARCHAR(80) NOT NULL,
    estado_lectura ENUM('leido', 'no leido') NOT NULL DEFAULT 'no leido'
);
