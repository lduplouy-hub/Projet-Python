from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
#options.add_argument('--disable-extensions')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.librairie-gallimard.com')

time.sleep(3)

monbouton = WebDriverWait(monpilote, timeout=10).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="tarteaucitronPersonalize2"]'))) 
monbouton.click()

livre = 'la vie heureuse'

mazoneLivre = monpilote.find_element(By.XPATH,'//*[@id="mots_recherche_responsive"]')

mazoneLivre.send_keys(livre)
mazoneLivre.send_keys(Keys.ENTER)

monbouton2 = WebDriverWait(monpilote, timeout=3).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="liste_livres"]/li[1]/div[2]/div[1]/div/h2[1]/a')))
monbouton2.click()

zoneTitre = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_element_located((By.XPATH,'//*[@id="metaproduct"]/div[1]/h1')))

titre = zoneTitre.text
print('Titre:', titre)

zoneAuteur = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[1]/p[2]')
auteur = zoneAuteur.text

zoneEditeur = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[2]/p[2]')
editeur= zoneEditeur.text

zoneDateParution = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[4]/p[2]')
dateParution = zoneDateParution.text

zonePrix = monpilote.find_element(By.XPATH, '//*[@id="stickySidebar"]/div/div/div[1]/div')
prix = zonePrix.text

monboutonAuteur = WebDriverWait(monpilote, timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="moreinfoProduct"]/div[4]/div/div[1]/h2/a')))
monpilote.execute_script("arguments[0].scrollIntoView();", monboutonAuteur)  
time.sleep(1)
monpilote.execute_script("arguments[0].click();", monboutonAuteur)

listLiens=WebDriverWait(monpilote,timeout=5).until(expected_conditions.presence_of_all_elements_located((By.XPATH, '//*[@id="liste_livres"]/li[*]/div[2]/div[1]/div/h2[1]/a'))) 
urls = [lien.get_attribute('href') for lien in listLiens]

a = [] 
a.append(['titre', 'auteur', 'éditeur', 'date de parution', 'prix']) 
for url in urls: 
    monpilote.get(url) 
    time.sleep(1) 
    titreLivre = monpilote.find_element(By.XPATH, '//*[@id="metaproduct"]/div[1]/h1').text 
    auteurLivre = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[1]/p[2]').text 
    editeurLivre = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[2]/p[2]').text 
    dateLivre = monpilote.find_element(By.XPATH, '//*[@id="BlocAutresInformations"]/div[1]/ul/li[4]/p[2]').text 
    prixLivre = monpilote.find_element(By.XPATH, '//*[@id="stickySidebar"]/div/div/div[1]/div').text 
    r = [titreLivre, auteurLivre, editeurLivre, dateLivre, prixLivre] 
    a.append(r)
    print(titreLivre)

print(a)

import csv
fichier = open( "livresfoenkinos.csv" , "w" )
écrivain = csv.writer( fichier , delimiter="," )
écrivain.writerows( a )
fichier.close()

input("Presser une touche pour quitter...")