import pygame
pygame.init()
pygame.mixer.music.load('CursoEmVideo-Python/Mundo-1/ex021.mp3')
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(4)