# Release Notes — Smart Inventory System for Fotokopi

Repository: https://github.com/MissFiena/Smart-Inventory-System-FOTOKOPI
Prepared by: Muhammad Ismail Azim bin Rozmi (PM) & Shafiena binti Usri (CM)

---

## v1.1.0-prod — 17/12/2026

Product baseline after three approved change requests. CR-004 was rejected by the CCB and is not included.

### Changes

| CR | Type | Approval | Change | CIs changed | PR |
|---|---|---|---|---|---|
| CR-001 (#14) | Critical defect | Full CCB, 5/5 YES | Login now trims spaces, ignores username case and checks salted hashes with constant-time comparison | CI-SRC-01 1.0.0 → 1.0.1, CI-TST-01 | #18 |
| CR-002 (#15) | New requirement | Full CCB | PDF inventory report export and QR code on transaction receipts | CI-SRC-02 → 1.1.0, CI-CFG-01 → 1.1.0, CI-TST-01 | #23, #24 |
| CR-003 (#16) | Performance | PM fast-track (Tier 1) | Composite indexes, LRU read cache (TTL 300 s), connection pool 25 | CI-SRC-02, CI-SRC-03, CI-CFG-01 → 1.1.0 | #23, #24, #25 |
| CR-004 (#17) | Enhancement proposal | Full CCB, 5/5 REJECT | AI CCTV paper stock estimation — rejected (RM 8,700 cost, 8–10 weeks, PDPA risk) | None | — |

### Verification

- 39/39 automated tests pass (CI-TST-01 v1.1.0); see `docs/qa/Test_Report_v1.1.0.md`.
- GitHub Actions workflow `ci_fotokopi.yml` passes on `develop` and `main`.

### Known issues carried forward

- Role names in `config/roles_config.json` (CI-CFG-02) differ from the two roles in the design (Admin, Staff). To be aligned through a future CR.
- Design documents (CI-DES-01 to 04) stay at 1.0.0; CR-002 design notes will be added in a future SDD revision.

---

## v1.0.0-prod — 16/12/2026

First frozen product baseline (merge of PR #13, `develop` → `main`, commit 32d0e41).

### Contents

| Area | CIs |
|---|---|
| Requirements | CI-REQ-01 SRS, CI-REQ-02 User Stories (baseline v1.0.0-req) |
| Design | CI-DES-01 Architecture, CI-DES-02 ERD, CI-DES-03 UML, CI-DES-04 SDD (baseline v1.0.0-des) |
| Source & schema | CI-SRC-01 auth module, CI-SRC-02 inventory module, CI-SRC-03 `db/schema_fotokopi.sql`, Laravel application |
| Configuration | CI-CFG-01 `app_config.yaml`, CI-CFG-02 `roles_config.json` |
| Tests | CI-TST-01 test suite (32 tests, all pass), CI-TST-02 QA report |
| Pipeline | `.github/workflows/ci_fotokopi.yml` |

### Features

Login/logout with Admin and Staff roles, dashboard, product management, stock check-in and FIFO check-out, waste log, transaction history, stock and expiry alerts, and inventory reports.
