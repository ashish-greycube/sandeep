# Copies old Source and Campaign values into the UTM fields that replaced them in v16.
# ERPNext moves only the Lead Source and Campaign lists, not the values saved on each document.
import frappe

# doctype: {old v15 field: new v16 field}
FIELD_MAP = {
	"Lead": {"source": "utm_source", "campaign_name": "utm_campaign"},
	"Opportunity": {"source": "utm_source", "campaign": "utm_campaign"},
	"Quotation": {"source": "utm_source", "campaign": "utm_campaign"},
	"Sales Order": {"source": "utm_source", "campaign": "utm_campaign"},
	"Sales Invoice": {"source": "utm_source", "campaign": "utm_campaign"},
	"Delivery Note": {"source": "utm_source", "campaign": "utm_campaign"},
	"POS Invoice": {"source": "utm_source", "campaign": "utm_campaign"},
	"POS Profile": {"campaign": "utm_campaign"},
}


def execute():
	"""Fill only empty UTM fields, so values entered in v16 are never overwritten."""
	for doctype, fields in FIELD_MAP.items():
		for old, new in fields.items():
			# a site first installed on v16 never had the old columns
			if not (frappe.db.has_column(doctype, old) and frappe.db.has_column(doctype, new)):
				continue

			frappe.db.sql(
				f"""
				UPDATE `tab{doctype}` SET `{new}` = `{old}`
				WHERE IFNULL(`{old}`, '') != '' AND IFNULL(`{new}`, '') = ''
				"""
			)
