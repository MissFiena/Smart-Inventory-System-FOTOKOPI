# Software Design Documentation (SDD)

**DEQ3093: Software Configuration Management**
**Smart Inventory System for Fotokopi — Group A (Group 4)**

| No. | Name | Matric Number | Role |
|---|---|---|---|
| 1 | Muhammad Ismail Azim bin Rozmi | D20231106421 | Project Manager (PM) |
| 2 | Miza Nafisah binti Imran | D20231106429 | Lead Developer |
| 3 | Muhammad Rafif bin Mohd Fadzli | D20231106396 | QA Lead |
| 4 | Farah Nabila | D20231106387 | System / Security Architect |
| 5 | Shafiena binti Usri | D20231106426 | Configuration Manager |

**Lecturer:** Ts. Dr. Mohamad Nizam Adhaa bin Kamarudin

---

## Revision History & Document Approval

Software Design Documentation – Smart Inventory System for Fotokopi

| Document control | Value |
|---|---|
| Configuration item | CI-DES-04 (`docs/design/SDD_Fotokopi_v1.0.md`) / Version 1.0.0 |
| Design owner | Farah Nabila binti Shamsul Anuar, System / Security Architect |
| Status and date | Draft for group review, 9 December 2026 |
| Source and target | CI-REQ-01 SRS v1.0 / Design baseline v1.0.0-des |

### Revision History

| Version | Author | Revision details |
|---|---|---|
| 1.0 | Farah | Initial SDD derived from the repository source code (Laravel migrations, models, controllers and routes) and the README requirements. |

### Document Approval

| Role / reviewer | Status | Date |
|---|---|---|
| System / Security Architect – Farah | Approved | 9/12/2026 |
| Configuration Manager – Shafiena | | |

---

## 1.0 Purpose and Release Boundary

The Smart Inventory System for Fotokopi keeps track of the supplies a photocopy shop depends on such as paper, toner and binding materials. Staff record stock arriving in batches, issue stock to the counter and log items that are damaged, expired or lost. The dashboard, alerts and reports then show what needs to be reordered. This document describes the design of the locally hosted web application for release 1.0.0. The system has two account types, admin and staff, and seed data supplies one of each.

### 1.1 Scope decisions for review

The README lists MySQL on XAMPP as the database, while `.env.example` defaults to SQLite. This design uses SQLite for development and for the CI pipeline, and MySQL for the shop server. The Laravel migrations work on both, so no schema change is needed between environments.

Three requirements are only partly covered in release 1.0.0. FR012 (manage supplier details) has no supplier table yet. FR004 and QR011 (audit log) are covered for stock movements by the transactions table, but logins and profile changes are not logged. FR025–FR027 (health score, usage prediction and restock suggestion) are calculated in the Product model rather than stored. The group should confirm these limits before the design baseline is tagged.

The following are outside release 1.0.0: QR code generation for paper reams (candidate CR-002), IoT sensors on photocopier trays (CR-004, to be rejected or deferred), email and SMS notifications, and online ordering from suppliers. The CI Register currently lists Python file paths for CI-SRC-01 to CI-TST-01. The design below refers to the Laravel paths that exist in the repository. The Configuration Manager should align the register with these paths before v1.0.0-prod is tagged.

---

## 2.0 System Architecture

The system is a single Laravel 13 application on PHP 8.3 that follows the Model–View–Controller pattern. Blade templates render each page on the server, so the browser receives finished HTML and posts forms back to the same application. Eloquent models handle every database read and write. A scheduled Artisan command checks for expiring stock once a day.

![System architecture (CI-DES-01)](System_Architecture.png)

*Figure 1. System architecture (CI-DES-01: `docs/design/System_Architecture.png`)*

### How a stock check-out reaches the database

A staff member opens the check-out form, selects a product and enters a quantity. The auth middleware confirms that the session belongs to a signed-in user. TransactionController validates the input and compares the quantity with the product's available stock, which is the sum of unexpired batches. If there is enough stock, a database transaction takes quantity from the batches with the earliest expiry date first (FIFO) and uses batches without an expiry date last. It then writes one row to the transactions table. The user returns to the dashboard with a confirmation message. If stock is insufficient, the form reopens with an error and nothing is saved.

| Component | Responsibility |
|---|---|
| Browser UI (Blade views) | Shows the sign-in page, dashboard, product list, check-in and check-out forms, alerts, waste log and reports. Blade escapes all user-entered text before display. |
| Routes and middleware | `routes/web.php` groups every page behind the auth middleware. AdminMiddleware blocks non-admin users from admin-only routes and redirects them to the dashboard. |
| Controllers | ProductController, TransactionController, WasteLogController, AlertController, ReportController and DashboardController validate requests, apply business rules and choose the view. |
| Eloquent models | User, Product, StockBatch, Transaction and WasteLog map to tables and hold shared logic such as available stock, product status, quality score and days until stockout. |
| Database | SQLite in development and CI, MySQL on the shop server. Foreign keys cascade on delete. Indexes on stock_batches speed up stock and expiry queries. |
| Scheduler and configuration | `inventory:check-expiry` runs daily at 08:00 and lists items expiring within 7 days. Settings come from `.env` and `config/*.php`. Roles and permissions are documented in `config/roles_config.json` (CI-CFG-02). |

---

## 3.0 Use Cases and Screen Behaviour

![Use case diagram (CI-DES-03)](UML_Fotokopi.png)

*Figure 2. Use case diagram (CI-DES-03: `docs/design/UML_Fotokopi.png`)*

The system has two main actors: Admin and Staff. Both roles can perform common stock activities, while product administration and stock reports are restricted to Admin.

| Screen | Interaction and outcome |
|---|---|
| Sign in | A seeded user enters email and password. On success the dashboard opens. Wrong credentials show one general error message that does not reveal which field was wrong. |
| Dashboard | Shows total active products, low-stock count, today's check-ins, batches expiring soon and today's transactions for both roles. |
| Products | Lists active products 15 per page, newest first, with search by name and filter by category. Admin also sees Add, Edit and Delete buttons. |
| Stock check-in | The user selects a product and enters quantity (minimum 1), an optional expiry date (today or later) and notes. A new stock batch and a check_in transaction are saved together. |
| Stock check-out | The user selects a product, quantity and type (normal use or waste). Stock is taken FIFO by expiry. A quantity above available stock is rejected with an error. |
| Waste and loss | The user records the quantity and reason (expired, damaged, lost or other). Stock is reduced and the entry appears in the waste summary. |
| Alerts | Lists low-stock, out-of-stock and near-expiry items. AlertController also queries expired batches but does not pass them to the view yet (known issue). |
| Reports (admin) | Admin chooses a date range (default: this month) to see all transactions, the five most-used products and loss analysis. |
| Sign out | Ends the session and returns the user to the sign-in page. |

---

## 4.0 Entity–Relationship Diagram (ERD)

![ERD (CI-DES-02)](ERD_Fotokopi.png)

*Figure 3. ERD (CI-DES-02: `docs/design/ERD_Fotokopi.png`)*

One user records many transactions and many waste logs. One product has many stock batches, transactions and waste logs. Each batch, transaction and waste log belongs to exactly one product, and deleting a product removes its dependent rows (cascade).

| Table | Fields and constraints |
|---|---|
| users | id PK, name, email UNIQUE, password (bcrypt hash), role ENUM(admin, staff) default staff, email_verified_at, remember_token, timestamps. |
| products | id PK, name, sku UNIQUE nullable, category, unit, current_stock default 0, min_stock default 5 (low-stock trigger), expiry_date nullable, description, is_active default true, timestamps. |
| stock_batches | id PK, product_id FK → products.id (cascade), initial_quantity, remaining_quantity default 0, expiry_date nullable (packaging and paper do not expire), notes, timestamps. Indexes on (product_id, expiry_date) and remaining_quantity. |
| transactions | id PK, product_id FK → products.id, user_id FK → users.id (both cascade), type ENUM(check_in, check_out, waste, loss), quantity, notes, timestamps. |
| waste_logs | id PK, product_id FK → products.id, user_id FK → users.id (both cascade), reason ENUM(expired, damaged, lost, other), quantity, notes, timestamps. |

### Stock integrity and concurrent check-outs

Available stock is calculated from stock_batches, not from products.current_stock, so batches are the single source of truth. The current_stock column remains for compatibility and should not be used in new code.

In the current code the stock check runs before the database transaction starts. If two staff members check out the last units at the same moment, both requests could pass the check. The proposed fix is to repeat the check inside the transaction and lock the product's batch rows (`lockForUpdate`). This also supports QR012, which forbids negative stock. The fix should be raised as a change request after the product baseline.

---

## 5.0 Routes and Security Design

All routes below return HTML pages and require a signed-in session. An unauthenticated request is redirected to the sign-in page. A staff request to an admin-only route is redirected to the dashboard with an access-denied message. Invalid form input returns the user to the form with field errors.

| Route | Access | Checks and outcome |
|---|---|---|
| GET /dashboard | Admin, staff | Shows stock summary and recent activity. |
| /products (resource) | View: all<br>Change: admin | List, search, filter and view batches. Create, update and delete should be admin only (see finding S-1). |
| GET\|POST /check-in | Admin, staff | Validates product exists, quantity ≥ 1, expiry today or later. Saves batch and transaction in one database transaction. |
| GET\|POST /check-out | Admin, staff | Validates quantity ≥ 1 and type. Rejects quantity above available stock. Consumes batches FIFO. |
| GET /transactions | Admin, staff | Shows transaction history, newest first. |
| GET /alerts | Admin, staff | Low, out-of-stock and near-expiry lists. |
| GET\|POST /waste | Admin, staff | Records waste or loss with reason. Summary should be admin only (QR015, finding S-2). |
| GET /reports | Admin | Protected by the admin middleware. Date-range report of transactions, top products and losses. |

### Credential and input handling

Laravel Breeze handles sign-in. Passwords are stored as bcrypt hashes and never written to logs or pages. The session ID is regenerated after sign-in, and every POST form carries a CSRF token. Controllers validate field types, ranges and lengths on the server. Eloquent binds query parameters, which prevents SQL injection, and Blade escapes output, which prevents stored script injection.

### Security findings for the CCB

**S-1.** ProductController has no server-side admin check. The Add, Edit and Delete buttons are hidden from staff in the Blade view, but a staff user could still send the request directly. Proposed fix: apply the admin middleware to the create, store, edit, update and destroy actions. This enforces QR002.

**S-2.** QR015 states that the waste and loss summary is for admin only, but the /waste page is open to both roles. Proposed fix: keep recording open to staff and move the summary view behind the admin middleware.

Both findings should be logged as change requests in GitHub Issues and assessed by the CCB, since they change behaviour after the product baseline.

---

## 6.0 Traceability and Verification

The following are planned PHPUnit feature tests in `tests/Feature`. Each test name begins with its requirement ID. Actual results belong in the QA test report and the v1.1.0 CSA Report.

| Requirement | Planned tests and expected behaviour |
|---|---|
| FR001 / QR001 | FR001 valid login opens dashboard. FR001 wrong password stays on sign-in. QR001 guest request to /dashboard redirects to sign-in. (Breeze AuthenticationTest already exists.) |
| FR002 | FR002 password reset link can be requested and used. (Breeze PasswordResetTest already exists.) |
| FR003 / QR002 | FR003 staff request to /reports redirects with access denied. QR002 staff cannot create, update or delete a product (fails until S-1 is fixed). |
| FR005–FR011 | FR005 admin creates products. FR006 admin updates product. FR007 admin deletes product. FR010 search by name returns matches. FR011 category filter returns only that category. |
| FR013 / QR005 | FR013 check-in creates one batch and one check_in transaction. FR013 past expiry date is rejected. |
| FR014 / FR015 / QR012 | FR014 check-out takes the earliest-expiry batch first. FR014 quantity above stock is rejected. QR012 stock never becomes negative. |
| FR016–FR018 | FR016 dashboard loads for both roles. FR017 product at or below min_stock appears in low-stock alerts. |
| FR019 / FR020 | FR019 admin report shows only transactions within the date range. FR020 history lists newest first. |
| FR021 / FR022 | FR021 inventory:check-expiry lists batches expiring within 7 days. |
| FR023 / FR024 | FR023 waste entry reduces stock and records the reason. FR024 summary totals match recorded entries. |

### Quality requirements and release evidence

QR004, QR007 and QR014: seed 1,000 products with batches, then time login, dashboard load and a one-month report on the shop computer. Targets are 3, 3 and 5 seconds. Record the machine, browser and repeat timings before approving the product baseline.

Pipeline: `.github/workflows/ci.yml` should run on pull requests and pushes to main and develop. Because the application is PHP, the workflow should set up PHP 8.3, run composer install, copy `.env.example`, generate the app key and run `php artisan test` on SQLite. It should also check that `config/roles_config.json` is valid JSON. Merges to develop and main require a passing run.

Change requests after v1.0.0-prod: CR-001 session or login defect (users, auth controllers), CR-002 QR code for paper reams (products, new field and screen), CR-003 query performance (the stock value is recalculated several times per product on list pages, so the plan is to load batch totals once per page with `withSum` and keep the existing indexes), and CR-004 IoT tray sensors (deferred). Each approved CR updates this SDD to version 1.1.0 where its design changes.

---

**Source:** Smart Inventory Fotokopi Project Team. (2026). *Smart Inventory: Inventory & stock tracking system for Fotokopi* [Source code and README]. GitHub repository smart-inventory-system-fotokopi.
