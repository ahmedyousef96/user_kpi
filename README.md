## User KPI

**Track user document creation KPIs across your Frappe/ERPNext system.**

User KPI gives managers visibility into how many documents (Journal Entries, Sales Invoices, Purchase Invoices, Payment Entries, etc.) each user creates within a given time period.

### Features

- **Configurable KPIs** — Admin selects which DocTypes to track via KPI Configuration
- **Dynamic Report** — User KPI Summary script report with dynamic columns per configured DocType
- **Date Range Filtering** — Filter by from/to date range and optionally by specific user
- **Bar Chart** — Visual breakdown of top users by document creation count
- **Summary Cards** — Quick totals per DocType at the top of the report
- **Status Filtering** — Optionally filter by document status (Draft/Submitted/Cancelled)
- **Exportable** — Built-in export to Excel/CSV/PDF via Frappe report infrastructure
- **KPI Manager Role** — Dedicated role for managers who need access to reports without full admin rights

### Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/ahmedyousef96/user_kpi --branch develop
bench --site your-site install-app user_kpi
```

After installation, 4 default KPI configurations are auto-created:
- Journal Entry
- Sales Invoice
- Purchase Invoice
- Payment Entry

### Usage

1. Go to **User KPI** workspace
2. Click **User KPI Summary** shortcut
3. Set your date range and optionally filter by user
4. Run the report

To add or modify tracked DocTypes, go to **KPI Configuration** from the workspace.

### Requirements

- Frappe Framework v15+
- ERPNext (recommended, for accounting DocTypes)

### Contributing

This app uses `pre-commit` for code formatting and linting:

```bash
cd apps/user_kpi
pre-commit install
```

### License

MIT
