import frappe
from frappe.tests import UnitTestCase


class TestKPIConfiguration(UnitTestCase):
	def test_create_kpi_configuration(self):
		doc = frappe.get_doc(
			{
				"doctype": "KPI Configuration",
				"document_type": "Journal Entry",
				"is_active": 1,
				"filter_status": "All",
			}
		)
		doc.insert()
		self.assertTrue(doc.name)

		fetched = frappe.get_doc("KPI Configuration", doc.name)
		self.assertEqual(fetched.document_type, "Journal Entry")
		self.assertEqual(fetched.is_active, 1)
		doc.delete()

	def test_unique_document_type(self):
		doc1 = frappe.get_doc(
			{
				"doctype": "KPI Configuration",
				"document_type": "Payment Entry",
				"is_active": 1,
			}
		)
		doc1.insert()

		doc2 = frappe.get_doc(
			{
				"doctype": "KPI Configuration",
				"document_type": "Payment Entry",
				"is_active": 1,
			}
		)
		self.assertRaises(frappe.DuplicateEntryError, doc2.insert)
		doc1.delete()

	def test_invalid_document_type(self):
		doc = frappe.get_doc(
			{
				"doctype": "KPI Configuration",
				"document_type": "Non Existent DocType XYZ",
				"is_active": 1,
			}
		)
		self.assertRaises(frappe.ValidationError, doc.insert)
