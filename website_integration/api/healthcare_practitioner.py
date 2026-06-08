import frappe
from frappe.utils import getdate, nowdate


@frappe.whitelist()
def get_doctors():
    """Active doctors for the AMH landing page.

    Runs under the calling user's permissions (the website-api role), so it
    cannot return more than that role is allowed to read.
    """
    rows = frappe.get_all(
        "Healthcare Practitioner",
        filters={"status": "Active"},
        fields=[
            "name",
            "practitioner_name",
            "designation",
            "department",
            "status",
            "custom_job_start_date_",
            "image",
        ],
        order_by="practitioner_name asc",
        limit_page_length=200,
        ignore_permissions=False,
    )

    today = getdate(nowdate())
    for d in rows:
        start = d.get("custom_job_start_date_")
        if start:
            start = getdate(start)
            # whole years elapsed, accounting for whether the anniversary passed
            years = today.year - start.year
            if (today.month, today.day) < (start.month, start.day):
                years -= 1
            d["experience_years"] = max(years, 0)
        else:
            d["experience_years"] = None

    return rows
