import pygame
pygame.init()
SCREEN_WIDTH,SCREEN_HEIGHT=500,700
surface=pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH))
pygame.display.set_caption("ADDING IMAGES")
background=pygame.transform.scale(
    pygame.image.load("background.jpg").convert(),
    (SCREEN_HEIGHT,SCREEN_WIDTH))
apple=pygame.transform.scale(
    pygame.image.load("apple.jpg").convert_alpha(),(200,200))

apple_pos=apple.get_rect(center=(SCREEN_WIDTH //2,SCREEN_HEIGHT //2 -30))

text=pygame.font.Font(None,49).render("HELLO WORLD",True,pygame.Color("black"))
text_pos=text.get_rect(center=(SCREEN_WIDTH //2,SCREEN_HEIGHT //2 +130))

def game():
    clock=pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
        surface.blit(background,(0,0))
        surface.blit(apple,apple_pos)
        surface.blit(text,text_pos)
        pygame.display.flip()
        clock.tick(20)
if __name__=='__main__':
    game()                