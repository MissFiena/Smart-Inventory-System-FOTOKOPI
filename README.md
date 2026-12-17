# 🗂️ Smart Inventory: Inventory & Stock Tracking System for Fotokopi

> A web-based inventory management system developed for Fotokopi to manage stock efficiently and systematically.

![Version](https://img.shields.io/badge/Version-1.1.0-blue)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Course](https://img.shields.io/badge/Course-DES3073-green)

---

## 👥 Group Members & Assigned SCM Roles

| Full Name | Matric Number | SCM Role | Core Responsibilities |
| :--- | :--- | :--- | :--- |
| MUHAMMAD ISMAIL AZIM BIN ROZMI | D20231106421 | Project Manager (PM) | Timeline, CCB facilitation, CSA lifecycle tracking, report consolidation & QA checks |
| SHAFIENA BINTI USRI | D20231106426 | Configuration Manager | Repo setup, 3-tier branch architecture, CI Register, baselines, CSA report & traceability |
| MIZA NAFISAH BINTI IMRAN | D20231106429 | Lead Developer | Codebase check-in/out, PR implementation (CR-001 to CR-003), merge conflict resolution |
| MUHAMMAD RAFIF BIN MOHD FADZLI | D20231106396 | QA Lead | CI/CD pipeline automation, integration testing in Controlled branch, verification sign-offs |
| FARAH NABILA | D20231106387 | System / Security Architect | Architecture artifacts, 4D impact analyses (Cost/Schedule/Risk/Function), CCB review |

---

## 📌 Project Description

The **Fotokopi Smart Inventory System** is a web-based platform designed to help Fotokopi manage inventory operations efficiently. The system supports:
- Stock monitoring & tracking
- Stock check-in and check-out
- Expiry tracking & waste/loss recording
- Dashboard reporting & notifications
- Smart inventory analysis & health scoring

---

## ✨ Core Features

- **Role-Based Access Control:** Separate Admin and Staff views enforced via middleware and `roles_config.json`.
- **Product & Batch Management:** Full CRUD operations with SKU/category filtering and stock batch tracking.
- **Check-In / Check-Out & Auto Stock Updates:** Real-time stock level adjustments with negative-stock prevention.
- **Expiry Reminders & Waste Logging:** Scheduled checks (`CheckExpiryReminders`) and loss/waste tracking.
- **Dashboard & Reports:** Live low-stock/overstock alerts, transaction history, and inventory summary reports.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| Frontend | HTML, CSS, JavaScript, Tailwind CSS, Vite |
| Backend | PHP (Laravel Framework) |
| Database | MySQL |
| Testing | PHPUnit, Python (`pytest`) |
| Containerization | Docker |
| Version Control | Git & GitHub |

---

## 🌿 Branching Strategy & SCM Workflow

This repository follows a 3-tier branching model:
- `main` — Protected production branch containing verified baselines (`v1.0.0-req`, `v1.0.0-des`, `v1.0.0-prod`).
- `develop` — Controlled integration branch where approved changes are merged and tested.
- `feature/*` — Working branches for individual modules and Change Requests (`CR-001` through `CR-004`).

All merges into `develop` and `main` require a Pull Request (PR), automated CI checks, and peer review.

---

## 📄 Project Documentation

| Category | Document |
| :--- | :--- |
| Requirements | [SRS v1.1](docs/req/SRS_Fotokopi_v1.1.pdf) · [User Stories](docs/req/User_Stories_Fotokopi.md) |
| Design | [SDD v1.0](docs/design/SDD_Fotokopi_v1.0.md) · [ERD](docs/design/ERD_Fotokopi.png) · [Architecture](docs/design/System_Architecture.png) · [UML](docs/design/UML_Fotokopi.png) |
| QA | [Test Report v1.0](docs/qa/Test_Report_v1.0.md) · [Test Report v1.1.0](docs/qa/Test_Report_v1.1.0.md) |
| SCM | [CI Register](docs/scm/CI_Register.md) · [CSA Report v1.1.0](docs/scm/CSA_Report_v1.1.0.md) · [Release Notes](docs/RELEASE_NOTES.md) |

---

## 📂 Repository Structure

- `app/` — Laravel controllers, models (`Product`, `StockBatch`, `Transaction`, `User`, `WasteLog`), middleware, and console commands (`CheckExpiryReminders`)
- `config/` — Application, database, `app_config.yaml`, and `roles_config.json` configurations
- `database/` — Migrations, factories, and seeders (`ProductSeeder`, `UserSeeder`)
- `docs/` — Requirements, design diagrams, QA reports, and SCM artifacts
- `src/` — Python services (`auth_service.py`, `stock_manager.py`)
- `tests/` — PHPUnit feature/unit tests and `test_fotokopi_suite.py`

---

## 🚀 Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/missfiena/smart-inventory-system-fotokopi.git](https://github.com/missfiena/smart-inventory-system-fotokopi.git)
   cd smart-inventory-system-fotokopi
   ```
2. **Install dependencies**
   ```bash
   composer install
   npm install
   ```
3. **Configure environment**
   ```bash
   cp .env.example .env
   php artisan key:generate
   ```
4. **Run migrations and seeders**
   ```bash
   php artisan migrate --seed
   ```
5. **Start the development servers**
   ```bash
   php artisan serve
   npm run dev
   ```

---

## ⚙️ CI/CD & Quality Assurance

Automated tests run on pull requests and pushes to controlled branches, validating:
- Core stock management and authentication logic (`tests/
