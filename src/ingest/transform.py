def normalise_email(email: str) -> str:
    """Trim whitespace and lowercase an email string."""
    return email.strip().lower()