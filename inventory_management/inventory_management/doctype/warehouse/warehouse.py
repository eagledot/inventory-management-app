# Copyright (c) 2026, an and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Warehouse(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		id: DF.Data
		location: DF.Data
		quantity: DF.Int
	# end: auto-generated types

	pass

	def before_insert(self):
		# Id mimatch should only be checked for a new insert.. i.e `before_insert` and not on `before_save`.
		exists = frappe.db.exists("Warehouse", {"id":self.id})
		if exists:
			frappe.throw("Already exists a Warehouse with Id: {}".format(self.id))



