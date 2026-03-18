from con_patron.usuarios import Usuarios
from con_patron.canciones import Canciones
from con_patron.reproductor import Reproductor
from con_patron.historial import Historial

# la facade es la que coordina todo
# el cliente solo habla con ella

class MusicaFacade:
    def __init__(self):
        self.usuarios = Usuarios()
        self.canciones = Canciones()
        self.reproductor = Reproductor()
        self.historial = Historial()

    def dar_play(self, usuario_id, cancion):

        # primero verificamos el usuario
        if not self.usuarios.verificar(usuario_id):
            return False

        # luego buscamos la cancion
        if not self.canciones.buscar(cancion):
            return False

        # si todo esta bien, reproducimos y guardamos
        self.reproductor.reproducir(cancion)
        self.historial.guardar(usuario_id, cancion)
        return True