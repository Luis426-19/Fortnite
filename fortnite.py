# Zer0Daze_

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait         
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time 

driver = webdriver.Chrome()
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")   
driver = webdriver.Chrome(options=options)
url = "https://showdown.fortnite.com/es-MX/" 
driver.get(url)
time.sleep(5)

def scroll():
    # Scroll inicial para encontrar la tabla de clasificación
    searchTabla = "/html/body/div/div/main/section/section[3]/section/section/section[2]/section[2]/section/div"
    for _ in range(5):
            tabla = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, searchTabla)))
            driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(1)

def elementos():
    # Variable de imagen de equipo
    imagen = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div/main/section/section[3]/section/section/section[2]/section[2]/section/div/section/section[2]/section[1]/section[3]/div")))
    print("Imagen encontrada")  

    # Se compruweba que la imagen exista en DOM
    elementosPath = WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".LeaderboardEntry__faction_image")))
    if elementosPath != False:
        print("Los elementos están presentes en la página.")
    else:
        print("Los elementos no se encontraron en la página.")

def conteo():
    # Scroll en la tabla de clasificación para cargar todos los elementos
    for _ in range(15):  # Modifica la cantidad de scrolls en la tabla, 10 scrolls equivale a 1000 usuarios aprox
            vuelta = _ + 1
            tablaPath = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "/html/body/div/div/main/section/section[3]/section/section/section[2]/section[2]/section/div/section/section[2]"))) 
            tablaPath.click()
            time.sleep(1)
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", tablaPath)
            time.sleep(1)
            driver.execute_script("arguments[0].scrollTop -= 100;", tablaPath)
            time.sleep(1)
            
    # Conteo de elementos de cada equipo
    fundacion = driver.find_elements(By.CSS_SELECTOR, ".LeaderboardEntry__faction_image.faction_1")
    time.sleep(2)
    hielo = driver.find_elements(By.CSS_SELECTOR, ".LeaderboardEntry__faction_image.faction_2")
    time.sleep(2)
    print("Realizando conteo...")

    contFundacion = len(fundacion)
    contHielo = len(hielo)

    print("Fundación:", contFundacion)
    print("Rey helado:", contHielo)
    print("Total:", contFundacion + contHielo)

scroll()
elementos() 
conteo()