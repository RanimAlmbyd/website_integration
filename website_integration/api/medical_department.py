import frappe


@frappe.whitelist()
def get_departments():
    """Medical Departments for the AMH landing page.

    Runs under the calling user's permissions (the website-api role), so it
    cannot return more than that role is allowed to read.
    """
    return frappe.get_all(
        "Medical Department",
        fields=[
            "name",
            "patient_care_type",
            "custom_department_name_ar",
            "custom_description",
        ],
        order_by="department asc",
        limit_page_length=200,
        ignore_permissions=False,
    )
