# Copyright (c) 2026, an and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


@frappe.whitelist()
def get_moving_average_valuation(item_id: str) -> str:
    window_size = 5  # at-max `window_size` recent enteries matching `item_id`.
    # This is the way.. just query the `flask request arguments passed for this HTTP request.
    # NO-IDEA for now about COMPETING R EQUESTS, since frappe seems to be GLOBAL NAMESPACE, could it be modified/overwritten ???
    # Werkzeug seems to provide a READ-ONLY isolated copy during handling each request..may be it is like `flask.request` that also seemed to work, as expected ?
    # item_id = frappe.request.args["item_id"]

    # For now using `frappe.call` to send the `arguments`, frame-work would be handling the RPC call to properly CALL the `item_ids` as string..
    # earlier were just using `frappe.request.args` to extract GET or POST data..
    # Some Sanitizing to prevent "illegal" inputs from the browser side.. also to read more about that `whitelist` decorator to see what it actually does?
    if len(item_id) == 0 or (not ("ITEM-" in item_id)):
        return "0"

    # Given this item-id query the database.
    list_dicts = frappe.get_all(
        "Stock Entry",  # Name of the doctype.
        filters={
            "item": item_id,
            "docstatus": 1,
        },  # docstatus as `1` supposed to get only `submitted`(to get correct estimate)
        fields=["unit_price", "quantity"],
        limit=window_size,
    )
    if len(list_dicts) == 0:
        return "0"
    else:
        # calculate the `moving_average`.
        total_quantity = 0
        total_amount = 0
        for x in list_dicts:
            total_amount += x["quantity"] * x["unit_price"]
            total_quantity += x["quantity"]
        return str(total_amount / total_quantity)


class StockEntry(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        amended_from: DF.Link | None
        item: DF.Link
        quantity: DF.Int
        type: DF.Literal["Receipt", "Consume", "Transfer"]
        unit_price: DF.Float
        warehouse_from: DF.Link | None
        warehouse_to: DF.Link | None
    # end: auto-generated types

    def before_save(self):
        # `warehouse_from` and `warehouse_to` supposed to link to a record"
        if self.type == "Transfer":
            record_from = frappe.get_doc("Warehouse", self.warehouse_from)
            record_to = frappe.get_doc("Warehouse", self.warehouse_to)
            if record_from.id == record_to.id:
                frappe.throw("Warehouse From and Warehouse To cannot be same..")
        elif self.type == "Receipt":
            if self.warehouse_to is None:
                frappe.throw("warehouse_to cannot be None for Receipt type")
            self.warehouse_from = self.warehouse_to  # To be consistent.
        elif self.type == "Consume":
            if self.warehouse_from is None:
                frappe.throw("Warehouse_from cannot be None for Consume type")
            self.warehouse_to = self.warehouse_from  # To be consistent.
        else:
            frappe.throw("Unexpected type: {}".format(self.type))

    def before_submit(self):
        # Seems to be transaction.. right.. not Master record like stuff..
        # So.. just make sure .. on submit...
        # Its is not rigid.. its difficult to think about constraints . this way..
        #
        print("Type seems to be: {}".format(self.type))
        # 1.on transfer from 1 warehouse to other.. make sure enough capacity.
        # 2 how to update..
        # 3.it it possibke.. on submit.. to update the warehouse quantaties in required amount..
        # 4. what else..
        # how to get a  particular record from a DocType/table.
        # frappe.get_doc("self.warehouse_from",
        if self.type == "Transfer":
            # Transferring an Item/product from a warehouse to another warehouse.
            assert not (self.warehouse_from is None)
            assert not (self.warehouse_to is None)
        elif self.type == "Receipt":
            assert not (self.warehouse_to is None)
        elif self.type == "Consume":
            assert not (self.warehouse_from is None)

    def _update_ledger(self, balance_change: float):
        # Supposed to create a new Document /record in memory. (i.e corresponding table/doctype must exist i.e schema for a table should exist already!
        try:
            new_ledger_record = frappe.get_doc(
                {
                    "doctype": "Stock Ledger",
                    # stock_entry: self,        # would it work, if stock_entry column is a Link to an existing record (in another Table)
                    "ledger_entry": self.name,
                    "balance_change": balance_change,
                }
            )
        except Exception as e:
            frappe.throw("Exception during creation of new record..: {}".format(e))

        # assert 2 == 1, "xxxxxxxxxxxxxxxxxxxx:YYYYYYYYYYYYYYY:  {} {}".format(new_ledger_record.balance_change, new_ledger_record.ledger_entry)
        new_ledger_record.insert()
        # new_ledger_record.save()
        del new_ledger_record

    def on_submit(self):
        # Some major `data` checks should be performed here..
        # as the `main` truth.. ., like in case of transaction.... `before/on` save kind of soft checks..
        # Idk.

        # Is it a TRANSCATION. i.e all CODE would run before other any QUERY could run??
        if self.type == "Transfer":
            # update the corresponding  amount..
            record_from = frappe.get_doc(
                "Warehouse", self.warehouse_from
            )  # self.recor_from refers to a record in Warehouse table.
            record_to = frappe.get_doc("Warehouse", self.warehouse_to)
            # TODO: add checks that `self.quantity` make sense..
            record_from.quantity -= self.quantity
            record_to.quantity += self.quantity

            # save changes.. what does it actually do ?
            record_from.save()
            record_to.save()
            del record_from
            del record_to

            # no balance change for transfer!
            self._update_ledger(balance_change=0)

        elif self.type == "Consume":
            # We assume "Consume" meaning as A SELL to customer, i.e CASH IN
            # We would want to minus that stock amount from  that warehouse..
            record_from = frappe.get_doc("Warehouse", self.warehouse_from)
            record_from.quantity -= self.quantity
            record_from.save()
            del record_from

            # unit price for item(s) sold to a customer.
            balance_change = self.unit_price * self.quantity
            self._update_ledger(balance_change=float(balance_change))

        elif self.type == "Receipt":
            # purchase CASH OUT!
            record_to = frappe.get_doc("Warehouse", self.warehouse_to)
            record_to.quantity += self.quantity
            record_to.save()
            del record_to

            # in case of purchase...
            balance_change = self.unit_price * self.quantity
            self._update_ledger(balance_change=float(-balance_change))
        else:
            frappe.throw("Unknown Type : {}.".format(self.type))
