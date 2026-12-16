import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60

# Colores
WHITE = (255, 255, 255)
GREEN = (0, 100, 50)

PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
BALL_SIZE = 12


def draw(screen, left_paddle, right_paddle, ball, font,
        left_score, right_score):
    """Dibuja los elementos del juego y actualiza la pantalla."""
    screen.fill(GREEN)
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (WIDTH//4, 20))
    screen.blit(right_text, (WIDTH*3//4, 20))

    pygame.display.flip()


def jugar():
    # Inicializar Pygame
    pygame.init()

    # Configuración de la pantalla
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pong")

    # Reloj para controlar la velocidad de actualización
    clock = pygame.time.Clock()

    # Configuración de las paletas
    paddle_speed = 6

    left_paddle = pygame.Rect(30, HEIGHT//2 - PADDLE_HEIGHT//2,
                            PADDLE_WIDTH, PADDLE_HEIGHT)
    right_paddle = pygame.Rect(WIDTH - 40, HEIGHT//2 - PADDLE_HEIGHT//2,
                            PADDLE_WIDTH, PADDLE_HEIGHT)

    # Configuración de la pelota
    ball = pygame.Rect(WIDTH//2, HEIGHT//2, BALL_SIZE, BALL_SIZE)
    ball_speed_x = 5
    ball_speed_y = 5

    # Marcador
    font = pygame.font.Font(None, 48)
    left_score = 0
    right_score = 0

    ejecutando = True

    # Bucle principal del juego
    while ejecutando:

        # Gestión de eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                ejecutando = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    ejecutando = False

        # Actualización del juego

        # Controles de las paletas
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and left_paddle.top > 0:
            left_paddle.y -= paddle_speed
        if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
            left_paddle.y += paddle_speed

        if keys[pygame.K_UP] and right_paddle.top > 0:
            right_paddle.y -= paddle_speed
        if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
            right_paddle.y += paddle_speed

        # Ajusta la posición para que no se salga de la pantalla
        left_paddle.clamp_ip(screen.get_rect())
        right_paddle.clamp_ip(screen.get_rect())

        # Movimiento de la pelota
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Colisiones de la pelota con las palas
        if ball.colliderect(left_paddle) and ball_speed_x < 0:
            ball_speed_x *= -1

        if ball.colliderect(right_paddle) and ball_speed_x > 0:
            ball_speed_x *= -1

        # Actualizar el marcador y reiniciar la pelota si se anota un punto
        if ball.left <= 0:
            right_score += 1
            ball.center = (WIDTH//2, HEIGHT//2)
            ball_speed_x *= -1

        if ball.right >= WIDTH:
            left_score += 1
            ball.center = (WIDTH//2, HEIGHT//2)
            ball_speed_x *= -1

        # Pantalla del juego
        draw(screen, left_paddle, right_paddle, ball, font,
            left_score, right_score)

        # Control de FPS
        clock.tick(FPS)

    # Fin del juego
    pygame.quit()


if __name__ == "__main__":
    jugar()