from con_patron.musica_facade import MusicaFacade

# el cliente solo sabe esto
# no sabe nada de usuarios, canciones ni reproductor

app = MusicaFacade()
app.dar_play(1, "My Type")