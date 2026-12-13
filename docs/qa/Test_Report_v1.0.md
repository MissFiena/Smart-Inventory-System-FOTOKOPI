# QA Test Results Report — Smart Inventory System for Fotokopi

| Field | Value |
|---|---|
| CI ID | CI-TST-02 |
| Version | 1.0.0 |
| Baseline | v1.0.0-prod |
| Prepared by | Rafif (QA Lead) |
| Reviewed by | Shafiena binti Usri (Configuration Manager) |
| Date | 13/12/2026 |
| Related CI | CI-TST-01 — `tests/test_fotokopi_suite.py` |

---

## 1. Purpose

This report records the execution results of the test suite CI-TST-01 against the product baseline candidate `v1.0.0-prod`. It is the QA sign-off required by the Full CCB before the product baseline tag is created on `main`.

## 2. Scope

| CI under test | Description |
|---|---|
| CI-SRC-01 | User Authentication & Session Module |
| CI-SRC-02 | Inventory Stock & Copy/Print Tracking Module |
| CI-SRC-03 | Database Schema & Seed Script |
| CI-CFG-01 | Application & Environment Settings |
| CI-CFG-02 | System Permissions & Role Config |

## 3. Test Environment

| Item | Value |
|---|---|
| OS | Windows |
| Python | `<isi: python --version>` |
| pytest | `<isi: pytest --version>` |
| Branch | develop |
| Commit | `<isi: git rev-parse --short HEAD>` |
| Command | `pytest tests/test_fotokopi_suite.py -v` |

## 4. Test Approach

The suite has two parts:

- **Part A — Configuration item audit (20 tests):** checks that every source, schema and configuration file of the baseline exists in the repository, and that a migration exists for each core table (physical configuration audit).
- **Part B — Business-rule tests (12 tests):** checks the authentication, inventory and role rules from the requirements against a reference model.

## 5. Test Cases & Results

### Part A — Configuration Item Audit

| TC ID | Test | Expected | Result |
|---|---|---|---|
| TC-A01 | `test_ci_file_exists` (16 files: auth, inventory, middleware, seeders, config, routes) | All files present | `<PASS/FAIL>` |
| TC-A02 | `test_migration_exists_for_table` (users, products, transactions, stock_batches) | Migration found for each table | `<PASS/FAIL>` |

### Part B — Business Rules

| TC ID | Module | Test | Expected | Result |
|---|---|---|---|---|
| TC-B01 | Auth | `test_login_success` | Valid credentials log in and create session | `<PASS/FAIL>` |
| TC-B02 | Auth | `test_login_wrong_password` | Login rejected, no session | `<PASS/FAIL>` |
| TC-B03 | Auth | `test_login_unknown_user` | Login rejected | `<PASS/FAIL>` |
| TC-B04 | Auth | `test_logout_clears_session` | Session cleared | `<PASS/FAIL>` |
| TC-B05 | Inventory | `test_add_stock` | Stock increases by quantity | `<PASS/FAIL>` |
| TC-B06 | Inventory | `test_add_stock_rejects_zero_or_negative` | Error raised | `<PASS/FAIL>` |
| TC-B07 | Inventory | `test_deduct_stock_on_print_job` | Stock reduced after copy/print | `<PASS/FAIL>` |
| TC-B08 | Inventory | `test_stock_cannot_go_negative` | Error raised | `<PASS/FAIL>` |
| TC-B09 | Inventory | `test_low_stock_alert` | Item flagged as low stock | `<PASS/FAIL>` |
| TC-B10 | Roles | `test_admin_can_delete_item` | Admin has delete permission | `<PASS/FAIL>` |
| TC-B11 | Roles | `test_staff_cannot_delete_item` | Staff denied delete permission | `<PASS/FAIL>` |
| TC-B12 | Roles | `test_staff_can_record_transaction` | Staff can record transaction | `<PASS/FAIL>` |

## 6. Summary

| Total | Passed | Failed |
|---|---|---|
| 32 | `<isi>` | `<isi>` |

Evidence: screenshot of the pytest output is attached as `docs/qa/evidence_v1.0.png`.

## 7. Defects & Findings

| ID | Finding | Severity | Action |
|---|---|---|---|
| QA-F01 | CI Register paths for CI-SRC-01, CI-SRC-02, CI-SRC-03, CI-CFG-01 and CI-CFG-02 point to Python/YAML/JSON files, but the implemented system is Laravel (PHP). | Medium | Raised to CM to align register paths with the repository. |
| `<tambah kalau ada test FAIL>` | | | |

## 8. QA Sign-off

Based on the results above, QA **`<approves / does not approve>`** the product baseline `v1.0.0-prod` for tagging on `main`.

| Role | Name | Signature | Date |
|---|---|---|---|
| QA Lead | Rafif | | |
