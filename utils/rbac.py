ROLE_PERMISSIONS = {
    "Admin": ["finance", "hr", "security", "public"],
    "Finance": ["finance", "public"],
    "HR": ["hr", "public"],
    "Intern": ["public"]
}


def get_allowed_departments(role):
    return ROLE_PERMISSIONS.get(role, [])