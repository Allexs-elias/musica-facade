# sin patron, todo en una sola funcion
# el problema es que esta funcion lo sabe y hace todo

def reproducir(usuario_id, cancion):

    # verifica si el usuario existe
    usuarios_activos = [1, 2, 3]
    if usuario_id not in usuarios_activos:
        print("usuario no encontrado")
        return False

    # busca la cancion
    canciones = ["Spectator", "RAWFEAR", "My Type"]
    if cancion not in canciones:
        print("cancion no encontrada")
        return False

    # reproduce
    print(f"reproduciendo {cancion}...")

    # guarda el historial
    print(f"[registro] el usuario {usuario_id} escucho {cancion}")

    return True

# asi se usa
reproducir(1, "My Type")