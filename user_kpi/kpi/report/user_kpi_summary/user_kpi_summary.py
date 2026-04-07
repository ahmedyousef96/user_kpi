import frappe
from frappe import _


STATUS_MAP = {"Draft": 0, "Submitted": 1, "Cancelled": 2}


def execute(filters=None):
	if not filters:
		filters = {}

	from_date = filters.get("from_date")
	to_date = filters.get("to_date")
	user_filter = filters.get("user")

	configs = frappe.get_all(
		"KPI Configuration",
		filters={"is_active": 1},
		fields=["document_type", "filter_status"],
		order_by="document_type",
	)

	if not configs:
		return [], [], _("No active KPI configurations found. Please configure KPIs in KPI Configuration.")

	columns = get_columns(configs)
	data = get_data(configs, from_date, to_date, user_filter)
	chart = get_chart(data)
	report_summary = get_report_summary(configs, data)

	return columns, data, None, chart, report_summary


def get_columns(configs):
	columns = [
		{
			"fieldname": "user",
			"label": _("User"),
			"fieldtype": "Link",
			"options": "User",
			"width": 200,
		}
	]

	for config in configs:
		fieldname = frappe.scrub(config.document_type) + "_count"
		columns.append(
			{
				"fieldname": fieldname,
				"label": _(config.document_type),
				"fieldtype": "Int",
				"width": 150,
			}
		)

	columns.append(
		{
			"fieldname": "total_count",
			"label": _("Total"),
			"fieldtype": "Int",
			"width": 120,
		}
	)

	return columns


def get_data(configs, from_date, to_date, user_filter=None):
	user_data = {}

	for config in configs:
		doctype = config.document_type
		if not frappe.db.exists("DocType", doctype):
			continue

		table = f"tab{doctype}"

		conditions = ["DATE(creation) >= %(from_date)s", "DATE(creation) <= %(to_date)s"]
		params = {"from_date": from_date, "to_date": to_date}

		if config.filter_status and config.filter_status != "All":
			conditions.append("docstatus = %(docstatus)s")
			params["docstatus"] = STATUS_MAP[config.filter_status]

		if user_filter:
			conditions.append("owner = %(user)s")
			params["user"] = user_filter

		query = f"SELECT owner, COUNT(*) AS count FROM `{table}`"
		query += " WHERE " + " AND ".join(conditions)
		query += " GROUP BY owner"

		results = frappe.db.sql(query, params, as_dict=True)

		fieldname = frappe.scrub(doctype) + "_count"
		for row in results:
			if row.owner not in user_data:
				user_data[row.owner] = {"user": row.owner, "total_count": 0}
				for c in configs:
					user_data[row.owner][frappe.scrub(c.document_type) + "_count"] = 0
			user_data[row.owner][fieldname] = row.count
			user_data[row.owner]["total_count"] += row.count

	data = list(user_data.values())
	data.sort(key=lambda x: x.get("total_count", 0), reverse=True)

	return data


def get_chart(data):
	if not data:
		return None

	top_users = data[:10]
	labels = []
	values = []
	for row in top_users:
		full_name = frappe.db.get_value("User", row["user"], "full_name") or row["user"]
		labels.append(full_name)
		values.append(row.get("total_count", 0))

	return {
		"data": {
			"labels": labels,
			"datasets": [{"name": _("Total Documents"), "values": values}],
		},
		"type": "bar",
		"colors": ["#449CF0"],
	}


def get_report_summary(configs, data):
	summary = []
	for config in configs:
		fieldname = frappe.scrub(config.document_type) + "_count"
		total = sum(row.get(fieldname, 0) for row in data)
		summary.append(
			{
				"value": total,
				"label": _(config.document_type),
				"datatype": "Int",
				"indicator": "Blue",
			}
		)

	total_all = sum(row.get("total_count", 0) for row in data)
	summary.append(
		{
			"value": total_all,
			"label": _("Grand Total"),
			"datatype": "Int",
			"indicator": "Green",
		}
	)

	return summary
