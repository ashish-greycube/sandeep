import frappe

def after_migrate():
    custom_fields = {
        "Company": [
            {
				"fieldname":"custom_export_on_payment_of_igst_above_value",
				"label":"Export on Payment of IGST Above Value",
				"fieldtype":"Currency",
				"insert_after": "credit_limit",
				"is_custom_field":1,
				"is_system_generated":0
            }			
        ]
    }
    print("Creating Custom Fields...")
    for dt, fields in custom_fields.items():
        print("*******\n %s: " % dt, [d.get("fieldname") for d in fields])
    frappe.custom.doctype.custom_field.custom_field.create_custom_fields(custom_fields)