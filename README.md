# pocket
# 💼 Pocket

Pocket est une plateforme de portefeuille numérique (fintech) permettant aux utilisateurs de gérer leur argent, d’effectuer des transferts et de suivre leurs transactions en toute sécurité.

> **Statut actuel** : Backend en développement — API REST avec FastAPI et PostgreSQL.

---

## 🧱 Stack technique

- **Langage** : Python 3.13
- **Framework** : FastAPI
- **Base de données** : PostgreSQL 15 (via Homebrew)
- **ORM** : SQLAlchemy
- **Migrations** : Alembic
- **Authentification** : (à venir) JWT + Argon2
- **Architecture** : inspirée de la Clean Architecture (Domain-Driven Design)

---

## 🚀 Fonctionnalités actuelles (MVP)

- [x] API REST opérationnelle
- [x] CRUD utilisateurs (`POST /users/`)
- [x] Validation des données avec Pydantic
- [x] Hachage sécurisé des mots de passe (Argon2)
- [x] Gestion des erreurs (doublons, validation)
- [x] Migrations de base de données avec Alembic
- [x] Architecture modulaire prête pour l’extension

---