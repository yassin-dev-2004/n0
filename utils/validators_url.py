import validators

def validate_url(url: str) -> bool:
    """
    Vérifie si une URL est valide.
    Retourne True si valide, sinon False.
    """
    return bool(validators.url(url))  