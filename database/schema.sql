CREATE TABLE IF NOT EXISTS usuarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'cliente',
    activo BOOLEAN DEFAULT TRUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS canchas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    tipo VARCHAR(50) NOT NULL,
    precio_hora DECIMAL(10, 2) NOT NULL CHECK (precio_hora >= 0),
    activa BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE TABLE IF NOT EXISTS reservas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    usuario_id INT NOT NULL,
    cancha_id INT NOT NULL,
    fecha DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'confirmada', 'cancelada', 'vencida')),
    vence_en TIMESTAMP NOT NULL,
    precio DECIMAL(10,2) NOT NULL CHECK (precio >= 0),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activa_key TINYINT GENERATED ALWAYS AS (
        CASE WHEN estado IN ('pendiente', 'confirmada')
        THEN 1 ELSE NULL END 
    ) VIRTUAL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (cancha_id) REFERENCES canchas(id),
    UNIQUE KEY uq_reserva_activa
    (cancha_id, fecha, hora_inicio, activa_key)
);