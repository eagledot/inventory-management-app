import frappe


@frappe.whitelist()
def get_moving_average_valuation() -> str:
    window_size = 5  # at-max `window_size` recent enteries matching `item_id`.
    # This is the way.. just query the `flask request arguments passed for this HTTP request.
    # NO-IDEA for now about COMPETING R EQUESTS, since frappe seems to be GLOBAL NAMESPACE, could it be modified/overwritten ???
    # Werkzeug seems to provide a READ-ONLY isolated copy during handling each request..may be it is like `flask.request` that also seemed to work, as expected ?
    item_id = frappe.request.args["item_id"]

    # Some Sanitizing to prevent "illegal" inputs from the browser side.. also to read more about that `whitelist` decorator to see what it actually does?
    if len(item_id) == 0 or (not ("ITEM-" in item_id)):
        return "0"

    # Given this item-id query the database.
    list_dicts = frappe.get_all(
        "Stock Entry",  # Name of the doctype.
        filters={"item": item_id},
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
