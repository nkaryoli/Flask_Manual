# Introducción a Flask — Rutas, Plantillas y Base de Datos

Práctica de introducción a Flask desarrollada para el módulo **0376 - Implantació d'Aplicacions Web**.

## Descripción

Mini aplicación web con Flask que cubre cuatro conceptos clave:

1. Cómo funciona una ruta HTTP en Flask
2. Cómo Flask devuelve una página HTML mediante plantillas Jinja
3. Cómo Flask devuelve datos en formato JSON
4. Cómo Flask se conecta a una base de datos MySQL/MariaDB con XAMPP

## Tecnologías utilizadas

- Python
- Flask
- Jinja2
- MySQL / MariaDB
- MySQL Workbench
- pymysql

## Estructura del proyecto

```
flask_manual/
│
├── app.py
│
└── templates/
    ├── base.html
    ├── home.html
    └── footer.html
```

## Requisitos previos

- Python 3 instalado
- MySQL WorkBench iniciado
- Base de datos `testddbb` creada con la tabla `users`

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/nkaryoli/Flask_Manual.git
cd Flask_Manual
```

2. Crea y activa un entorno virtual:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

3. Instala las dependencias:

```bash
pip install flask pymysql
```

## Configuración de la base de datos

Abre MySQL Workbench y ejecuta el siguiente SQL:

```sql
CREATE DATABASE testddbb;

USE testddbb;

CREATE TABLE usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL
);

INSERT INTO usuario (nombre, email) VALUES
('Ana', 'ana@example.com'),
('Pepe', 'pepe@example.com');
```

## Ejecutar la aplicación

Con MySQL iniciado y el entorno virtual activado:

```bash
flask run
```

La aplicación estará disponible en `http://127.0.0.1:5000`

## Rutas disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Página principal con formulario |
| GET | `/db` | Comprueba la conexión con la base de datos |
| GET | `/users` | Lista todos los usuarios en JSON |
| GET | `/users/<id>` | Devuelve un usuario concreto en JSON |
| POST | `/userss` | Crea un usuario nuevo desde el formulario |

## Ejemplo de respuesta JSON

`GET /usuarios`

```json
[
    { "id": 1, "nombre": "Ana", "email": "ana@example.com" },
    { "id": 2, "nombre": "Pepe", "email": "pepe@example.com" }
]
```

## Errores frecuentes

| Error | Causa | Solución |
|-------|-------|----------|
| `Can't connect to MySQL server` | MySQL no está iniciado | Iniciar MySQL |
| `Unknown database 'testddbb'` | La base de datos no existe | Ejecutar `CREATE DATABASE testddbb;` |
| `Table 'testddbb.usuario' doesn't exist` | La tabla no existe | Ejecutar el `CREATE TABLE` del apartado anterior |
| `TemplateNotFound: home.html` | Archivo no está en `templates/` | Verificar la estructura de carpetas |

## Conceptos clave aprendidos

- **Decorador `@app.route`** — asocia una URL con una función Python
- **`render_template`** — devuelve una página HTML desde la carpeta `templates`
- **`jsonify`** — devuelve datos en formato JSON
- **Jinja2** (`extends`, `block`, `include`) — sistema de plantillas reutilizables
- **Parámetros de ruta** (`<int:user_id>`) — captura valores dinámicos en la URL
- **Métodos HTTP** — GET para consultar, POST para crear
- **`request.form.get`** — lee datos enviados desde un formulario HTML
- **`connection.commit()`** — confirma cambios en la base de datos
- **Consultas parametrizadas con `%s`** — previenen inyecciones SQL