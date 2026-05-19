# ShieldGit

ShieldGit es una herramienta diseñada para escanear directorios en búsqueda de problemas comunes relacionados con la seguridad, como:

- Exposición de claves de API (por ejemplo, OpenAI/Gemini).
- Contraseñas o tokens expuestos.
- Uso de URLs inseguras (HTTP en lugar de HTTPS).

## Funcionalidades

1. **Escaneo de archivos**: Detecta archivos con patrones sensibles.
2. **Patrones incluidos**:
    - **Claves de API**: Expresiones similares a `sk-...` u otros formatos.
    - **Contraseñas**: Por ejemplo, `PASSWORD = '...'`.
    - **URLs inseguras**: `http://...`.
3. **Reporte en consola**:
    - Muestra resultados con un formato limpio y organizado usando la librería `rich`.
4. **Manejo de errores**:
    - Archivos con permisos restringidos o problemas de codificación se registran con un mensaje de error.

## Instalación

1. Clona este repositorio:
   ```bash
   git clone <url-del-repositorio>
   ```
2. Ve al directorio del proyecto:
   ```bash
   cd ShieldGit
   ```
3. Asegúrate de tener un entorno virtual y requerimientos instalados si es necesario.
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Activa el entorno virtual
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta el script desde la consola, proporcionando el directorio objetivo:
   ```bash
   python shieldgit.py <carpeta_a_escanear>
   ```
2. Ejemplo:
   ```bash
   python shieldgit.py test_code
   ```

## Pruebas incluidas

Se preparó un directorio de prueba llamado `test_code` que incluye:

- `env_test.env`: Archivo con una contraseña ficticia.
- `api_key.txt`: Archivo con una clave de API simulada.
- `urls.txt`: Archivo que contiene una URL insegura (`http://...`).
- `test_script.py`: Script Python simple como referencia.

> Nota: `api_key.txt` tiene permisos restringidos para verificar el manejo de errores.

## Contribuir
¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto, por favor crea un fork, realiza tus cambios, y envía un Pull Request.