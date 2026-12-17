# Configuration Status Accounting (CSA) Report — v1.1.0

| Field | Value |
|---|---|
| System | Smart Inventory System for Fotokopi |
| Repository | https://github.com/MissFiena/Smart-Inventory-System-FOTOKOPI |
| Report version | 1.1.0 |
| Baseline reported | v1.1.0-prod |
| Prepared by | Shafiena binti Usri (Configuration Manager) |
| Reviewed by | Muhammad Ismail Azim bin Rozmi (PM / CCB Chair) |
| Date | 17/12/2026 |
| CSA database | GitHub Projects board "Smart-Inventory-FOTOKOPI – SCM CSA BOARD" (Submitted → Evaluated → Decided → Implemented → Verified → Closed) |

---

## 1. Purpose

This report gives the status of every configuration item (CI), baseline and change request (CR) at version v1.1.0. It also gives the end-to-end traceability from requirement to change request and the evidence that the CI/CD pipeline verified each change.

## 2. Baseline Status

| Tag | Baseline | Commit | Branch | Date | Contents |
|---|---|---|---|---|---|
| v1.0.0-req | Requirement | 1112e61 (PR #6) | develop | 13/12/2026 | CI-REQ-01, CI-REQ-02 |
| v1.0.0-des | Design | 5b98cb7 (PR #10) | develop | 14/12/2026 | v1.0.0-req + CI-DES-01 to CI-DES-04, CI-CFG-02 |
| v1.0.0-prod | Product | 32d0e41 (PR #13) | main | 16/12/2026 | All 13 CIs at 1.0.0 + pipeline |
| v1.1.0-prod | Product (post-CR) | merge of the release PR into main | main | 17/12/2026 | CR-001, CR-002, CR-003 applied |

Note: `v1.0.0-req` and `v1.0.0-des` were first created on the same commit (93812e9, PR #11). The CM re-pointed them on 17/12/2026 to the merge that completed each baseline, so the two baselines are separate in the history.

## 3. Configuration Item Status Summary

| CI ID | CI name | Path | v1.0.0-prod | v1.1.0-prod | Changed by | Status |
|---|---|---|---|---|---|---|
| CI-REQ-01 | SRS | docs/req/SRS_Fotokopi_v1.1.pdf | 1.0.0 | 1.1.0 | CR-002 (FR-13, FR-14) + full export | Updated |
| CI-REQ-02 | User Stories | docs/req/User_Stories_Fotokopi.md | 1.0.0 | 1.0.0 | — | Baselined |
| CI-DES-01 | System Architecture | docs/design/System_Architecture.png | 1.0.0 | 1.0.0 | — | Baselined |
| CI-DES-02 | ERD | docs/design/ERD_Fotokopi.png | 1.0.0 | 1.0.0 | — | Baselined |
| CI-DES-03 | UML Use Case & Sequence | docs/design/UML_Fotokopi.png | 1.0.0 | 1.0.0 | — | Baselined |
| CI-DES-04 | SDD | docs/design/SDD_Fotokopi_v1.0.md | 1.0.0 | 1.0.0 | — | Baselined |
| CI-SRC-01 | Auth & Session Module | src/auth/auth_service.py | 1.0.0 | 1.0.1 | CR-001 | Updated |
| CI-SRC-02 | Inventory Stock Module | src/inventory/stock_manager.py | 1.0.0 | 1.1.0 | CR-002, CR-003 | Updated |
| CI-SRC-03 | Database Schema | db/schema_fotokopi.sql | 1.0.0 | 1.1.0 | CR-003 | Updated |
| CI-CFG-01 | App & Environment Settings | config/app_config.yaml | 1.0.0 | 1.1.0 | CR-002, CR-003 | Updated |
| CI-CFG-02 | Roles & Permissions | config/roles_config.json | 1.0.0 | 1.0.0 | — | Baselined |
| CI-TST-01 | Test Suite | tests/test_fotokopi_suite.py | 1.0.0 | 1.1.0 | CR-001/002/003 tests | Updated |
| CI-TST-02 | QA Test Report | docs/qa/Test_Report_v1.1.0.md | 1.0.0 | 1.1.0 | Real results recorded | Updated |

Totals: 13 CIs — 7 updated, 6 unchanged.

## 4. Change Request Log

| CR | Issue | Title | Requester | Submitted | Priority | Approval | Decision | Branch / PR | Final status |
|---|---|---|---|---|---|---|---|---|---|
| CR-001 | #14 | Login rejects valid credentials | Rafif (QA Lead) | 16/12/2026 | P1 Critical | Full CCB vote | Approved 5/5 | hotfix/cr-001-login-auth-bug → PR #18 | Closed |
| CR-002 | #15 | PDF inventory export & QR receipt | Ismail (PM, for café owner) | 16/12/2026 | As in #15 | Full CCB vote | Approved | feature/cr-002-pdf-qr-export → PR #20 (reverted by #22), re-done in #23, #24 | Closed |
| CR-003 | #16 | Query optimisation & caching | Farah (Architect) | 16/12/2026 | P3 | PM fast-track (Tier 1) | Approved | feature/cr-003-query-cache-optimization → PR #19 (reverted by #21), re-done in #23, #24, #25 | Closed |
| CR-004 | #17 | AI CCTV paper stock estimation | External vendor | 16/12/2026 | P4 | Full CCB vote | Rejected 5/5 | none | Closed – not planned (kept on board) |

### 4.1 Lifecycle trail

| CR | Submitted | Evaluated | Decided | Implemented | Verified | Closed |
|---|---|---|---|---|---|---|
| CR-001 | 16/12 | 16/12 | 16/12 | 16/12 (PR #18) | 17/12 (39/39 tests) | 17/12 |
| CR-002 | 16/12 | 16/12 | 16/12 | 17/12 (PR #24) | 17/12 (39/39 tests) | 17/12 |
| CR-003 | 16/12 | 16/12 | 16/12 | 17/12 (PR #25) | 17/12 (39/39 tests) | 17/12 |
| CR-004 | 16/12 | 16/12 | 16/12 (Rejected) | — | — | 16/12 |

## 5. Change Request Summary Statistics

| Measure | Value |
|---|---|
| CRs submitted | 4 |
| Approved / Rejected / Deferred | 3 / 1 / 0 |
| Approved by Full CCB / by PM fast-track | 2 / 1 |
| CRs by type | 1 defect, 1 new requirement, 1 performance, 1 enhancement proposal |
| CIs changed by CRs | 6 of 13 (plus CI-TST-02 report update) |
| Pull requests merged in total | 24 (PR #2 to #29) |
| Reverts | 2 (PR #21, #22) — early CR-002/CR-003 merges withdrawn and redone |
| Merge conflicts resolved | 2 (commits 2d41b02, de43ed0, both in config/app_config.yaml) |
| Pipeline runs / passed / failed | 47 / 43 / 4 |

## 6. End-to-End Traceability Matrix

| Requirement | Design | Code (CI) | Test (CI-TST-01) | CR |
|---|---|---|---|---|
| FR-01 Login | CI-DES-03 (UML), CI-DES-04 | CI-SRC-01 `authenticate_user()`, `verify_password()` | test_login_success, test_login_wrong_password, test_login_unknown_user, test_cr001_* | CR-001 |
| FR-02 Logout | CI-DES-03, CI-DES-04 | CI-SRC-01 | test_logout_clears_session | — |
| FR-03 Dashboard summary | CI-DES-01, CI-DES-04 | Laravel DashboardController | TC-A01 (file audit) | — |
| FR-04 Manage products | CI-DES-02 (products), CI-DES-04 | CI-SRC-02, ProductController | test_admin_can_delete_item | — |
| FR-05 Search products | CI-DES-04 | CI-SRC-02 `get_all_items()` | TC-A01 | CR-003 (faster lookup) |
| FR-06 Stock check-in | CI-DES-02 (stock_batches) | CI-SRC-02 `update_stock()` | test_add_stock, test_add_stock_rejects_zero_or_negative | — |
| FR-07 Stock check-out (FIFO) | CI-DES-02, CI-DES-04 | CI-SRC-02 `record_print_job()` | test_deduct_stock_on_print_job, test_stock_cannot_go_negative | — |
| FR-08 Waste / loss | CI-DES-02 (waste_logs) | CI-SRC-03, WasteLogController | TC-A02 (migration audit) | — |
| FR-09 Transaction history | CI-DES-02 (transactions) | TransactionController | test_staff_can_record_transaction | — |
| FR-10 Stock alerts | CI-DES-04 | CI-SRC-02 `is_low_stock()` | test_low_stock_alert | — |
| FR-11 Inventory reports | CI-DES-04 | ReportController | TC-A01 | — |
| FR-12 Role-based access | CI-DES-01, CI-CFG-02 | AdminMiddleware, CI-CFG-02 | test_admin_can_delete_item, test_staff_cannot_delete_item | — |
| FR-13 PDF inventory report (new) | CI-CFG-01 `pdf_*` settings | CI-SRC-02 `generate_pdf_inventory_report()` | test_cr002_generate_pdf_inventory_report | CR-002 |
| FR-14 QR receipt (new) | CI-CFG-01 `qr_*` settings | CI-SRC-02 `generate_receipt_qr()` | test_cr002_generate_receipt_qr | CR-002 |
| NFR-04 Performance | CI-DES-02 (indexes) | CI-SRC-03 indexes, CI-SRC-02 cache, CI-CFG-01 pool | test_cr003_* (3 tests) | CR-003 |
| NFR-05 Tests pass before merge | Pipeline | .github/workflows/ci_fotokopi.yml | all 39 tests | — |
| (proposal) CCTV estimation | — | — | — | CR-004 rejected |

## 7. Pipeline Verification

| Item | Evidence |
|---|---|
| Workflow | `.github/workflows/ci_fotokopi.yml` — "Fotokopi SCM CI Verification Pipeline" |
| Trigger | push and pull_request on `develop` and `main` |
| Steps | Checkout → Python 3.11 → validate JSON/YAML configs → flake8 syntax check → pytest |
| CR-001 | Runs #16–#19 failed on PR #18; the fix passed before merge |
| CR-002 / CR-003 | Runs #36–#39 passed on PR #24, #25 and their merges |
| Release | Run #46 (PR #29) and #47 (main) passed |

## 8. Audit Findings and Deviations

| No. | Finding | Action |
|---|---|---|
| A-01 | 17 commits were pushed straight to `develop` (12–16/12) before branch protection was enforced | Protection enabled on `develop` and `main` (PR + 1 approval + passing check); recorded as a lesson |
| A-02 | `v1.0.0-req` and `v1.0.0-des` pointed to the same commit | Re-pointed to 1112e61 and 5b98cb7 |
| A-03 | SRS PDF in v1.0.0-req held sections 1–2 only | Full SRS exported as CI-REQ-01 v1.1.0 |
| A-04 | QA report v1.0.0 had unfilled result placeholders | Replaced by CI-TST-02 v1.1.0 with real results |
| A-05 | RELEASE_NOTES.md was listed in the register but missing | Added in docs/ and on GitHub Releases |
| A-06 | CR-002/CR-003 first merges (#19, #20) were reverted (#21, #22) because both edited the same config lines | Re-implemented in order through #23 → #24 → #25 |
| A-07 | CI-CFG-02 role names differ from the two design roles | Known issue, carried to the next CR |

## 9. Approval

| Role | Name | Date |
|---|---|---|
| Configuration Manager | Shafiena binti Usri | 17/12/2026 |
| Project Manager / CCB Chair | Muhammad Ismail Azim bin Rozmi | 17/12/2026 |
