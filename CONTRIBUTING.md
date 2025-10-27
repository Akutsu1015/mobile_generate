# Guide de Contribution

Merci de votre intérêt pour contribuer à Mobile Generate ! Ce document fournit des directives pour contribuer au projet.

## Code de Conduite

En participant à ce projet, vous vous engagez à maintenir un environnement respectueux et accueillant pour tous.

## Comment Contribuer

### Signaler des Bugs

Si vous trouvez un bug :

1. Vérifiez d'abord si le bug n'a pas déjà été signalé dans les [issues](https://github.com/votre-username/mobile_generate/issues)
2. Si non, créez une nouvelle issue avec :
   - Un titre descriptif
   - Une description détaillée du problème
   - Les étapes pour reproduire le bug
   - Le comportement attendu vs le comportement observé
   - Des captures d'écran si applicable
   - Votre environnement (navigateur, OS, version)

### Suggérer des Améliorations

Pour suggérer une nouvelle fonctionnalité :

1. Vérifiez si la suggestion n'existe pas déjà
2. Créez une issue avec le label "enhancement"
3. Décrivez clairement :
   - Le problème que cela résoudrait
   - Votre solution proposée
   - Des alternatives envisagées

### Soumettre des Pull Requests

1. **Fork** le projet
2. **Créez** une branche pour votre fonctionnalité (`git checkout -b feature/AmazingFeature`)
3. **Committez** vos changements (`git commit -m 'Add some AmazingFeature'`)
4. **Push** vers la branche (`git push origin feature/AmazingFeature`)
5. **Ouvrez** une Pull Request

#### Standards de Code

- Suivez les conventions de code existantes
- Utilisez ESLint et Prettier (configurés dans le projet)
- Écrivez des messages de commit clairs et descriptifs
- Documentez votre code avec des commentaires JSDoc
- Testez votre code avant de soumettre

#### Checklist pour les Pull Requests

- [ ] Le code suit les standards du projet
- [ ] Les tests passent (le cas échéant)
- [ ] La documentation est mise à jour si nécessaire
- [ ] Aucun warning ESLint
- [ ] Code formaté avec Prettier
- [ ] Commits atomiques avec des messages clairs

## Structure des Commits

Utilisez des messages de commit descriptifs :

```
type(scope): description courte

Description détaillée si nécessaire

Fixes #issue_number
```

Types :
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation uniquement
- `style`: Formatage, point-virgules manquants, etc.
- `refactor`: Refactoring du code
- `test`: Ajout de tests
- `chore`: Tâches de maintenance

Exemples :
```
feat(phone): add support for Japanese phone numbers
fix(email): correct domain validation regex
docs(readme): update installation instructions
```

## Standards de Développement

### JavaScript

- Utilisez ES6+ features
- Préférez `const` et `let` à `var`
- Utilisez les arrow functions quand approprié
- Écrivez des fonctions pures quand possible
- Évitez les effets de bord

### CSS

- Utilisez des variables CSS pour les couleurs et espacements
- Suivez la méthodologie BEM pour les classes
- Assurez-vous de la compatibilité mobile
- Testez sur différents navigateurs

### Accessibilité

- Assurez-vous que le site est accessible (WCAG 2.1 niveau AA)
- Utilisez des labels appropriés
- Testez avec un lecteur d'écran
- Maintenez un bon contraste de couleurs

### Performance

- Optimisez les images
- Minimisez les requêtes réseau
- Utilisez la mise en cache appropriée
- Évitez les opérations coûteuses

## Tests

Bien que les tests ne soient pas encore implémentés, les futures contributions devront inclure :

- Tests unitaires pour les fonctions utilitaires
- Tests d'intégration pour les générateurs
- Tests E2E pour les interactions utilisateur

## Documentation

- Mettez à jour le README si vous ajoutez des fonctionnalités
- Documentez les fonctions complexes avec JSDoc
- Incluez des exemples d'utilisation
- Mettez à jour le CHANGELOG

## Questions ?

N'hésitez pas à ouvrir une issue pour poser des questions ou demander des clarifications.

## Remerciements

Merci à tous les contributeurs qui aident à améliorer ce projet !

---

**Note** : Ces directives peuvent évoluer. Consultez toujours la version la plus récente avant de contribuer.
