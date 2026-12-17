# QA Test Results Report — Smart Inventory System for Fotokopi (v1.1.0)

| Field | Value |
|---|---|
| CI ID | CI-TST-02 |
| Version | 1.1.0 (supersedes 1.0.0) |
| Baseline | v1.1.0-prod |
| Prepared by | Muhammad Rafif bin Mohd Fadzli (QA Lead) |
| Reviewed by | Shafiena binti Usri (Configuration Manager) |
| Date | 17/12/2026 |
| Related CI | CI-TST-01 — `tests/test_fotokopi_suite.py` (v1.1.0) |

---

## 1. Purpose

This report records the actual execution results of the test suite CI-TST-01 for two baselines:

- `v1.0.0-prod` — the frozen product baseline before any change request (regression reference).
- `v1.1.0-prod` — the product baseline after CR-001, CR-002 and CR-003 were implemented.

It replaces the v1.0.0 report, which was committed with result placeholders (`<PASS/FAIL>`) still unfilled. That gap was found during the CM audit on 17/12/2026 and is recorded in the CSA Report v1.1.0.

## 2. Test Environment

| Item | Value |
|---|---|
| Runner | GitHub Actions `ubuntu-latest` (workflow `ci_fotokopi.yml`) |
| Python | 3.11 (actions/setup-python@v5) |
| Tools | pytest, flake8, pyyaml |
| Command | `pytest -v` |
| Trigger | every push and pull request to `develop` and `main` |

## 3. Summary of Results

| Baseline | Tests run | Passed | Failed | Result |
|---|---|---|---|---|
| v1.0.0-prod (commit 32d0e41) | 32 | 32 | 0 | PASS |
| v1.1.0-prod | 39 | 39 | 0 | PASS |

The 7 extra tests in v1.1.0 are the CR regression tests (Section 5.3).

## 4. Pipeline Evidence

| Item | Value |
|---|---|
| Total workflow runs (as of 17/12/2026) | 47 |
| Successful runs | 43 |
| Failed runs | 4 — runs #16 to #19, all on PR #18 (CR-001 hotfix) |
| Action taken | Lead Developer fixed the salted SHA-256 digests (commit 9aa5158); the next run passed before PR #18 was merged |

## 5. Test Cases & Results

### 5.1 Part A — Configuration Item Audit (20 tests)

| TC ID | Test | Expected | v1.0.0 | v1.1.0 |
|---|---|---|---|---|
| TC-A01 | `test_ci_file_exists` × 16 (auth controllers, LoginRequest, routes, Product/Transaction controllers, models, AdminMiddleware, seeders, `.env.example`, `config/app.php`, `config/auth.php`) | All files present | PASS (16/16) | PASS (16/16) |
| TC-A02 | `test_migration_exists_for_table` × 4 (users, products, transactions, stock_batches) | Migration found for each table | PASS (4/4) | PASS (4/4) |

### 5.2 Part B — Business Rules (12 tests)

| TC ID | Module | Test | Expected | v1.0.0 | v1.1.0 |
|---|---|---|---|---|---|
| TC-B01 | Auth | `test_login_success` | Valid credentials create a session | PASS | PASS |
| TC-B02 | Auth | `test_login_wrong_password` | Wrong password rejected | PASS | PASS |
| TC-B03 | Auth | `test_login_unknown_user` | Unknown user rejected | PASS | PASS |
| TC-B04 | Auth | `test_logout_clears_session` | Session cleared | PASS | PASS |
| TC-B05 | Inventory | `test_add_stock` | Stock increases | PASS | PASS |
| TC-B06 | Inventory | `test_add_stock_rejects_zero_or_negative` | Zero/negative rejected | PASS | PASS |
| TC-B07 | Inventory | `test_deduct_stock_on_print_job` | Stock deducted per job | PASS | PASS |
| TC-B08 | Inventory | `test_stock_cannot_go_negative` | Deduction blocked below 0 | PASS | PASS |
| TC-B09 | Inventory | `test_low_stock_alert` | Alert at or below minimum | PASS | PASS |
| TC-B10 | Roles | `test_admin_can_delete_item` | Admin allowed | PASS | PASS |
| TC-B11 | Roles | `test_staff_cannot_delete_item` | Staff blocked | PASS | PASS |
| TC-B12 | Roles | `test_staff_can_record_transaction` | Staff allowed | PASS | PASS |

### 5.3 Part C — Change Request Regression Tests (7 tests, new in v1.1.0)

| TC ID | CR | Test | Expected | v1.1.0 |
|---|---|---|---|---|
| TC-C01 | CR-001 | `test_cr001_authentication_whitespace_and_casing` | "  Counter_Staff  " (spaces, mixed case) logs in as OPERATOR, version 1.0.1 | PASS |
| TC-C02 | CR-001 | `test_cr001_authentication_invalid_password` | Wrong password rejected with an error | PASS |
| TC-C03 | CR-002 | `test_cr002_generate_pdf_inventory_report` | A4 PDF report generated (status SUCCESS) | PASS |
| TC-C04 | CR-002 | `test_cr002_generate_receipt_qr` | QR payload holds transaction ID and amount | PASS |
| TC-C05 | CR-003 | `test_cr003_schema_has_composite_indexes` | Both composite indexes in schema | PASS |
| TC-C06 | CR-003 | `test_cr003_cached_lookup_returns_same_row` | Cached read equals DB read | PASS |
| TC-C07 | CR-003 | `test_cr003_cache_invalidated_on_stock_update` | No stale stock after update | PASS |

## 6. Defects and Notes

| No. | Finding | Status |
|---|---|---|
| D-01 | v1.0.0 report committed with unfilled result placeholders | Closed by this report (v1.1.0) |
| D-02 | 4 pipeline failures on PR #18 before merge | Closed (fixed in 9aa5158) |

## 7. QA Sign-off

All 39 tests pass on `develop` and `main`. QA recommends the Full CCB to keep the `v1.1.0-prod` product baseline.

| Role | Name | Date |
|---|---|---|
| QA Lead | Muhammad Rafif bin Mohd Fadzli | 17/12/2026 |
| Configuration Manager | Shafiena binti Usri | 17/12/2026 |
