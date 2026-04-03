def convertir_a_segundos(duracion):
    minutos, segundos = duracion.split(':')
    return int(minutos) * 60 + int(segundos) 

def convertir_a_min_seg(total_segundos):
    minutos = total_segundos//60
    segundos = total_segundos % 60
    return minutos, segundos    

def analizar_playlist(playlist):
    total_segundos=0
    
    max_cancion = None
    min_cancion = None
    
    for cancion in playlist:
        seg = convertir_a_segundos(cancion['duration'])
        total_segundos += seg

        if max_cancion is None or seg > min_cancion[1]:
            max_cancion = (cancion['title'],seg)
            
        if min_cancion is None or seg < min_cancion[1]:
            min_cancion = (cancion["title"], seg)

    minutos, segundos = convertir_a_min_seg(total_segundos)

    return minutos, segundos, max_cancion, min_cancion