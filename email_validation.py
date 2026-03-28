import re

# Regex pattern for validating an email
email_regex = re.compile(
    r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
)

def validate_email(email):
    """Validate the given email using regex."""
    return bool(email_regex.match(email))
