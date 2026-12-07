import sys
import pygame
import random


class Snowflake(pygame.sprite.Sprite):

    def __init__(self,width):
        super().__init__()
        
        self.rad = random.randint(6,15)
        self.x = random.uniform(self.rad,width - self.rad)
        self.y = self.rad
        self.speed = random.uniform(75,125)

        self.image = pygame.Surface((2*self.rad, 2*self.rad), pygame.SRCALPHA)
        pygame.draw.circle(self.image,(250,250,250),(self.rad,self.rad),self.rad)
        
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)

    def update(self, dt):
        self.y += self.speed * dt
        self.rect.centery = round(self.y)


    def is_clicked(self, position):
        return self.rect.collidepoint(position)

    def is_out_of_bounds(self, height):
        return self.rect.bottom >= height
    
pygame.init()
size = (w,h) = (400,300)
screen = pygame.display.set_mode(size)

snowflakes = pygame.sprite.Group()
snowflakes.add(Snowflake(w))

clock = pygame.time.Clock()

pygame.display.set_caption('Hello')


running = True

spawn_timer = 0
nextspawn = 0

a = 2
b = 4

score = 0
goodclicks = 0
badclicks = 0
accuracy = 100

font = pygame.font.Font(None, 20)

while running:

        

    dt = clock.tick(60)/1000

    if nextspawn == 0:
        nextspawn = random.uniform(a,b)  

    spawn_timer += dt
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN:

            if not any(s.is_clicked(event.pos) for s in list(snowflakes)):
                badclicks += 1

            for snowflake in list(snowflakes):
                if snowflake.is_clicked(event.pos):
                    snowflake.kill()
                    score += 1
                    goodclicks +=1
            
            if badclicks != 0:
                accuracy = goodclicks/(goodclicks + badclicks) * 100


    if spawn_timer >= nextspawn:
        snowflakes.add(Snowflake(w))
        spawn_timer = 0
        nextspawn = 0
        a /= 1.05
        b /= 1.1

    snowflakes.update(dt)

    for snowflake in list(snowflakes):
        if snowflake.is_out_of_bounds(h):
            running = False

    
    screen.fill((0,0,0))
    snowflakes.draw(screen)
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    acc_text = font.render(f"Accuracy: {accuracy:.3g}%", True, (255,255,255))
    screen.blit(score_text, (10,10))
    screen.blit(acc_text, (10,25))

    pygame.display.flip()

pygame.quit()