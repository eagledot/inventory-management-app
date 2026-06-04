// Copyright (c) 2026, an and contributors
// For license information, please see license.txt

frappe.ui.form.on("Stock Ledger", {
  refresh(frm) {
    console.log("refresh event..");
    // Since supposed to be Updated (automatically) on New Stock Entry. Disable it for User Side too.
    // Even if not, Since fields are READ only.. user could try to initiate/force the `insert` Request, only solution could be based on the USER permissions, i guess.
    let primary_button = document.querySelector(".primary-action");
    primary_button.disabled = true;
    console.log(primary_button);
  },
});
