import pygame
from picamera2 import Picamera2

# Start camera ONCE, before the loop, no preview
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
picam2.configure(config)
picam2.start()

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

try:
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frame = picam2.capture_array()            # shape (480, 640, 3)
        frame = frame[:, :, ::-1]                 # BGR -> RGB (RGB888 is actually BGR order)
        surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
        screen.blit(surface, (0, 0))
        pygame.display.flip()
        clock.tick(30)
finally:
    picam2.stop()
    picam2.close()
    pygame.quit()
