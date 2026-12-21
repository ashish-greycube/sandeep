import frappe
from frappe import _

def check_for_valid_rate_and_discount(doc, method):
    for row in doc.items:
        if row.price_list_rate < row.rate:
            # translatable message
            frappe.throw(_("Standard Rate can not be less than Discounted Rate."))

def fetch_customer_po_and_set_in_user_remarks(doc, method):
    unique_so_list = []
    if len(doc.items) > 0:
        for row in doc.items:
            if row.sales_order and row.sales_order not in unique_so_list:
                unique_so_list.append(row.sales_order)
    
    po_no_list = []
    if len(unique_so_list)>0:
        for so in unique_so_list:
            customer_po_number = frappe.db.get_value("Sales Order", so, "po_no")
            if customer_po_number and customer_po_number not in po_no_list:
                po_no_list.append(customer_po_number)
    if len(po_no_list)>0:
        po_no_str = ", ".join(po_no_list)
    else :
        po_no_str = ""

    doc.custom_user_remarks = po_no_str

def set_export_with_gst_based_on_company_limit(doc, method):
    # run on first save, and later only when grand total changes,
    # so a manual tick/untick is kept if the total stays the same
    if doc.gst_category != "Overseas":
        return
    if not doc.is_new() and not doc.has_value_changed("grand_total"):
        return

    igst_limit = frappe.db.get_value("Company", doc.company, "custom_export_on_payment_of_igst_above_value")
    if not igst_limit:
        return

    if doc.grand_total >= igst_limit and not doc.is_export_with_gst:
        doc.is_export_with_gst = 1
        frappe.msgprint(
            # translatable message
            _("'Is Export With Payment of GST' has been checked automatically, as Grand Total has reached the company's IGST limit."),
            alert=True,
            indicator="blue",
        )
    elif doc.grand_total < igst_limit and doc.is_export_with_gst:
        doc.is_export_with_gst = 0
        frappe.msgprint(
            # translatable message
            _("'Is Export With Payment of GST' has been unchecked automatically, as Grand Total is below the company's IGST limit."),
            alert=True,
            indicator="orange",
        )
