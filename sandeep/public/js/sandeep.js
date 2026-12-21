// Desk banner showing the company of the current session, so users don't enter data in the wrong company.

// Adds the banner above the page's scrolling area, so it stays visible and covers nothing.
async function show_company_banner() {
    const company = frappe.defaults.get_default("company");
    if (!company) return;

    const res = await frappe.db.get_value("Company", company, "custom_company_banner_color");
    const color = (res.message && res.message.custom_company_banner_color) || "#0f0f0f";

    // stack banner and page in one column; the page takes the height left below the banner
    $(".main-section")
        .wrap($("<div>").css({ display: "flex", flexDirection: "column", width: "100%", minWidth: 0, height: "100dvh" }))
        .css({ flex: "1 1 0", minHeight: 0 });
    $("<div class='sandeep-company-banner'>")
        .css({ textAlign: "center", fontSize: "16px", padding: "8px", background: color, color: "#ffffff" })
        .text(`Current Session Company is ${company}`)
        .insertBefore(".main-section");
}

// wait for the desk toolbar, as v16 builds the page header there
$(document).one("toolbar_setup", show_company_banner);
