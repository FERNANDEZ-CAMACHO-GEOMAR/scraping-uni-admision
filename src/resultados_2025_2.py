# -*- coding: utf-8 -*-
"""
Este script realiza web scraping de los resultados generales del examen de
admisión 2025-2 de la Universidad Nacional de Ingeniería (UNI).
Utiliza Selenium para navegar la página web y extraer los datos, y Pandas
para almacenar los resultados en un archivo CSV.
"""

import time
import pandas as pd
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException

# --- CONFIGURACIÓN DEL DRIVER DE SELENIUM ---
# Opciones de Chrome para una navegación más discreta y estable.
chrome_options = Options()
chrome_options.add_argument("--start-maximized")  # Inicia el navegador maximizado.
# Evita que el navegador sea detectado como un bot.
chrome_options.add_argument("--disable-blink-features=AutomationControlled")

# Inicialización del driver de Chrome usando webdriver-manager.
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)


# --- EXTRACCIÓN DE DATOS ---
# URL de la página de resultados generales.
URL = "https://puntajes.admision.uni.edu.pe.deployedpe.com/resultado-general.html"
driver.get(URL)

# Espera explícita para asegurar que el contenido dinámico de la página cargue.
# Una mejor práctica sería usar esperas explícitas de Selenium (WebDriverWait).
time.sleep(3)

# Lista para almacenar los datos extraídos de la tabla.
data = []

print("Iniciando el proceso de scraping de resultados generales...")

while True:
    # Localiza todas las filas del cuerpo de la tabla de resultados.
    rows = driver.find_elements(By.CSS_SELECTOR, "#tbl_resultados_voca tbody tr")

    # Itera sobre cada fila para extraer la información de sus celdas.
    for row in rows:
        cols = row.find_elements(By.TAG_NAME, "td")
        # Se asegura de que la fila tenga el número esperado de columnas.
        if len(cols) == 5:
            nombre = cols[0].text.strip()
            modalidad = cols[1].text.strip()
            puntaje = cols[2].text.strip()
            especialidad = cols[3].text.strip()
            observacion = cols[4].text.strip()

            # Añade los datos extraídos a la lista como un diccionario.
            data.append({
                "Nombre": nombre,
                "Modalidad": modalidad,
                "Puntaje Final": puntaje,
                "Especialidad de ingreso": especialidad,
                "Observación": observacion
            })

    # Lógica para la paginación de la tabla.
    try:
        # Busca el botón "Siguiente".
        next_button = driver.find_element(By.ID, "tbl_resultados_voca_next")

        # Si el botón está deshabilitado, significa que hemos llegado a la última página.
        if "disabled" in next_button.get_attribute("class"):
            print("Se ha llegado a la última página.")
            break
        else:
            # Hace clic en el botón para pasar a la siguiente página.
            next_button.click()
            # Espera a que la nueva página cargue.
            time.sleep(2)
    except NoSuchElementException:
        # Si no se encuentra el botón, se asume que no hay más páginas.
        print("No se encontró el botón 'Siguiente'. Finalizando scraping.")
        break

print(f"Scraping finalizado. Se encontraron {len(data)} registros.")

# --- EXPORTACIÓN A CSV ---
if data:
    # Define la ruta de la carpeta de datos.
    data_folder = os.path.join(os.path.dirname(__file__), '..', 'data')
    # Crea la carpeta si no existe.
    os.makedirs(data_folder, exist_ok=True)

    # Define la ruta completa del archivo CSV.
    csv_path = os.path.join(data_folder, "resultados_2025_2.csv")

    # Crea un DataFrame de Pandas con los datos extraídos.
    df = pd.DataFrame(data)

    # Guarda el DataFrame en un archivo CSV.
    df.to_csv(csv_path, index=False, encoding='utf-8-sig')
    print(f"Los datos han sido guardados exitosamente en '{csv_path}'.")
else:
    print("No se extrajeron datos.")

# Cierra el navegador y finaliza la sesión de Selenium.
driver.quit()