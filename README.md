# Générateur de numéros et emails jetables

Une application web simple pour générer des numéros de téléphone et des adresses email temporaires pour recevoir des SMS et des emails.

## Fonctionnalités

- Génération de numéros de téléphone temporaires pour différents pays
- Génération d'adresses email jetables
- Interface utilisateur moderne et réactive
- Stockage temporaire des numéros et emails (24h)

## Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

## Installation

1. Clonez ce dépôt ou téléchargez les fichiers
2. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

## Utilisation

1. Lancez l'application :
   ```
   python app.py
   ```
2. Ouvrez votre navigateur et allez à l'adresse : `http://localhost:5000`

## Comment ça marche

1. **Numéros de téléphone** :
   - Sélectionnez un pays
   - Cliquez sur "Générer un numéro"
   - Utilisez ce numéro pour recevoir des SMS
   - Les messages reçus s'afficheront dans l'interface

2. **Emails jetables** :
   - Cliquez sur "Générer un email"
   - Utilisez cette adresse pour recevoir des emails
   - Les emails reçus s'afficheront dans l'interface

## Remarques

- Les numéros et emails générés sont valables 24 heures
- Cette application est destinée à des fins de test uniquement
- En production, envisagez d'utiliser une base de données et d'ajouter une authentification

## Licence

Ce projet est sous licence MIT.
