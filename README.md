# API de Parámetros de Consulta con FastAPI

Este proyecto es una API REST desarrollada con FastAPI que demuestra el uso de diferentes tipos de parámetros en las rutas, incluyendo parámetros de ruta y parámetros de consulta.

## Características

- Manejo de CORS para permitir peticiones desde cualquier origen
- Diferentes tipos de endpoints con varios tipos de parámetros
- Validación automática de tipos de datos
- Documentación automática con Swagger UI

## Requisitos

- Python 3.7+
- FastAPI
- Uvicorn

## Instalación

1. Crear un entorno virtual:
```bash
python -m venv .venv
```

2. Activar el entorno virtual:
- En Windows:
```powershell
.\.venv\Scripts\Activate
```

3. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

Para ejecutar la aplicación, usa el siguiente comando:

```bash
uvicorn app:app --reload
```

La API estará disponible en `http://localhost:8000`

## Documentación de Endpoints

### 1. Ruta Raíz
- **URL:** `/`
- **Método:** GET
- **Descripción:** Retorna un mensaje de bienvenida
- **Respuesta de ejemplo:**
```json
{
    "mensaje": "Bienvenido."
}
```

### 2. Consulta de Item
- **URL:** `/item/{item_id}`
- **Método:** GET
- **Parámetros:**
  - Path: `item_id` (integer)
  - Query: 
    - `q` (string, opcional)
    - `activo` (boolean, default: true)
- **Descripción:** Retorna información del item solicitado
- **Ejemplo de uso:** `/item/5?q=busqueda&activo=false`
- **Respuesta de ejemplo:**
```json
{
    "item_id": 5,
    "q": "busqueda",
    "activo": false
}
```

### 3. Saludo Personalizado
- **URL:** `/saludo/{nombre}`
- **Método:** GET
- **Parámetros:**
  - Path: `nombre` (string)
- **Descripción:** Retorna un saludo personalizado
- **Ejemplo de uso:** `/saludo/Juan`
- **Respuesta de ejemplo:**
```json
{
    "saludo": "¡Hola, Juan!"
}
```

### 4. Configuración
- **URL:** `/config`
- **Método:** GET
- **Parámetros Query:**
  - `modo` (string, default: "produccion")
  - `version` (float, default: 1.0)
- **Descripción:** Retorna la configuración según los parámetros proporcionados
- **Ejemplo de uso:** `/config?modo=desarrollo&version=2.0`
- **Respuesta de ejemplo:**
```json
{
    "modo": "desarrollo",
    "version": 2.0
}
```

## Documentación Automática

FastAPI proporciona documentación automática de la API en dos formatos:

- Swagger UI: Disponible en `http://localhost:8000/docs`
- ReDoc: Disponible en `http://localhost:8000/redoc`