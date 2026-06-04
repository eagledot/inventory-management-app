__version__ = "0.0.1"
import frappe
@frappe.whitelist()
def ping():
	return "ping fdasfa s"
