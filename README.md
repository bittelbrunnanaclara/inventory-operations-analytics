# Automated Inventory & Invoice Reconciliation Pipeline

### 📊 Business Context
In retail and supply chain operations, manual inventory tracking and consignment audits are highly prone to human error, resulting in financial leakage, stock discrepancies, and contract compliance penalties. 

This project emulates a real-world operational challenge: managing high-volume book consignments from major distributors and independent vendors. It automates two critical business workflows:
1. **Vendor Consignment Auditing:** Cross-referencing physical stock data against supplier-provided consignment maps to detect inventory discrepancies.
2. **Invoice Aging Analysis:** Tracking invoice lifecycles against a strict 6-month (180-day) contract expiration rule to generate automated return lists for reverse logistics mitigation.

---

### 🛠️ Tech Stack
* **Language:** Python 3
* **Database Engine:** SQL (SQLite)
* **Data Manipulation:** Pandas
* **Output Format:** Multi-sheet Structured MS Excel Reports

---

### ⚙️ Database Architecture & Logic
The pipeline creates a relational database containing data tables for `Products`, `Inventory` (Physical counts), `Invoices` (Distributor records), and `Vendor_Reports` (Independent consignment maps).

#### Core SQL Logic Implemented:
* **Discrepancy Detection:** Computes variances between the physical inventory and the external vendor's assumed quantities.
* **Date Functions (JulianDay Aging):** Dynamically calculates data differentials from the entry ledger to flag compliance risks for stock older than 180 days.

---

### 🚀 How to Run the Pipeline

1. Clone this repository:
```bash
git clone [https://github.com/bittelbrunnanaclara/inventory-operations-analytics.git](https://github.com/bittelbrunnanaclara/inventory-operations-analytics.git)
