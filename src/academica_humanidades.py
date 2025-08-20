# -*- coding: utf-8 -*-
"""
Este script realiza web scraping de los resultados de la prueba de Aptitud
Académica y Humanidades (Día 1) del examen de admisión 2025-2 de la UNI.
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
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)


# --- EXTRACCIÓN DE DATOS ---
URL = "https://puntajes.admision.uni.edu.pe.deployedpe.com/dia1.html"
driver.get(URL)

time.sleep(3)

data = []

print("Iniciando el proceso de scraping de la prueba de Aptitud Académica y Humanidades...")

while True:
    rows = driver.find_elements(By.CSS_SELECTOR, "#tbl_resultados_voca tbody tr")

    for row in rows:
        cols = row.find_elements(By.TAG_NAME, "td")
        if len(cols) == 2:
            nombre = cols[0].text.strip()
            puntaje = cols[1].text.strip()

            data.append({
                "Nombre": nombre,
                "Puntaje": puntaje
            })

    try:
        next_button = driver.find_element(By.ID, "tbl_resultados_voca_next")

        if "disabled" in next_button.get_attribute("class"):
            print("Se ha llegado a la última página.")
            break
        else:
            next_button.click()
            time.sleep(2)
    except NoSuchElementException:
        print("No se encontró el botón 'Siguiente'. Finalizando scraping.")
        break

print(f"Scraping finalizado. Se encontraron {len(data)} registros.")

# --- EXPORTACIÓN A CSV ---
if data:
    data_folder = os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(data_folder, exist_ok=True)

    csv_path = os.path.join(data_folder, "dia_1_2025_2.csv")

    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False, encoding='utf-8-sig')
    print(f"Los datos han sido guardados exitosamente en '{csv_path}'.")
else:
    print("No se extrajeron datos.")

driver.quit()