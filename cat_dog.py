import pygame
import sys

# Inicialización
pygame.init()
ventana = pygame.display.set_mode((1500, 700))
pygame.display.set_caption("CAT_DOG")

# Colores y fuente
AZUL = (16,177,228)
NARANJA = (255, 183, 145)
AMARILLO = (255, 255, 100)
VERDE = (214,255,112)
ROJO = (255, 255, 204)
fuente = pygame.font.SysFont("Cherri Liney", 36)

# Cargar imágenes
scull_img1 = pygame.image.load("C:\\Users\\leoncio\\Pictures\\proy1\\michi.png")
scull_img2 = pygame.image.load("C:\\Users\\leoncio\\Pictures\\proy1\\dog_stkr.png")
hand_img = pygame.image.load("C:\\Users\\leoncio\\Pictures\\proy1\\hand.png")

# Lista de pelotas (mascotas)
pelotas = [scull_img1, scull_img2]
pelota_seleccionada = 0

# Variables de juego
clock = pygame.time.Clock()
bates = []

# Funciones
def crear_juego():
    global scull_img, scullrect, speed, bates
    scull_img = pelotas[pelota_seleccionada]
    scullrect = scull_img.get_rect()
    scullrect.topleft = (0, 0)
    speed = [4, 4]
    bates = [hand_img.get_rect(topleft=(240, 610))]  # Un solo bate por defecto

def dibujar_texto(texto, color, y):
    render = fuente.render(texto, True, color)
    x = ventana.get_width() // 2 - render.get_width() // 2
    ventana.blit(render, (x, y))

def menu_principal():
    global pelota_seleccionada
    seleccion = 0
    opciones = ["JUGAR", "CAMBIAR MASCOTA", "SALIR"]
    
    while True:
        ventana.fill(NARANJA)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                if event.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                if event.key == pygame.K_RETURN:
                    if seleccion == 0:
                        return "jugando"
                    elif seleccion == 1:
                        pelota_seleccionada = (pelota_seleccionada + 1) % len(pelotas)
                    elif seleccion == 2:
                        pygame.quit()
                        sys.exit()

        for i, texto in enumerate(opciones):
            color = AMARILLO if i == seleccion else AZUL
            dibujar_texto(texto, color, 220 + i * 85)

        # Mostrar mascota seleccionada
        ventana.blit(pelotas[pelota_seleccionada], (ventana.get_width()//5 - 50, 50))

        pygame.display.flip()
        clock.tick(240)

def pantalla_game_over():
    seleccion = 0
    opciones = ["VOLVER A JUGAR", "MENU", "SALIR"]
    
    while True:
        ventana.fill(NARANJA)
        dibujar_texto("¡Lo mataste, GAME OVER!", AZUL, 100)
        #Seleccion en menu game obver
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                if event.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                if event.key == pygame.K_RETURN:
                    if seleccion == 0:
                        return "jugando"
                    elif seleccion == 1:
                        return "menu"
                    elif seleccion == 2:
                        pygame.quit()
                        sys.exit()

        for i, texto in enumerate(opciones):
            color = AZUL if i == seleccion else AMARILLO
            dibujar_texto(texto, color, 200 + i * 50)

        pygame.display.flip()
        clock.tick(240)

def juego():
    crear_juego()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        for bate in bates:
            if keys[pygame.K_LEFT] and bate.left > 0:
                bate.move_ip(-4, 0)
            if keys[pygame.K_RIGHT] and bate.right < ventana.get_width():
                bate.move_ip(4, 0)

        scullrect.move_ip(speed)

        # Rebote en bordes
        if scullrect.left < 0 or scullrect.right > ventana.get_width():
            speed[0] = -speed[0]
        if scullrect.top < 0:
            speed[1] = -speed[1]
        if scullrect.bottom > ventana.get_height():
            return "game_over"

        # Rebote con bate
        for bate in bates:
            if bate.colliderect(scullrect) and speed[1] > 0:
                speed[1] = -speed[1]

        # Dibujar pantalla
        ventana.fill(VERDE)
        ventana.blit(scull_img, scullrect)
        for bate in bates:
            ventana.blit(hand_img, bate)
        pygame.display.flip()
        clock.tick(130)

# ===== EJECUCIÓN PRINCIPAL =====
estado = "menu"
while True:
    if estado == "menu":
        estado = menu_principal()
    elif estado == "jugando":
        estado = juego()
    elif estado == "game_over":
        estado = pantalla_game_over()
