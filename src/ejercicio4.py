def validar_email(email):
    #1. Exactamente un @
    if email.count('@') !=1:
        return False
    
    #2. No empieza ni termina con @
    if email.startswith('@') or email.endswith('@'):
        return False
    
    #Separar usuario y dominio
    usuario, dominio= email.split('@')
    
    #3. Al menos un caracter antes del @
    if len(usuario) == 0:
        return False
    
    #4. Debe haber al menos un punto en el dominio
    if '.' not in dominio:
        return False
    #5. No empieza ni termina con ..
    if email.startswith('..') or email.endswith('..'):
        return False
    
    #6. Parte final despues del ultimo punto
    partes = dominio.split('.')
    if len(partes[-1]) < 2:
        return False
    
    return True