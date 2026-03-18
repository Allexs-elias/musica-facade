# este archivo solo sabe buscar canciones

class Canciones:
    def buscar(self, cancion):
        canciones = ["Spectator", "RAWFEAR", "My Type"]
        if cancion not in canciones:
            print("cancion no encontrada")
            return False
        return True