# Copyright (c) 2026, an and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class StockLedger(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        balance_change: DF.Float
        ledger_entry: DF.Link | None
    # end: auto-generated types

    pass

    # Idea is to update the balance_change automatically whenever
    # a stock entry is submitted
    # we can i think.. get the balance change..
    # but how..
    # on insert..
    # on_save

    def before_insert(self):
        # At this point, we won't have information available call to this hook resulted from client or server..
        # Some kind of permission checks would be required.. i guess. in future.. to better restrict at the CRUD level!
        # frappe.throw("Ledger is Supposed to represent Immutable Data, Not allowed to be updated through UI!")
        pass

    def before_save(self):
        # is before_save good enough..
        # as we would be inserting .. a new record on submit of stock entry..
        # would we be able to save..
        pass
