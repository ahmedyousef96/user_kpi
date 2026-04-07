import frappe
from frappe import _
from frappe.model.document import Document


class KPIConfiguration(Document):
	def validate(self):
		self.validate_document_type_exists()

	def validate_document_type_exists(self):
		if not frappe.db.exists("DocType", self.document_type):
			frappe.throw(_("DocType {0} does not exist").format(self.document_type))
