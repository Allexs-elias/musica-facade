# este archivo solo sabe verificar usuarios

class Usuarios:
    def verificar(self, usuario_id):
        usuarios_activos = [1, 2, 3]
        if usuario_id not in usuarios_activos:
            print("usuario no encontrado")
            return False
        return True