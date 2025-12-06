KEYWORDS = [
    "html",
    "css",
    "javascript",
    "js",
    "php",
    "frontend",
    "front end",
    "ويب",
    "موقع",
    "تطوير موقع",
    "برمجة موقع",
    "ادارة",
    "إدارة",
    "administration",
    "administrative",
    "assistant",
    "مسؤول",
    "اداري",
    "سكرتارية"
]

def is_relevant_job(title, description):
    """
    Checks if the job is relevant based on keywords in title or description.
    """
    text = (title + " " + description).lower()
    for keyword in KEYWORDS:
        if keyword in text:
            return True
    return False
