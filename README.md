
# QA Projet - Restful Booker | Playwright + Postman + Jira + Xray

Projet personnel réalisé en autonomie — Tests manuels et automatisés sur Restful Booker (UI + API).

## Outils utilisés

- **Jira** — Gestion de projet (Epic, User Stories, Bugs)
- **Xray** — Gestion des tests (Test Plans, Tests, Exécutions manuelles)
- **Playwright + Python** — Automatisation des tests UI
- **Postman** — Tests de l'API REST
- **Site testé (UI)** — [automationintesting.online](https://automationintesting.online)
- **API testée** — [restful-booker.herokuapp.com](https://restful-booker.herokuapp.com/apidoc/)

## Structure du projet

```
QA-projet-restful-booker/
├── pages/
│   └── admin_page.py       # Page Object - page admin
├── tests/
│   └── test_admin.py       # Tests automatisés UI (connexion admin)
├── postman/
│   └── collection.json     # Collection Postman exportée
├── Jira-Xray-Screenshots/
│   ├── jira/               # Captures Backlog, User Stories, Bugs
│   └── xray/               # Captures Test Plan, Tests, Exécutions
├── conftest.py             # Configuration Playwright (base_url)
└── pytest.ini              # Configuration pytest
```

## Tests automatisés (Playwright)

| Test | Scénario |
|------|----------|
| `test_connexion_admin_valide` | Connexion avec admin/password → accès au dashboard admin |
| `test_connexion_admin_invalide` | Mauvais mot de passe → message d'erreur affiché |

Lancer les tests :

```bash
pytest tests -v
```

## Tests API (Postman)

| Requête | Scénario |
|---------|----------|
| `POST /booking` | Créer une réservation → status 200 + bookingid retourné |
| `GET /booking/{id}` | Récupérer une réservation → status 200 + données correctes |

## Captures Postman

Les captures des scripts de test Postman sont disponibles dans le dossier [`postman/`](./postman).

- Scripts de test (assertions sur status code et body)
- Résultats des requêtes GET et POST

## Captures Jira / Xray

Les captures d'écran du travail réalisé sur Jira et Xray sont disponibles dans le dossier [`Jira-Xray-Screenshots/`](./Jira-Xray-Screenshots).

- `jira/` — Backlog, Epic, User Stories, Bugs
- `xray/` — Test Plan, Tests Xray, Exécutions
