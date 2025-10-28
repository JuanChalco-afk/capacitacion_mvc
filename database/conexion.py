import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "bd_instituto.db")

def obtener_conexion():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    # Si el archivo ya existe, no se hace nada
    if os.path.exists(DB_PATH):
        return  

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Crear tablas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cursos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT NOT NULL,
            horas INTEGER NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            fecha_nacimiento DATE NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inscripciones(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            curso_id INTEGER NOT NULL,
            estudiante_id INTEGER NOT NULL,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
        );
    """)

    # Insertar datos iniciales
    cursor.executescript("""
        INSERT INTO cursos (descripcion, horas) 
        VALUES ('Python de 0 a experto',40),
            ('JavaScript moderno',30),
            ('Desarrollo web con Django',50);

        INSERT INTO estudiantes (nombre, apellidos, fecha_nacimiento)
        VALUES ('Juan', 'Perez', '1990-05-15'),
            ('Alan', 'Brito', '2000-08-22'),
            ('Elsa', 'Capunta', '2004-12-28');

        INSERT INTO inscripciones (fecha, curso_id, estudiante_id)
        VALUES ('2025-09-01',1,1),
            ('2025-09-01',1,2),
            ('2025-09-02',2,3),
            ('2025-09-03',3,1),
            ('2025-09-04',3,2);
    """)

    conn.commit()
    conn.close()

# Solo crea la base si no existe
init_database()
