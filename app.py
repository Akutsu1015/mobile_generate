from flask import Flask, render_template, jsonify, request, redirect, url_for
import random
import string
import json
import time
from datetime import datetime, timedelta
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

app = Flask(__name__)
app.secret_key = 'votre_cle_secrete_tres_longue_et_securisee'

# Stockage en mémoire (à remplacer par une base de données en production)
temp_emails = {}
phone_numbers_db = {}

# Configuration pour Selenium
CHROME_OPTIONS = Options()
CHROME_OPTIONS.add_argument('--headless')
CHROME_OPTIONS.add_argument('--no-sandbox')
CHROME_OPTIONS.add_argument('--disable-dev-shm-usage')
CHROME_OPTIONS.add_argument('--disable-gpu')
CHROME_OPTIONS.add_argument('--window-size=1920,1080')

# Liste des services de numéros gratuits
PHONE_SERVICES = [
    {
        'name': 'Receive-SMS',
        'url': 'https://receive-sms.com/',
        'countries': ['US', 'UK', 'CA', 'AU', 'DE', 'FR']
    },
    {
        'name': 'ReceiveSMS',
        'url': 'https://www.receivesms.org/',
        'countries': ['US', 'UK', 'CA', 'AU', 'SE', 'NO']
    },
    {
        'name': 'SMSReceiveFree',
        'url': 'https://smsreceivefree.com/',
        'countries': ['US', 'CA', 'UK']
    }
]

# Fonction pour obtenir un email temporaire
def get_temp_email():
    try:
        # Générer un nom d'utilisateur aléatoire
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        domain = '1secmail.com'
        email = f"{username}@{domain}"
        
        # Stocker l'email avec la date de création
        temp_emails[email] = {
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(hours=24),
            'messages': []
        }
        
        return email
    except Exception as e:
        print(f"Erreur lors de la création de l'email temporaire: {e}")
        return None

# Fonction pour vérifier les messages reçus
def check_email_messages(email):
    try:
        if email not in temp_emails:
            return []
            
        # Vérifier si l'email a expiré
        if datetime.now() > temp_emails[email]['expires_at']:
            return []
            
        # Récupérer les messages depuis l'API 1secmail
        username, domain = email.split('@')
        url = f'https://www.1secmail.com/api/v1/?action=getMessages&login={username}&domain={domain}'
        response = requests.get(url)
        
        if response.status_code == 200:
            messages = response.json()
            new_messages = []
            
            for msg in messages:
                if msg['id'] not in [m['id'] for m in temp_emails[email]['messages']]:
                    # Récupérer le contenu du message
                    msg_url = f'https://www.1secmail.com/api/v1/?action=readMessage&login={username}&domain={domain}&id={msg['id']}'
                    msg_response = requests.get(msg_url)
                    
                    if msg_response.status_code == 200:
                        msg_content = msg_response.json()
                        new_msg = {
                            'id': msg['id'],
                            'from': msg_content.get('from', 'Inconnu'),
                            'subject': msg_content.get('subject', 'Sans objet'),
                            'date': msg_content.get('date', datetime.now().strftime('%Y-%m-%d %H:%M:%S')),
                            'body': msg_content.get('textBody', '')
                        }
                        temp_emails[email]['messages'].append(new_msg)
                        new_messages.append(new_msg)
            
            return new_messages
        return []
    except Exception as e:
        print(f"Erreur lors de la vérification des messages: {e}")
        return []

# Fonction pour obtenir des numéros de téléphone
def get_phone_numbers(country='FR'):  # Par défaut sur France maintenant
    try:
        numbers = []
        
        # Si le pays est la France, on génère des numéros factices au format français
        if country.upper() == 'FR':
            # Formats de numéros français
            formats = [
                '+33 6 ## ## ## ##',  # Mobile
                '+33 7 ## ## ## ##',  # Mobile
                '+33 1 ## ## ## ##',  # Paris
                '+33 2 ## ## ## ##',  # Ouest
                '+33 3 ## ## ## ##',  # Nord-Est
                '+33 4 ## ## ## ##',  # Sud-Est
                '+33 5 ## ## ## ##'   # Sud-Ouest
            ]
            
            for i in range(5):  # Générer 5 numéros factices
                # Sélectionner un format aléatoire
                phone_format = random.choice(formats)
                
                # Générer des chiffres aléatoires pour remplacer les #
                phone_number = ''
                for char in phone_format:
                    if char == '#':
                        phone_number += str(random.randint(0, 9))
                    else:
                        phone_number += char
                
                # Ajouter le numéro à la liste
                numbers.append({
                    'number': phone_number,
                    'country': 'FR',
                    'service': 'Service Français',
                    'url': '#',
                    'last_checked': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
            
            return numbers
        
        # Pour les autres pays, utiliser la logique existante
        for service in PHONE_SERVICES:
            if country.upper() in service['countries']:
                try:
                    # Initialiser le navigateur headless
                    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=CHROME_OPTIONS)
                    driver.get(service['url'])
                    
                    # Attendre que la page se charge
                    time.sleep(5)
                    
                    # Récupérer les numéros de téléphone
                    phone_elements = WebDriverWait(driver, 10).until(
                        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".number-boxes-item"))
                    )
                    
                    for element in phone_elements:
                        number = element.text.strip()
                        if number and number not in [n['number'] for n in numbers]:
                            numbers.append({
                                'number': number,
                                'country': country,
                                'service': service['name'],
                                'url': service['url'],
                                'last_checked': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                            })
                    
                    driver.quit()
                    
                except Exception as e:
                    print(f"Erreur lors du scraping de {service['name']}: {e}")
                    if 'driver' in locals():
                        driver.quit()
        
        # Si aucun numéro n'a été trouvé, retourner des numéros factices pour le démo
        if not numbers:
            # Générer des numéros factices selon le pays
            country_code = COUNTRY_CODES.get(country.upper(), {}).get('code', '1')
            numbers = [{
                'number': f'+{country_code} {random.randint(100, 999)} {random.randint(100, 999)} {random.randint(1000, 9999)}',
                'country': country,
                'service': 'Demo Service',
                'url': '#',
                'last_checked': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            } for _ in range(3)]
        
        return numbers
        
    except Exception as e:
        print(f"Erreur lors de la récupération des numéros: {e}")
        # En cas d'erreur, retourner des numéros factices
        return [{
            'number': f'+33 6 {random.randint(10, 99)} {random.randint(10, 99)} {random.randint(10, 99)} {random.randint(10, 99)}',
            'country': 'FR',
            'service': 'Service de secours',
            'url': '#',
            'last_checked': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        } for _ in range(3)]

# Dictionnaire des pays avec leurs indicatifs téléphoniques et formats
COUNTRY_CODES = {
    'AF': {'name': 'Afghanistan', 'code': '93', 'format': '93 0XX XXX XXXX'},
    'ZA': {'name': 'Afrique du Sud', 'code': '27', 'format': '27 XX XXX XXXX'},
    'AL': {'name': 'Albanie', 'code': '355', 'format': '355 XX XXX XXXX'},
    'DZ': {'name': 'Algérie', 'code': '213', 'format': '213 X XX XX XX XX'},
    'DE': {'name': 'Allemagne', 'code': '49', 'format': '49 1XX XXXX XXXX'},
    'AD': {'name': 'Andorre', 'code': '376', 'format': '376 XXX XXX'},
    'AO': {'name': 'Angola', 'code': '244', 'format': '244 XXX XXX XXX'},
    'AG': {'name': 'Antigua-et-Barbuda', 'code': '1268', 'format': '1268 XXX XXXX'},
    'SA': {'name': 'Arabie Saoudite', 'code': '966', 'format': '966 5X XXX XXXX'},
    'AR': {'name': 'Argentine', 'code': '54', 'format': '54 9 XX XXXX XXXX'},
    'AM': {'name': 'Arménie', 'code': '374', 'format': '374 XX XXX XXX'},
    'AU': {'name': 'Australie', 'code': '61', 'format': '61 4XX XXX XXX'},
    'AT': {'name': 'Autriche', 'code': '43', 'format': '43 6XX XXXX XXXX'},
    'AZ': {'name': 'Azerbaïdjan', 'code': '994', 'format': '994 XX XXX XX XX'},
    'BS': {'name': 'Bahamas', 'code': '1242', 'format': '1242 XXX XXXX'},
    'BH': {'name': 'Bahreïn', 'code': '973', 'format': '973 XXXX XXXX'},
    'BD': {'name': 'Bangladesh', 'code': '880', 'format': '880 1X XXX XXXX'},
    'BB': {'name': 'Barbade', 'code': '1246', 'format': '1246 XXX XXXX'},
    'BE': {'name': 'Belgique', 'code': '32', 'format': '32 4XX XX XX XX'},
    'BZ': {'name': 'Belize', 'code': '501', 'format': '501 XXX XXXX'},
    'BJ': {'name': 'Bénin', 'code': '229', 'format': '229 XX XX XX XX'},
    'BT': {'name': 'Bhoutan', 'code': '975', 'format': '975 17 XXX XXX'},
    'BY': {'name': 'Biélorussie', 'code': '375', 'format': '375 29 XXX XX XX'},
    'MM': {'name': 'Birmanie', 'code': '95', 'format': '95 9X XXX XXXX'},
    'BO': {'name': 'Bolivie', 'code': '591', 'format': '591 7XXX XXXX'},
    'BA': {'name': 'Bosnie-Herzégovine', 'code': '387', 'format': '387 6X XXX XXX'},
    'BW': {'name': 'Botswana', 'code': '267', 'format': '267 7X XXX XXX'},
    'BR': {'name': 'Brésil', 'code': '55', 'format': '55 11 9XXXX XXXX'},
    'BN': {'name': 'Brunei', 'code': '673', 'format': '673 7XX XXXX'},
    'BG': {'name': 'Bulgarie', 'code': '359', 'format': '359 8X XXX XXX'},
    'BF': {'name': 'Burkina Faso', 'code': '226', 'format': '226 XX XX XX XX'},
    'BI': {'name': 'Burundi', 'code': '257', 'format': '257 XX XX XX XX'},
    'KH': {'name': 'Cambodge', 'code': '855', 'format': '855 1X XXX XXX'},
    'CM': {'name': 'Cameroun', 'code': '237', 'format': '237 6XX XX XX XX'},
    'CA': {'name': 'Canada', 'code': '1', 'format': '1 XXX XXX XXXX'},
    'CV': {'name': 'Cap-Vert', 'code': '238', 'format': '238 XXX XXXX'},
    'CL': {'name': 'Chili', 'code': '56', 'format': '56 9 XXXX XXXX'},
    'CN': {'name': 'Chine', 'code': '86', 'format': '86 1XX XXXX XXXX'},
    'CY': {'name': 'Chypre', 'code': '357', 'format': '357 9X XXX XXX'},
    'CO': {'name': 'Colombie', 'code': '57', 'format': '57 3XX XXX XXXX'},
    'KM': {'name': 'Comores', 'code': '269', 'format': '269 XXX XXXX'},
    'CG': {'name': 'Congo-Brazzaville', 'code': '242', 'format': '242 0X XXX XXXX'},
    'CD': {'name': 'Congo-Kinshasa', 'code': '243', 'format': '243 8XX XXX XXX'},
    'KP': {'name': 'Corée du Nord', 'code': '850', 'format': '850 19X XXX XXXX'},
    'KR': {'name': 'Corée du Sud', 'code': '82', 'format': '82 10 XXXX XXXX'},
    'CR': {'name': 'Costa Rica', 'code': '506', 'format': '506 XXXX XXXX'},
    'CI': {'name': 'Côte d\'Ivoire', 'code': '225', 'format': '225 XX XXX XXX'},
    'HR': {'name': 'Croatie', 'code': '385', 'format': '385 9X XXX XXXX'},
    'CU': {'name': 'Cuba', 'code': '53', 'format': '53 5 XXX XXXX'},
    'DK': {'name': 'Danemark', 'code': '45', 'format': '45 XX XX XX XX'},
    'DJ': {'name': 'Djibouti', 'code': '253', 'format': '253 XX XX XX XX'},
    'DM': {'name': 'Dominique', 'code': '1767', 'format': '1767 XXX XXXX'},
    'EG': {'name': 'Égypte', 'code': '20', 'format': '20 1XX XXX XXXX'},
    'AE': {'name': 'Émirats arabes unis', 'code': '971', 'format': '971 5X XXX XXXX'},
    'EC': {'name': 'Équateur', 'code': '593', 'format': '593 99 XXX XXXX'},
    'ER': {'name': 'Érythrée', 'code': '291', 'format': '291 7 XXX XXX'},
    'ES': {'name': 'Espagne', 'code': '34', 'format': '34 6XX XXX XXX'},
    'EE': {'name': 'Estonie', 'code': '372', 'format': '372 5XXX XXXX'},
    'US': {'name': 'États-Unis', 'code': '1', 'format': '1 XXX XXX XXXX'},
    'ET': {'name': 'Éthiopie', 'code': '251', 'format': '251 9X XXX XXXX'},
    'FJ': {'name': 'Fidji', 'code': '679', 'format': '679 XXX XXXX'},
    'FI': {'name': 'Finlande', 'code': '358', 'format': '358 4X XXX XXXX'},
    'FR': {'name': 'France', 'code': '33', 'format': '33 6 XX XX XX XX'},
    'GA': {'name': 'Gabon', 'code': '241', 'format': '241 0X XX XX XX'},
    'GM': {'name': 'Gambie', 'code': '220', 'format': '220 XXX XXXX'},
    'GE': {'name': 'Géorgie', 'code': '995', 'format': '995 5XX XXX XXX'},
    'GH': {'name': 'Ghana', 'code': '233', 'format': '233 XX XXX XXXX'},
    'GR': {'name': 'Grèce', 'code': '30', 'format': '30 6XX XXX XXXX'},
    'GD': {'name': 'Grenade', 'code': '1473', 'format': '1473 XXX XXXX'},
    'GT': {'name': 'Guatemala', 'code': '502', 'format': '502 5XXX XXXX'},
    'GN': {'name': 'Guinée', 'code': '224', 'format': '224 6XX XXX XXX'},
    'GQ': {'name': 'Guinée équatoriale', 'code': '240', 'format': '240 222 XXX XXX'},
    'GW': {'name': 'Guinée-Bissau', 'code': '245', 'format': '245 XXXX XXXX'},
    'GY': {'name': 'Guyana', 'code': '592', 'format': '592 XXX XXXX'},
    'HT': {'name': 'Haïti', 'code': '509', 'format': '509 XX XX XXXX'},
    'HN': {'name': 'Honduras', 'code': '504', 'format': '504 9XXX XXXX'},
    'HU': {'name': 'Hongrie', 'code': '36', 'format': '36 20 XXX XXXX'},
    'IN': {'name': 'Inde', 'code': '91', 'format': '91 9XXXX XXXXX'},
    'ID': {'name': 'Indonésie', 'code': '62', 'format': '62 8XX XXXX XXXX'},
    'IQ': {'name': 'Irak', 'code': '964', 'format': '964 7XX XXX XXXX'},
    'IR': {'name': 'Iran', 'code': '98', 'format': '98 9XX XXX XXXX'},
    'IE': {'name': 'Irlande', 'code': '353', 'format': '353 8X XXX XXXX'},
    'IS': {'name': 'Islande', 'code': '354', 'format': '354 XXX XXXX'},
    'IL': {'name': 'Israël', 'code': '972', 'format': '972 5X XXX XXXX'},
    'IT': {'name': 'Italie', 'code': '39', 'format': '39 3XX XXX XXXX'},
    'JM': {'name': 'Jamaïque', 'code': '1876', 'format': '1876 XXX XXXX'},
    'JP': {'name': 'Japon', 'code': '81', 'format': '81 90 XXXX XXXX'},
    'JO': {'name': 'Jordanie', 'code': '962', 'format': '962 7 XXXX XXXX'},
    'KZ': {'name': 'Kazakhstan', 'code': '7', 'format': '7 7XX XXX XXXX'},
    'KE': {'name': 'Kenya', 'code': '254', 'format': '254 7XX XXX XXX'},
    'KG': {'name': 'Kirghizistan', 'code': '996', 'format': '996 7XX XXX XXX'},
    'KI': {'name': 'Kiribati', 'code': '686', 'format': '686 XX XXX'},
    'KW': {'name': 'Koweït', 'code': '965', 'format': '965 5XX XXXX'},
    'LA': {'name': 'Laos', 'code': '856', 'format': '856 20 XX XXX XXX'},
    'LS': {'name': 'Lesotho', 'code': '266', 'format': '266 5XXX XXXX'},
    'LV': {'name': 'Lettonie', 'code': '371', 'format': '371 2X XXX XXX'},
    'LB': {'name': 'Liban', 'code': '961', 'format': '961 7X XXX XXX'},
    'LR': {'name': 'Libéria', 'code': '231', 'format': '231 7 XX XXX XXX'},
    'LY': {'name': 'Libye', 'code': '218', 'format': '218 91 XXX XXXX'},
    'LI': {'name': 'Liechtenstein', 'code': '423', 'format': '423 7XX XXX XXX'},
    'LT': {'name': 'Lituanie', 'code': '370', 'format': '370 6XX XX XXX'},
    'LU': {'name': 'Luxembourg', 'code': '352', 'format': '352 6XX XXX XXX'},
    'MK': {'name': 'Macédoine du Nord', 'code': '389', 'format': '389 7X XXX XXX'},
    'MG': {'name': 'Madagascar', 'code': '261', 'format': '261 32 XX XXX XX'},
    'MY': {'name': 'Malaisie', 'code': '60', 'format': '60 1X XXX XXXX'},
    'MW': {'name': 'Malawi', 'code': '265', 'format': '265 9XXXXXXX'},
    'MV': {'name': 'Maldives', 'code': '960', 'format': '960 7XX XXXX'},
    'ML': {'name': 'Mali', 'code': '223', 'format': '223 6X XX XX XX'},
    'MT': {'name': 'Malte', 'code': '356', 'format': '356 99XX XXXX'},
    'MA': {'name': 'Maroc', 'code': '212', 'format': '212 6XX XXX XXX'},
    'MH': {'name': 'Îles Marshall', 'code': '692', 'format': '692 XXX XXXX'},
    'MU': {'name': 'Maurice', 'code': '230', 'format': '230 5XXX XXXX'},
    'MR': {'name': 'Mauritanie', 'code': '222', 'format': '222 XX XX XX XX'},
    'MX': {'name': 'Mexique', 'code': '52', 'format': '52 1 XX XXXX XXXX'},
    'FM': {'name': 'Micronésie', 'code': '691', 'format': '691 XXX XXXX'},
    'MD': {'name': 'Moldavie', 'code': '373', 'format': '373 6XX XXX XX'},
    'MC': {'name': 'Monaco', 'code': '377', 'format': '377 6 XX XX XX XX'},
    'MN': {'name': 'Mongolie', 'code': '976', 'format': '976 XX XX XX XX'},
    'ME': {'name': 'Monténégro', 'code': '382', 'format': '382 6X XXX XXX'},
    'MZ': {'name': 'Mozambique', 'code': '258', 'format': '258 8X XXX XXX'},
    'NA': {'name': 'Namibie', 'code': '264', 'format': '264 81 XXX XXXX'},
    'NR': {'name': 'Nauru', 'code': '674', 'format': '674 XXX XXXX'},
    'NP': {'name': 'Népal', 'code': '977', 'format': '977 98X XXX XXX'},
    'NI': {'name': 'Nicaragua', 'code': '505', 'format': '505 XXXX XXXX'},
    'NE': {'name': 'Niger', 'code': '227', 'format': '227 XX XX XX XX'},
    'NG': {'name': 'Nigéria', 'code': '234', 'format': '234 80X XXX XXXX'},
    'NO': {'name': 'Norvège', 'code': '47', 'format': '47 4XX XX XXX'},
    'NZ': {'name': 'Nouvelle-Zélande', 'code': '64', 'format': '64 21 XXX XXXX'},
    'OM': {'name': 'Oman', 'code': '968', 'format': '968 9XX XXXX'},
    'UG': {'name': 'Ouganda', 'code': '256', 'format': '256 7XX XXX XXX'},
    'UZ': {'name': 'Ouzbékistan', 'code': '998', 'format': '998 9X XXX XX XX'},
    'PK': {'name': 'Pakistan', 'code': '92', 'format': '92 3XX XXXXXXX'},
    'PW': {'name': 'Palaos', 'code': '680', 'format': '680 XXX XXXX'},
    'PA': {'name': 'Panama', 'code': '507', 'format': '507 6XXX XXXX'},
    'PG': {'name': 'Papouasie-Nouvelle-Guinée', 'code': '675', 'format': '675 7XXX XXXX'},
    'PY': {'name': 'Paraguay', 'code': '595', 'format': '595 9XX XXX XXX'},
    'NL': {'name': 'Pays-Bas', 'code': '31', 'format': '31 6 XX XXXXXX'},
    'PE': {'name': 'Pérou', 'code': '51', 'format': '51 9XX XXX XXX'},
    'PH': {'name': 'Philippines', 'code': '63', 'format': '63 9XX XXX XXXX'},
    'PL': {'name': 'Pologne', 'code': '48', 'format': '48 XXX XXX XXX'},
    'PT': {'name': 'Portugal', 'code': '351', 'format': '351 9XX XXX XXX'},
    'CF': {'name': 'République centrafricaine', 'code': '236', 'format': '236 7X XX XX XX'},
    'DO': {'name': 'République dominicaine', 'code': '1809', 'format': '1809 XXX XXXX'},
    'CZ': {'name': 'République tchèque', 'code': '420', 'format': '420 XXX XXX XXX'},
    'RO': {'name': 'Roumanie', 'code': '40', 'format': '40 7XX XXX XXX'},
    'GB': {'name': 'Royaume-Uni', 'code': '44', 'format': '44 7XXX XXXXXX'},
    'RU': {'name': 'Russie', 'code': '7', 'format': '7 9XX XXX XX XX'},
    'RW': {'name': 'Rwanda', 'code': '250', 'format': '250 7X XXX XXX'},
    'KN': {'name': 'Saint-Christophe-et-Niévès', 'code': '1869', 'format': '1869 XXX XXXX'},
    'SM': {'name': 'Saint-Marin', 'code': '378', 'format': '378 6 XXX XXXX'},
    'VC': {'name': 'Saint-Vincent-et-les-Grenadines', 'code': '1784', 'format': '1784 XXX XXXX'},
    'LC': {'name': 'Sainte-Lucie', 'code': '1758', 'format': '1758 XXX XXXX'},
    'SV': {'name': 'Salvador', 'code': '503', 'format': '503 7XXX XXXX'},
    'WS': {'name': 'Samoa', 'code': '685', 'format': '685 XX XXX'},
    'ST': {'name': 'Sao Tomé-et-Principe', 'code': '239', 'format': '239 9X XXXXX'},
    'SN': {'name': 'Sénégal', 'code': '221', 'format': '221 7X XXX XX XX'},
    'RS': {'name': 'Serbie', 'code': '381', 'format': '381 6X XXX XXXX'},
    'SC': {'name': 'Seychelles', 'code': '248', 'format': '248 2X XXX XX'},
    'SL': {'name': 'Sierra Leone', 'code': '232', 'format': '232 25 XXX XXX'},
    'SG': {'name': 'Singapour', 'code': '65', 'format': '65 9XXX XXXX'},
    'SK': {'name': 'Slovaquie', 'code': '421', 'format': '421 9XX XXX XXX'},
    'SI': {'name': 'Slovénie', 'code': '386', 'format': '386 4X XXX XXX'},
    'SO': {'name': 'Somalie', 'code': '252', 'format': '252 6X XXX XXX'},
    'SD': {'name': 'Soudan', 'code': '249', 'format': '249 9X XXX XXXX'},
    'SS': {'name': 'Soudan du Sud', 'code': '211', 'format': '211 9X XXX XXXX'},
    'LK': {'name': 'Sri Lanka', 'code': '94', 'format': '94 7X XXX XXXX'},
    'SE': {'name': 'Suède', 'code': '46', 'format': '46 7X XXX XXXX'},
    'CH': {'name': 'Suisse', 'code': '41', 'format': '41 7X XXX XX XX'},
    'SR': {'name': 'Suriname', 'code': '597', 'format': '597 7XX XXXX'},
    'SZ': {'name': 'Eswatini', 'code': '268', 'format': '268 7X XX XXXX'},
    'SY': {'name': 'Syrie', 'code': '963', 'format': '963 9XX XXX XXX'},
    'TJ': {'name': 'Tadjikistan', 'code': '992', 'format': '992 9XX XX XX XX'},
    'TZ': {'name': 'Tanzanie', 'code': '255', 'format': '255 7XX XXX XXX'},
    'TD': {'name': 'Tchad', 'code': '235', 'format': '235 6X XX XX XX'},
    'TH': {'name': 'Thaïlande', 'code': '66', 'format': '66 8X XXX XXXX'},
    'TL': {'name': 'Timor oriental', 'code': '670', 'format': '670 7X XXXXXX'},
    'TG': {'name': 'Togo', 'code': '228', 'format': '228 9X XX XX XX'},
    'TO': {'name': 'Tonga', 'code': '676', 'format': '676 7XXXX'},
    'TT': {'name': 'Trinité-et-Tobago', 'code': '1868', 'format': '1868 3XX XXXX'},
    'TN': {'name': 'Tunisie', 'code': '216', 'format': '216 2X XXX XXX'},
    'TM': {'name': 'Turkménistan', 'code': '993', 'format': '993 6X XXXXXX'},
    'TR': {'name': 'Turquie', 'code': '90', 'format': '90 5XX XXX XXXX'},
    'TV': {'name': 'Tuvalu', 'code': '688', 'format': '688 90 XXXX'},
    'UA': {'name': 'Ukraine', 'code': '380', 'format': '380 9X XXX XX XX'},
    'UY': {'name': 'Uruguay', 'code': '598', 'format': '598 9X XXX XXX'},
    'VU': {'name': 'Vanuatu', 'code': '678', 'format': '678 7XXX XXXX'},
    'VA': {'name': 'Vatican', 'code': '379', 'format': '379 66 XXX XXXX'},
    'VE': {'name': 'Venezuela', 'code': '58', 'format': '58 4XX XXX XXXX'},
    'VN': {'name': 'Vietnam', 'code': '84', 'format': '84 9X XXX XX XX'},
    'YE': {'name': 'Yémen', 'code': '967', 'format': '967 7XX XXX XXX'},
    'ZM': {'name': 'Zambie', 'code': '260', 'format': '260 96 XXXX XXX'},
    'ZW': {'name': 'Zimbabwe', 'code': '263', 'format': '263 7X XXX XXXX'}
}

def generate_phone_number(country_code='FR'):
    """Génère un numéro de téléphone temporaire selon le format du pays"""
    if country_code not in COUNTRY_CODES:
        country_code = 'FR'  # Par défaut si le code pays n'est pas trouvé
        
    country = COUNTRY_CODES[country_code]
    code = country['code']
    format_str = country['format']
    
    # Génération du numéro selon le format
    number = format_str
    
    # Remplacement des X par des chiffres aléatoires
    import re
    while 'X' in number:
        number = re.sub('X', str(random.randint(0, 9)), number, 1)
    
    return f"+{code} {number}"

def generate_temp_email():
    """Génère une adresse email temporaire"""
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    domain = random.choice(['temp-mail.org', 'maildrop.cc', 'guerrillamail.com'])
    return f"{username}@{domain}"

@app.route('/')
def index():
    return render_template('index.html')

# Route pour générer un email temporaire
@app.route('/api/generate-email', methods=['POST'])
def generate_email():
    email = generate_temp_email()
    expires = datetime.now() + timedelta(hours=24)
    temp_emails[email] = {
        'created_at': datetime.now().isoformat(),
        'expires_at': expires.isoformat(),
        'messages': []
    }
    return jsonify({
        'success': True,
        'email': email,
        'expires_at': expires.isoformat()
    })

# Route pour vérifier les messages
@app.route('/api/check-email/<email>', methods=['GET'])
def check_email(email):
    if email not in temp_emails:
        return jsonify({'success': False, 'error': 'Email non trouvé'}), 404
    
    messages = check_email_messages(email)
    return jsonify({
        'success': True,
        'email': email,
        'messages': messages,
        'expires_at': temp_emails[email]['expires_at'].strftime('%Y-%m-%d %H:%M:%S')
    })

# Route pour obtenir des numéros de téléphone
@app.route('/api/get-phone-numbers/<country>', methods=['GET'])
def get_phone_numbers_route(country):
    try:
        numbers = get_phone_numbers(country)
        return jsonify({
            'success': True,
            'numbers': numbers,
            'country': country.upper()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# Route pour vérifier les messages d'un numéro
@app.route('/api/check-phone-messages/<number>', methods=['GET'])
def check_phone_messages(number):
    # Cette fonction est un exemple et nécessiterait une implémentation spécifique
    # pour chaque service de numéros
    return jsonify({
        'success': True,
        'number': number,
        'messages': [
            {
                'from': 'Service',
                'text': 'Fonctionnalité en développement. Les messages réels seront affichés ici.',
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        ]
    })

@app.route('/api/generate/number', methods=['POST'])
def generate_number():
    country = request.json.get('country', 'FR')
    number = generate_phone_number(country)
    expires = datetime.now() + timedelta(hours=24)
    temp_numbers[number] = {
        'created_at': datetime.now().isoformat(),
        'expires_at': expires.isoformat(),
        'messages': []
    }
    return jsonify({
        'success': True,
        'number': number,
        'expires_at': expires.isoformat()
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
