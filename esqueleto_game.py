import pygame

ANCHO, ALTO = 800, 600
FPS = 60
COLOR_FONDO = (217, 184, 143)

def jugar():
    # Inicialización
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Juego Hola Mundo")
    reloj = pygame.time.Clock()

    ejecutando = True

    # Bucle del juego
    while ejecutando:

        # Gestión de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT: #cierre de la ventana
                ejecutando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE: #sale al pulsar ESC
                    ejecutando = False

        # Actualización del juego
        # aquí se desarrollaría toda la lógica del juego

        # Pantalla del juego
        pantalla.fill(COLOR_FONDO) # rellena la pantalla con un color de fondo
        pygame.display.flip() # actualiza la pantalla
        # Control de FPS (máx de 60 frames por segundo)
        reloj.tick(FPS)

    # Fin del juego, se llega aquí al salir del bucle
    pygame.quit()


if __name__ == "__main__":
    jugar()

