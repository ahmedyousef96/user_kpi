import frappe


DEFAULT_KPI_CONFIGS = [
	{"document_type": "Journal Entry", "filter_status": "All"},
	{"document_type": "Sales Invoice", "filter_status": "All"},
	{"document_type": "Purchase Invoice", "filter_status": "All"},
	{"document_type": "Payment Entry", "filter_status": "All"},
]


def after_install():
	create_kpi_manager_role()
	seed_default_configs()


def create_kpi_manager_role():
	if not frappe.db.exists("Role", "KPI Manager"):
		role = frappe.get_doc(
			{
				"doctype": "Role",
				"role_name": "KPI Manager",
				"desk_access": 1,
			}
		)
		role.insert(ignore_permissions=True)


def seed_default_configs():
	for config in DEFAULT_KPI_CONFIGS:
		if not frappe.db.exists("KPI Configuration", config["document_type"]):
			doc = frappe.get_doc(
				{
					"doctype": "KPI Configuration",
					"document_type": config["document_type"],
					"is_active": 1,
					"filter_status": config.get("filter_status", "All"),
				}
			)
			doc.insert(ignore_permissions=True)

	frappe.db.commit()
