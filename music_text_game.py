import pygame

ANCHO, ALTO = 800, 600
FPS = 60
COLOR_FONDO = (217, 184, 143)
COLOR_TEXTO = (80, 50, 30)


class Juego:

    def __init__(self):
        # Inicialización
        pygame.init()
        self.pantalla = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption("Texto y música")
        self.reloj = pygame.time.Clock()

        self.ejecutando = True
        self.mostrar_instrucciones = True

        self.cargar_textos()
        self.cargar_musica()

    def cargar_textos(self):
        # Textos
        fuente_titulo = pygame.font.SysFont("consolas", 40)
        fuente = pygame.font.SysFont("consolas", 24)

        self.titulo = fuente_titulo.render("Juego con Pygame", True, COLOR_TEXTO)
        self.instrucciones = fuente.render("INSTRUCCIONES", True, COLOR_TEXTO)
        self.texto1 = fuente.render("SUPR - Detener música", True, COLOR_TEXTO)
        self.texto2 = fuente.render("INS - Iniciar música", True, COLOR_TEXTO)
        self.texto3 = fuente.render("ESC - Salir del juego", True, COLOR_TEXTO)
        self.inicio = fuente.render("Pulsa una tecla para comenzar", True, COLOR_TEXTO)

    def cargar_musica(self):
        # Música de fondo
        pygame.mixer.music.load("music/codigo_music_Fortunate Note - Silent Partner.ogg")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def gestionar_eventos(self):
        # Gestión de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.ejecutando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.ejecutando = False
                elif self.mostrar_instrucciones:
                    self.mostrar_instrucciones = False
                elif evento.key == pygame.K_DELETE:
                    pygame.mixer.music.stop()
                elif evento.key == pygame.K_INSERT:
                    pygame.mixer.music.play(-1)

    def actualizar(self):
        # Aquí se desarrollaría toda la lógica del juego
        pass

    def dibujar_texto_centrado(self, texto, y):
        rect_texto = texto.get_rect(center=(ANCHO // 2, y))
        self.pantalla.blit(texto, rect_texto)

    def dibujar(self):
        # Pantalla del juego
        self.pantalla.fill(COLOR_FONDO)

        if self.mostrar_instrucciones:
            self.dibujar_texto_centrado(self.titulo, 100)
            self.dibujar_texto_centrado(self.instrucciones, 200)
            self.dibujar_texto_centrado(self.texto1, 250)
            self.dibujar_texto_centrado(self.texto2, 290)
            self.dibujar_texto_centrado(self.texto3, 330)
            self.dibujar_texto_centrado(self.inicio, 500)

        pygame.display.flip()

    def jugar(self):
        # Bucle del juego
        while self.ejecutando:
            self.gestionar_eventos()
            self.actualizar()
            self.dibujar()

            # Control de FPS (máx de 60 frames por segundo)
            self.reloj.tick(FPS)

        # Fin del juego
        pygame.quit()


if __name__ == "__main__":
    juego = Juego()
    juego.jugar()