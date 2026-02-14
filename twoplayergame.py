import pygame, random,pyautogui, time
pygame.init()

WIDTH,HEIGHT=pyautogui.size()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("fly the rocket")

Bg1=pygame.image.load("space.jpg")
Bg1=pygame.transform.scale(Bg1,(WIDTH,HEIGHT))

rocket=pygame.image.load("rocket.png")
astronaut=pygame.image.load("astro.png")
rocket=pygame.transform.scale(rocket,(200,200))
astronaut=pygame.transform.scale(astronaut,(200,200))
print(rocket)

rx,ry=300,HEIGHT/2
ax,ay=WIDTH-500,HEIGHT/2
def display():
    screen.blit(Bg1,(0,0))
    screen.blit(rocket,(rx,ry))
    screen.blit(astronaut,(ax,ay))   
def main():
    global rx,ry,ax,ay
    left=pygame.Rect(300,HEIGHT/2,200,200)
    right=pygame.Rect(WIDTH-500,HEIGHT/2,200,200)
    while True:
        display()
        for i in pygame.event.get():
            print(i)
            if i.type==pygame.QUIT:
                pygame.quit()
            if i.type==pygame.KEYDOWN:
                if i.key==pygame.K_UP:
                    ry-=10
                if i.key==pygame.K_DOWN:
                    ry+=10
                if i.key==pygame.K_LEFT:
                    rx-=10
                if i.key==pygame.K_RIGHT:
                    rx-=10
                if i.key==pygame.K_w:
                    ay-=10
                if i.key==pygame.K_s:
                    ay+=10
                if i.key==pygame.K_a:
                    ax-=10
                if i.key==pygame.K_d:
                    ax-=10
        pygame.display.update()
main()  