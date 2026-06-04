# Copyright (c) 2026, an and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus

class Item(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		base_price: DF.Float
		description: DF.Text | None
		item_code: DF.Data
		item_name: DF.Data | None
	# end: auto-generated types

	pass

	def before_save(self):
		print("I am being saved.")

		# Check before save.. we don't end up with duplicate records..
		exists = frappe.db.exists("Item",
			{"item_code":self.item_code}
		)
		if exists:
			frappe.throw("An Item already exists with Id:  {}".format(self.item_code))

