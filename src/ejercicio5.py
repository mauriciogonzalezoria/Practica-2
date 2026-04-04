def calcular_envio(peso, zona):
    zona = zona.lower()

    if zona not in ["local", "regional", "nacional"]:
        return None

    if peso <= 1:
        precios = {
            "local": 500,
            "regional": 1000,
            "nacional": 2000
        }
    elif peso <= 5:
        precios = {
            "local": 1000,
            "regional": 2500,
            "nacional": 4500
        }
    else:
        precios = {
            "local": 2000,
            "regional": 5000,
            "nacional": 8000
        }

    return precios[zona]