# Web Scraper de Resultados de Admisión UNI 2025-2

Este proyecto contiene una serie de scripts en Python para extraer los resultados del examen de admisión 2025-2 de la Universidad Nacional de Ingeniería (UNI) desde su página web.

## Descripción del Proyecto

El proyecto utiliza Selenium y `webdriver-manager` para una navegación web automatizada y robusta, y Pandas para procesar y almacenar los datos extraídos en archivos CSV.

La estructura del proyecto está organizada para seguir buenas prácticas, separando el código fuente, los datos generados y los archivos de configuración.

### Estructura de Carpetas
```
/web-scraper-resultados-uni
├── data/                  # Carpeta donde se guardan los CSV generados
├── src/                   # Carpeta para el código fuente de Python
│   ├── __init__.py
│   ├── academica_humanidades.py
│   ├── fisica_química.py
│   ├── matematica.py
│   ├── resultados_2025_2.py
│   └── vocacional.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Prerrequisitos

- Python 3.x
- El navegador Google Chrome instalado.

## Instalación

1.  **Clona este repositorio:**
    ```bash
    git clone <URL-DEL-REPOSITORIO>
    cd web-scraper-resultados-uni
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instala las dependencias:**
    El proyecto usa `webdriver-manager` para descargar y gestionar automáticamente el driver de Chrome, por lo que no necesitas descargarlo manualmente.
    ```bash
    pip install -r requirements.txt
    ```

## Uso

Para ejecutar los scripts y extraer los datos, ejecuta el archivo de Python deseado desde la carpeta raíz del proyecto. Los scripts están ubicados en la carpeta `src`.

```bash
# Ejemplo para extraer los resultados generales
python src/resultados_2025_2.py

# Ejemplo para extraer los resultados de Matemática
python src/matematica.py
```

Cada script generará un archivo `.csv` con los datos extraídos dentro de la carpeta `data`.