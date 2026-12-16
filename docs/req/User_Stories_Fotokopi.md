# User Stories & Acceptance Criteria — Smart Inventory System for Fotokopi

## 1. Document Control

| Attribute | Details |
| :--- | :--- |
| **Configuration Item ID** | `CI-REQ-02` |
| **Repository File Path** | `docs/req/User_Stories_Fotokopi.md` |
| **Version & Baseline** | `1.0.0` (Baseline: `v1.0.0-req` — Requirement Baseline) |
| **Case Study System** | Smart Inventory System for Fotokopi |
| **Course & Semester** | DEQ3093: Software Configuration Management (Semester A261) |
| **Author / Owner** | Muhammad Ismail Azim bin Rozmi (Project Manager) |
| **Reviewers** | Shafiena binti Usri (Configuration Manager) |

---

## 2. User Personas

### 2.1 Fotokopi Shop Staff / Cashier
* **Summary:** Frontline staff handling day-to-day printing, copying, binding, and laminating tasks.
* **Key Responsibilities:** Enters customer print orders, deducts stock automatically, and checks paper and toner availability before printing.

### 2.2 Inventory Supervisor / Storekeeper
* **Summary:** Backroom controller managing inventory intake and supply monitoring.
* **Key Responsibilities:** Logs new shipments from suppliers, updates batch quantities, and acts on low-stock alerts.

### 2.3 Shop Manager / Administrator
* **Summary:** Overall shop administrator overseeing staff accounts, catalog items, and reports.
* **Key Responsibilities:** Manages user roles and permissions, sets minimum stock thresholds, and reviews monthly consumption reports.

---

## 3. User Stories & Acceptance Criteria

### US-01: User Authentication & Role-Based Login
* **Priority:** High
* **Estimation:** 3 Story Points
* **User Story:** As a Shop User, I want to log in securely with my credentials, so that I can access the tools and features assigned to my role.

#### Acceptance Criteria
* **Scenario 1: Successful Login with Role Routing**
  * **Given** a registered user with an assigned role,
  * **When** they submit valid credentials on the login screen,
  * **Then** the system logs them in and directs them to their role-specific dashboard.
* **Scenario 2: Failed Authentication Attempt**
  * **Given** a user on the login screen,
  * **When** they enter an incorrect username or password,
  * **Then** the system shows an error message and keeps them on the login page.

---

### US-02: Real-Time Inventory Dashboard
* **Priority:** High
* **Estimation:** 3 Story Points
* **User Story:** As a Shop Staff Member, I want to view current stock counts on a dashboard, so that I can confirm paper and toner availability before taking customer orders.

#### Acceptance Criteria
* **Scenario 1: Viewing Accurate Consumable Stock Statuses**
  * **Given** stock items exist within the database,
  * **When** a staff member opens the inventory dashboard,
  * **Then** the system lists each item with its quantity, unit of measure, and stock status (`In Stock`, `Low Stock`, `Out of Stock`).
* **Scenario 2: Real-Time Dynamic Search and Filter**
  * **Given** a staff member viewing the dashboard,
  * **When** they filter by category or type into the search bar,
  * **Then** the list updates instantly to display matching items.

---

### US-03: Automatic Stock Deduction on Print & Photocopy Transactions
* **Priority:** High
* **Estimation:** 5 Story Points
* **User Story:** As a Cashier, I want supplies to deduct automatically when I record an order, so that inventory levels remain accurate without manual tallying.

#### Acceptance Criteria
* **Scenario 1: Successful Transaction Deduction**
  * **Given** adequate paper and toner are in stock,
  * **When** the cashier records an order for 150 pages of A4 copies,
  * **Then** the system subtracts 150 sheets and the corresponding toner usage from stock.
* **Scenario 2: Insufficient Stock Prevention**
  * **Given** current A3 paper inventory is 40 sheets,
  * **When** a cashier enters an order requiring 100 A3 sheets,
  * **Then** the system alerts the cashier of insufficient stock and stops the transaction.

---

### US-04: Incoming Supplier Stock Replenishment
* **Priority:** High
* **Estimation:** 3 Story Points
* **User Story:** As an Inventory Supervisor, I want to record incoming shipments from suppliers, so that stock levels update promptly upon delivery.

#### Acceptance Criteria
* **Scenario 1: Processing Valid Inbound Delivery**
  * **Given** a supervisor on the restock page,
  * **When** they submit the item, received quantity, supplier details, and batch number,
  * **Then** the system increases the item's on-hand quantity and saves a restock log entry.
* **Scenario 2: Validation of Inbound Stock Quantities**
  * **Given** a supervisor entering restock details,
  * **When** they enter a quantity of zero or less,
  * **Then** the system blocks submission and prompts for a valid positive number.

---

### US-05: Automated Low-Stock Threshold Alerts
* **Priority:** High
* **Estimation:** 5 Story Points
* **User Story:** As an Inventory Supervisor, I want to receive automatic low-stock alerts, so that I can reorder materials before shop inventory runs out.

#### Acceptance Criteria
* **Scenario 1: Threshold Trigger Following Order Deduction**
  * **Given** an item has a minimum threshold of 10 reams and currently has 11,
  * **When** an order reduces the stock to 9 reams,
  * **Then** the system marks the item as `Low Stock` and displays a warning banner on the dashboard.
* **Scenario 2: Alert Clearing Post-Restock**
  * **Given** an item flagged as `Low Stock`,
  * **When** a restock brings the quantity above the minimum threshold,
  * **Then** the system clears the alert and returns the item status to `In Stock`.

---

### US-06: Manage Inventory Item Catalog & Minimum Thresholds
* **Priority:** Medium
* **Estimation:** 3 Story Points
* **User Story:** As a Shop Manager, I want to manage catalog items and their minimum thresholds, so that the system accurately reflects available supplies and shop guidelines.

#### Acceptance Criteria
* **Scenario 1: Creating a New Catalog Item**
  * **Given** a manager in the catalog settings,
  * **When** they enter a new SKU, item name, unit type, price, and minimum stock level,
  * **Then** the new item is saved and available for orders and restocks.
* **Scenario 2: Prevention of Duplicate SKU Entry**
  * **Given** an item with SKU `PAP-A4-001` already exists,
  * **When** the manager attempts to add another item with that same SKU,
  * **Then** the system rejects the entry and warns that the SKU already exists.

---

### US-07: Role-Based Access Control & Permission Enforcement
* **Priority:** Medium
* **Estimation:** 3 Story Points
* **User Story:** As a Shop Manager, I want to set role permissions for Cashiers, Supervisors, and Managers, so that staff can only access features appropriate to their duties.

#### Acceptance Criteria
* **Scenario 1: Unauthorized Access Restriction**
  * **Given** a user logged in as a Cashier,
  * **When** they attempt to access manager-only settings or delete inventory,
  * **Then** the system blocks access and displays a permission denied notice.
* **Scenario 2: Administrative Role Elevation and Assignment**
  * **Given** a manager in the user management settings,
  * **When** they update a staff member's role from Cashier to Supervisor,
  * **Then** the updated permissions take effect on that staff member's next login.

---

### US-08: Daily & Monthly Stock Consumption Summary Report
* **Priority:** Medium
* **Estimation:** 5 Story Points
* **User Story:** As a Shop Manager, I want to generate consumption and restock reports by date, so that I can monitor usage trends and plan future supply orders.

#### Acceptance Criteria
* **Scenario 1: Generating Date-Filtered Consumption Summary**
  * **Given** recorded inventory transactions across multiple dates,
  * **When** the manager selects a date range and clicks `Generate Report`,
  * **Then** the system displays total starting stock, usage, replenishments, and ending balances by category.
* **Scenario 2: Exporting Reconciled Report**
  * **Given** a displayed consumption report,
  * **When** the manager clicks the export button,
  * **Then** the system exports the filtered data as a downloadable CSV or PDF file.
