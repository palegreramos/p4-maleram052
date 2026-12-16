import pygame

ANCHO, ALTO = 800, 600
FPS = 60
COLOR_FONDO = (0, 0, 0)
VELOCIDAD = 5


def jugar():
    # Inicialización
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Movimiento de una imagen")
    reloj = pygame.time.Clock()

    # Carga de la imagen
    pelota = pygame.image.load("images/bola_transparente.png").convert_alpha()
    # convert_alpha(): adapta el formato de la imagen conservando su transparencia, si la tiene

    # Coordenadas iniciales de la imagen
    x, y = 200, 200

    ejecutando = True

    # Bucle del juego
    while ejecutando:

        # Gestión de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:  # cierre de la ventana
                ejecutando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:  # sale al pulsar ESC
                    ejecutando = False

        # Actualización del juego
        teclas = pygame.key.get_pressed() # obtiene el estado de todas las teclas

        if teclas[pygame.K_LEFT]:
            x -= VELOCIDAD
        if teclas[pygame.K_RIGHT]:
            x += VELOCIDAD
        if teclas[pygame.K_UP]:
            y -= VELOCIDAD
        if teclas[pygame.K_DOWN]:
            y += VELOCIDAD

        # Pantalla del juego
        pantalla.fill(COLOR_FONDO)
        pantalla.blit(pelota, (x, y)) # dibuja la imagen en la pantalla en las coordenadas (x, y)
        pygame.display.flip()

        # Control de FPS
        reloj.tick(FPS)

    # Fin del juego
    pygame.quit()


if __name__ == "__main__":
    jugar()