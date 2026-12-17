# Configuration Item (CI) Register — Smart Inventory System for Fotokopi

**Course:** DEQ3093 Software Configuration Management (Semester A261), Universiti Pendidikan Sultan Idris (UPSI)
**Prepared By:** Shafiena binti Usri (Configuration Manager, D20231106426) & Muhammad Ismail Azim bin Rozmi (Project Manager, D20231106421)
**Register Version:** 1.2.0

---

## 1. Naming & Versioning Convention

**Identifier format:** `CI-<CATEGORY>-<NN>`

| Code | Category |
|---|---|
| REQ | Requirement Document |
| DES | Design Document |
| SRC | Source Code & Schema Scripts |
| CFG | Configuration File |
| TST | Test Suite & QA Document |
| NN | Two-digit sequence number (01, 02, ...) |

**Versioning:** Semantic Versioning `MAJOR.MINOR.PATCH`. All CIs start at `1.0.0`.
- PATCH: hotfix / defect fix (e.g. CR-001)
- MINOR: backward-compatible enhancement (e.g. CR-002, CR-003)
- MAJOR: significant system revision

---

## 2. Master CI Register

| CI ID | CI Name | Repository Path | Category | Owner (Role & Member) | Version | Baseline |
|---|---|---|---|---|---|---|
| CI-REQ-01 | Software Requirements Specification | docs/req/SRS_Fotokopi_v1.1.pdf | Requirement | PM / CM (Ismail & Shafiena) | 1.1.0 | v1.1.0-prod |
| CI-REQ-02 | User Stories & Acceptance Criteria | docs/req/User_Stories_Fotokopi.md | Requirement | PM (Ismail) | 1.0.0 | v1.0.0-req |
| CI-DES-01 | System Architecture Diagram | docs/design/System_Architecture.png | Design | System / Security Architect (Farah) | 1.0.0 | v1.0.0-des |
| CI-DES-02 | Entity Relationship Diagram | docs/design/ERD_Fotokopi.png | Design | System / Security Architect (Farah) | 1.0.0 | v1.0.0-des |
| CI-DES-03 | UML Use Case & Sequence Diagrams | docs/design/UML_Fotokopi.png | Design | System / Security Architect (Farah) | 1.0.0 | v1.0.0-des |
| CI-DES-04 | Software Design Document | docs/design/SDD_Fotokopi_v1.0.md | Design | System / Security Architect (Farah) | 1.0.0 | v1.0.0-des |
| CI-SRC-01 | User Authentication & Session Module | src/auth/auth_service.py | Source Code | Lead Developer (Miza) | 1.0.1 | v1.1.0-prod |
| CI-SRC-02 | Inventory Stock & Copy/Print Tracking Module | src/inventory/stock_manager.py | Source Code | Lead Developer (Miza) | 1.1.0 | v1.1.0-prod |
| CI-SRC-03 | Database Schema & Seed Script | db/schema_fotokopi.sql | Source Code | Lead Developer / CM (Miza & Shafiena) | 1.1.0 | v1.1.0-prod |
| CI-CFG-01 | Application & Environment Settings | config/app_config.yaml | Configuration (YAML) | Configuration Manager (Shafiena) | 1.1.0 | v1.1.0-prod |
| CI-CFG-02 | System Permissions & Role Config | config/roles_config.json | Configuration (JSON) | System / Security Architect (Farah) | 1.0.0 | v1.0.0-prod |
| CI-TST-01 | Functional, Auth & Inventory Test Suite | tests/test_fotokopi_suite.py | Test Suite | QA Lead (Rafif) | 1.1.0 | v1.1.0-prod |
| CI-TST-02 | QA Test Results Report | docs/qa/Test_Report_v1.1.0.md | Test Document | QA Lead (Rafif) | 1.1.0 | v1.1.0-prod |

**Total:** 13 Configuration Items (minimum required: 10)

---

## 3. Baseline Tag Mapping

| Git Tag | Baseline | Frozen CIs | Target Branch | Approved By |
|---|---|---|---|---|
| v1.0.0-req | Requirement Baseline | CI-REQ-01, CI-REQ-02 (functional, non-functional and user requirements) | develop | PM & CM |
| v1.0.0-des | Design Baseline | CI-DES-01 to CI-DES-04 (architecture, ERD, UML use case, SDD) | develop | System / Security Architect & CM |
| v1.0.0-prod | Product Baseline | CI-SRC-01 to CI-SRC-03, CI-CFG-01, CI-CFG-02, CI-TST-01, CI-TST-02, plus docs/RELEASE_NOTES.md | main | Full CCB |
| v1.1.0-prod | Product Baseline (post-CR) | CI-REQ-01 (1.1.0), CI-SRC-01 (1.0.1), CI-SRC-02, CI-SRC-03, CI-CFG-01, CI-TST-01, CI-TST-02 (1.1.0), CI-CFG-02 (1.0.0), plus docs/RELEASE_NOTES.md and docs/scm/CSA_Report_v1.1.0.md | main | Full CCB (CR-001, CR-002, CR-003 approved; CR-004 rejected) |

---

## 4. Change Log

| Date | Register Version | Change | By |
|---|---|---|---|
| 11/12/2026 | 1.0.0 | Initial CI Register created | Shafiena (CM) |
| 16/12/2026 | 1.0.1 | CI-SRC-01 updated to 1.0.1 (CR-001 authentication hotfix) | Shafiena (CM) |
| 17/12/2026 | 1.1.0 | CI-SRC-02, CI-SRC-03, CI-CFG-01, CI-TST-01 updated to 1.1.0 (CR-002 PDF/QR export, CR-003 indexing and cache); CR-004 rejected, no CI change; v1.1.0-prod baseline added | Shafiena (CM) |
| 17/12/2026 | 1.2.0 | CI-REQ-01 updated to 1.1.0 (full SRS export + FR-13, FR-14 from CR-002); CI-TST-02 updated to 1.1.0 (real test results); v1.0.0-req re-pointed to 1112e61 and v1.0.0-des to 5b98cb7 | Shafiena (CM) |
