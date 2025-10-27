# Générateur de Numéros & Emails

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Site web pour générer des numéros de téléphone et des adresses email aléatoires à des fins de test et de développement.

## Fonctionnalités

### Générateur de Numéros de Téléphone
- Support de plusieurs pays (France, États-Unis, Royaume-Uni, Allemagne, Espagne, etc.)
- Formats multiples : international, national, sans séparateur
- Génération en masse (jusqu'à 50 numéros à la fois)
- Numéros valides selon les standards de chaque pays
- Copie facile dans le presse-papier

### Générateur d'Emails
- Plusieurs styles de génération :
  - Aléatoire
  - Basé sur des noms réalistes
  - Numérique
  - Mixte
- Domaines prédéfinis (gmail.com, yahoo.com, etc.)
- Support de domaines personnalisés
- Génération en masse
- Validation des formats d'email

## Installation

### Prérequis
- Un navigateur web moderne
- Node.js (optionnel, pour le développement)

### Installation locale

1. Cloner le dépôt :
```bash
git clone https://github.com/votre-username/mobile_generate.git
cd mobile_generate
```

2. Installer les dépendances (pour le développement) :
```bash
npm install
```

3. Lancer le serveur de développement :
```bash
npm start
```

4. Ouvrir dans votre navigateur :
```
http://localhost:8080
```

### Utilisation sans installation

Vous pouvez simplement ouvrir le fichier `index.html` directement dans votre navigateur.

## Utilisation

### Génération de Numéros de Téléphone

1. Sélectionnez le pays souhaité
2. Choisissez le format (international, national, ou sans séparateur)
3. Indiquez le nombre de numéros à générer (1-50)
4. Cliquez sur "Générer Numéro(s)"
5. Copiez les résultats en cliquant sur "Copier Tout" ou sur un numéro individuel

### Génération d'Emails

1. Sélectionnez le domaine ou entrez un domaine personnalisé
2. Choisissez le style de génération
3. Indiquez le nombre d'emails à générer (1-50)
4. Cliquez sur "Générer Email(s)"
5. Copiez les résultats

## Structure du Projet

```
mobile_generate/
├── index.html              # Page principale
├── src/
│   ├── css/
│   │   └── styles.css      # Styles CSS
│   ├── js/
│   │   ├── app.js          # Application principale
│   │   ├── phoneGenerator.js    # Logique de génération de téléphone
│   │   ├── emailGenerator.js    # Logique de génération d'email
│   │   └── utils.js        # Fonctions utilitaires
│   └── assets/
│       └── images/         # Images (si nécessaires)
├── package.json            # Dépendances et scripts
├── .eslintrc.json          # Configuration ESLint
├── .prettierrc.json        # Configuration Prettier
├── .editorconfig           # Configuration de l'éditeur
├── .gitignore              # Fichiers à ignorer par Git
├── .env.example            # Exemple de variables d'environnement
└── README.md               # Documentation

```

## Scripts NPM

- `npm start` - Lance un serveur de développement local
- `npm run lint` - Vérifie le code avec ESLint
- `npm run lint:fix` - Corrige automatiquement les problèmes de linting
- `npm run format` - Formate le code avec Prettier
- `npm run build` - Crée une version de production

## Développement

### Configuration de l'environnement

1. Copiez `.env.example` vers `.env` :
```bash
cp .env.example .env
```

2. Modifiez les variables selon vos besoins

### Conventions de code

Le projet utilise :
- ESLint pour la qualité du code
- Prettier pour le formatage
- EditorConfig pour la cohérence entre éditeurs

### Tests

Pour lancer les tests (à implémenter) :
```bash
npm test
```

## Sécurité

- Tous les emails et numéros générés sont aléatoires
- Aucune donnée n'est stockée ou envoyée à un serveur
- Le code s'exécute entièrement côté client
- Protection contre les injections XSS

## Avertissement

Les numéros de téléphone et adresses email générés sont **fictifs** et destinés **uniquement à des fins de test et de développement**. Ne les utilisez pas pour :
- Envoyer des messages non sollicités (spam)
- Usurper l'identité d'autrui
- Toute activité illégale

## Contribuer

Les contributions sont les bienvenues ! Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour plus d'informations.

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## Support

Pour signaler un bug ou suggérer une fonctionnalité, veuillez ouvrir une [issue](https://github.com/votre-username/mobile_generate/issues).

## Auteurs

- Votre Nom - Développeur principal

## Remerciements

- Inspiré par les besoins des développeurs et testeurs
- Construit avec des technologies web modernes
- Communauté open source

---

**Note** : Ce projet est fourni "tel quel" sans garantie d'aucune sorte. Utilisez-le de manière responsable.
