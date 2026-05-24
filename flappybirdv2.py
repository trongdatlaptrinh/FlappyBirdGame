import pygame
from random import randint

pygame.init()
WIDTH,HEIGHT = 400,600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Flappy Bird')
running = True
GREEN = (0,200,0)
BLUE = (0,0,255)
RED = (255,0,0)
BLACK = (0,0,0)
YELLOW = (255,255,0)

clock = pygame.time.Clock()

TUBE_WIDTH = 50
TUBE_VELOCITY = 3
TUBE_GAP = 150

tube1_x = 600
tube2_x = 800
tube3_x = 1000

BIRD_X = 50
bird_y = 450

SAND_X = 0
SAND_Y = 550

tube1_height = randint(100,400)
tube2_height = randint(100,400)
tube3_height = randint(100,400)

BIRD_WIDTH = 35
BIRD_HEIGHT = 35

SAND_WIDTH = 400
SAND_HEIGHT = 50

bird_drop_velocity = 0
GRAVITY = 0.5 

score = 0
font = pygame.font.SysFont('sans',20)

tube1_pass = False
tube2_pass = False
tube3_pass = False

background_image = pygame.image.load("background.png")
bird_image = pygame.image.load("bluebird.png")
bird_image = pygame.transform.scale(bird_image,(BIRD_WIDTH,BIRD_HEIGHT))
sand_image = pygame.image.load("sand.png")
sand_image = pygame.transform.scale(sand_image,(SAND_WIDTH,SAND_HEIGHT))


tube1_rect_image = pygame.image.load("tubegreen.png")
tube2_rect_image  = pygame.image.load("tubered.png")
tube3_rect_image  = pygame.image.load("tubegreen.png")

tube1_inv_image = pygame.image.load("tubegreen.png")
tube2_inv_image = pygame.image.load("tubered.png")
tube3_inv_image = pygame.image.load("tubegreen.png")

game_over_image = pygame.image.load("gameover.png")
game_over_image = pygame.transform.scale(game_over_image,(200,50))

message = pygame.image.load("message.png")
message = pygame.transform.scale(message,(400,200))

game_state = "getready"

icon = pygame.image.load('favicon.ico') 
pygame.display.set_icon(icon)

while running:
    clock.tick(60)
    screen.fill(GREEN)
    screen.blit(background_image,(0,0))
 
    # Draw tube
    if game_state == "getready":
        bird_rect = screen.blit(bird_image,(BIRD_X,bird_y))
        sand_rect = screen.blit(sand_image,(SAND_X,SAND_Y))

        gr_x = (WIDTH - message.get_width())//2
        gr_y = (HEIGHT - message.get_height())//2
        screen.blit(message,(gr_x,gr_y))

        play_txt = font.render("PRESS SPACE TO PLAY",True,BLACK)
        screen.blit(play_txt,(100,450))

    elif game_state == "playing":
        tube1_rect_image = pygame.transform.scale(tube1_rect_image,(TUBE_WIDTH,tube1_height))
        tube1_rect = screen.blit(tube1_rect_image,(tube1_x,0))
        tube2_rect_image  = pygame.transform.scale(tube2_rect_image,(TUBE_WIDTH,tube2_height))
        tube2_rect = screen.blit(tube2_rect_image,(tube2_x,0))
        tube3_rect_image  = pygame.transform.scale(tube3_rect_image,(TUBE_WIDTH,tube3_height))
        tube3_rect = screen.blit(tube3_rect_image,(tube3_x,0))

        # Draw tube inverse
        tube1_inv_image = pygame.transform.scale(tube1_inv_image,(TUBE_WIDTH,HEIGHT - tube1_height - TUBE_GAP))
        tube1_inv = screen.blit(tube1_inv_image,(tube1_x,tube1_height + TUBE_GAP))
        tube2_inv_image = pygame.transform.scale(tube2_inv_image,(TUBE_WIDTH,HEIGHT - tube2_height - TUBE_GAP))
        tube2_inv = screen.blit(tube2_inv_image,(tube2_x,tube2_height + TUBE_GAP))
        tube3_inv_image = pygame.transform.scale(tube3_inv_image,(TUBE_WIDTH,HEIGHT - tube3_height - TUBE_GAP))
        tube3_inv = screen.blit(tube3_inv_image,(tube3_x,tube3_height + TUBE_GAP))
        
        # move tube to the left
        tube1_x = tube1_x - TUBE_VELOCITY
        tube2_x = tube2_x - TUBE_VELOCITY
        tube3_x = tube3_x - TUBE_VELOCITY

        # draw sand
        sand_rect = screen.blit(sand_image,(SAND_X,SAND_Y))

        # draw bird
        bird_rect = screen.blit(bird_image,(BIRD_X,bird_y))

        # bird falls
        bird_y += bird_drop_velocity
        bird_drop_velocity += GRAVITY

        # generate new tubes
        if tube1_x < -TUBE_WIDTH:
            tube1_x = 550
            tube1_height = randint(100,400)
            tube1_pass = False
        if tube2_x < -TUBE_WIDTH:
            tube2_x = 550
            tube2_pass = False
            tube2_height = randint(100,400)
        if tube3_x < -TUBE_WIDTH:
            tube3_x = 550
            tube3_height = randint(100,400)
            tube3_pass = False
        
        score_txt = font.render("Score: " + str(score),True,BLACK)
        screen.blit(score_txt,(5,5))

        # update score
        if tube1_x + TUBE_WIDTH <= BIRD_X and tube1_pass == False:
            score += 1
            tube1_pass = True
        if tube2_x + TUBE_WIDTH <= BIRD_X and tube2_pass == False:
            score += 1
            tube2_pass = True
        if tube3_x + TUBE_WIDTH <= BIRD_X and tube3_pass == False:
            score += 1
            tube3_pass = True


        # check collision
        for tube in [tube1_rect,tube2_rect,tube3_rect,tube1_inv,tube2_inv,tube3_inv,sand_rect]:
            if bird_rect.colliderect(tube):
                game_state = "gameover"
                TUBE_VELOCITY = 0
                bird_drop_velocity = 0
    elif game_state == "gameover":
        pausing = True
        # Hiển thị thông báo game over và điểm
        go_x = (WIDTH - game_over_image.get_width())//2
        go_y = 200
        screen.blit(game_over_image,(go_x,go_y))
        score_display = font.render("SCORE: " + str(score),True,BLACK)
        screen.blit(score_display,(150,300))
        press_space_txt = font.render("TAP SPACE TO TRY AGAIN",True,BLACK)
        screen.blit(press_space_txt,(100,400))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                #reset
                if game_state == "getready":
                    game_state = "playing"
                    bird_drop_velocity = -10
                elif game_state == "playing":
                    bird_drop_velocity = -10
                elif game_state == "gameover":
                    game_state = "getready"
                    bird_y = 400
                    TUBE_VELOCITY = 3
                    tube1_x = 600
                    tube2_x = 800
                    tube3_x = 1000
                    score = 0
                bird_drop_velocity = 0
                bird_drop_velocity -= 10
    
    pygame.display.flip()

pygame.quit()