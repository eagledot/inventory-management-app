// Copyright (c) 2026, an and contributors
// For license information, please see license.txt

frappe.ui.form.on("Stock Entry", {
  refresh: function (frm) {
    console.log("refresh event..");
  },
  item: function (frm) {
    //Making a call to a whitelisted (remote) method to calculate the unit_price (Moving_average) given current `item_id`.
    const remote_method =
      "inventory_management.inventory_management.doctype.stock_entry.stock_entry.get_moving_average_valuation";
    frappe.call({
      method: remote_method,
      args: { item_id: frm.doc.item },
      callback: function (r) {
        // set `unit_price` field to predicted (unit) price.
        frm.set_value("unit_price", r["message"]);
      },
      error: function (r) {
        alert("Error: ", r);
      },
    });
  },
});

// frappe.ui.form.on("Stock Entry", {
//   refresh: function (frm) {
//     // creating an CLICK event listener.. on  `unit_price` field. so as to get some suggested price..
//     // still have to collect some recent data in the backend..
//     console.log("fdasfaS");
//     // get the wrapping element for this field.
//     const field_wrapper = frm.fields_dict["unit_price"].wrapper;
//     const field_input_element = field_wrapper.querySelector("input");
//     const item_id_wrapper = frm.fields_dict["item"].wrapper;
//     const item_id_input_element = item_id_wrapper.querySelector("input");
//     // input seems safe, as `link` field, would have "allowed" options only!
//     item_id_input_element.addEventListener("input", function () {
//       // field_input_element.disabled = true;
//       //setTimeout(() => { field_input_element.value = "100"; field_input_element.disabled = false;}, 500);

//       // Rather than going through `frappe.call` or whatever.
//       // just make a call to a whitelisted function.. if possible and get the required arguments through `frappe.request.args` for GET and so on... and return expected response.
//       // const item_id_wrapper = frm.fields_dict["item"].wrapper;
//       // const item_id_input_element = item_id_wrapper.querySelector("input");
//       let required_item_id = item_id_input_element.value;
//       console.log(item_id_wrapper);
//       console.log(item_id_input_element);
//       if (required_item_id !== "") {
//         field_input_element.disabled = true;
//         let remote_url =
//           "/api/method/inventory_management.inventory_management.doctype.stock_entry.get_moving_average_valuation?item_id=" +
//           required_item_id;
//         fetch(remote_url).then((response) => {
//           if (!response.ok) {
//             throw new Error("Error...");
//           }
//           // Assume data to be a string/text for now.
//           response.json().then((data) => {
//             console.log("Data received from response: ", data);
//             let predicted_unit_price = Number(data["message"]);
//             field_input_element.value = predicted_unit_price;
//             field_input_element.disabled = false;
//           });
//         });
//       } else {
//         console.log(
//           "Update Item id first to get prediction for Unit Price for this Sale!",
//         );
//       }
//     });
//   },
// });
