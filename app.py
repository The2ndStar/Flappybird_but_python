import pygame
from sys import exit
import random


#game variable
screen_width = 360
screen_height = 640

#bird class
bird_x = screen_width/8
bird_y = screen_height/2
bird_width = 34
bird_height = 24

class Bird(pygame.Rect) :
    def __init__(self,img) :
        pygame.Rect.__init__(self, bird_x, bird_y, bird_width, bird_height)
        self.img = img

#pipe class
pipe_x = screen_width
pipe_y = 0
pipe_width = 64
pipe_height = 512

class Pipe(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self,pipe_x,pipe_y,pipe_width,pipe_height)
        self.img = img
        self.passed = False

#load Image
bg_img = pygame.image.load("flappybirdbg.png")
bird_img = pygame.image.load("flappybird.png")
bird_img = pygame.transform.scale(bird_img,(bird_width,bird_height))
top_pipe_img = pygame.image.load("toppipe.png")
top_pipe_img = pygame.transform.scale(top_pipe_img,(pipe_width,pipe_height))
bottom_pipe_img = pygame.image.load("bottompipe.png")
bottom_pipe_img = pygame.transform.scale(bottom_pipe_img,(pipe_width,pipe_height))


#gamelogic
bird = Bird(bird_img)
pipes = []
velocity_x = -2
velocity_y = 0
gravity = 0.4
score = 0 
gameover = False

def draw() :
    screen.blit(bg_img,(0,0))
    screen.blit(bird.img,bird)

    for pipe in pipes :
        screen.blit(pipe.img, pipe)

    score_text = str(int(score))
    if gameover :
        score_text = "Game Over : " + score_text

    score_font = pygame.font.SysFont("Comic Sans MS", 45)
    score_render = score_font.render(score_text, True, "white")
    screen.blit(score_render, (5, 0))

def move():
    global velocity_y,score,gameover
    velocity_y += gravity
    bird.y += velocity_y
    bird.y = max(bird.y,0)


    if bird.y > screen_height :
        gameover = True
        return

    for pipe in pipes :
        screen.blit(pipe.img , pipe)
        pipe.x += velocity_x
        
        if not pipe.passed and bird.x > pipe.x + pipe.width :
            score += 0.5
            pipe.passed = True

        if bird.colliderect(pipe) :
            gameover = True
            return

    while len(pipes) > 0 and pipes[0].x + pipe_width < 0 :
        pipes.pop(0)


def create_pipes():
    random_pipe_y = pipe_y -pipe_height/4 - random.random()*(pipe_height/2)
    opening_space = screen_height/4

    top_pipe = Pipe(top_pipe_img)
    top_pipe.y = random_pipe_y
    pipes.append(top_pipe)

    bottom_pipe = Pipe(bottom_pipe_img)
    bottom_pipe.y = top_pipe.y + top_pipe.height + opening_space
    pipes.append(bottom_pipe)

    print(len(pipes))

pygame.init()
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

create_pipes_timer = pygame.USEREVENT + 0
pygame.time.set_timer(create_pipes_timer,1500)


while True :
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            pygame.quit()
            exit()
        
        if event.type == create_pipes_timer and not gameover:
            create_pipes()

        if event.type == pygame.KEYDOWN :
            if event.key in (pygame.K_SPACE, pygame.K_x , pygame.K_UP) :
                velocity_y = -6

                if gameover :
                    bird.y = bird_y
                    pipes.clear()
                    score = 0
                    gameover = False

    if not gameover :
        move()
        draw()
        pygame.display.update()
        clock.tick(60)
    
    
    
    