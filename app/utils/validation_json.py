def normalize_json(data):
    """
    Transforme le JSON reçu en dictionnaire.
    Si c'est une liste, on prend le premier élément.
    Si ce n'est ni une liste ni un dict, renvoie None.
    """
    if isinstance(data, dict):
        return data
    elif isinstance(data, list) and len(data) > 0:
        return data[0]
    return None
