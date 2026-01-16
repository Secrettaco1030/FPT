
#Program Name: Ninja Frog Game
#Program Description:Uses different gamestates to show different screens and shows ninja frog and saw
#Reference:Cheat Sheet
#Known bugs:


import pygame
pygame.init()
clock = pygame.time.Clock()
running=True
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 667
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
MENU="Menu"
GAME="Game"
game_state=MENU
#Uses the gamestates to show different screens
font1=pygame.font.Font("fonts/minecraft.ttf",32)
title_font=pygame.font.Font("fonts/minecraft.ttf",48)
background=pygame.image.load("images/nfbg.jpg")
#sets the image as a background
background=pygame.transform.scale(background,(SCREEN_WIDTH,SCREEN_HEIGHT))
screen.blit(background,(0,0))
background_music=pygame.mixer.Sound("sounds/menumusic.mp3")
for i in range(3):
    background_music.play(-1)


while running:
    mousepressed=False
    mouseX, mouseY = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepressed=True
    if game_state==MENU and event.type == pygame.MOUSEBUTTONDOWN:
        game_state=GAME
    if game_state==MENU:
        title_text=title_font.render("NINJA FROG'S ADVENTURE",True,(255,255,255))
        #creates title using given font
        screen.blit(title_text,(120,100))
        start_text=title_font.render("Press to Start",True,(255,255,255))
        screen.blit(start_text,(150,400))
        instructions=pygame.image.load("images/instructions.png")
        screen.blit(instructions,(150,200))





    elif game_state==GAME:
        background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        #puts the background
        screen.blit(background, (0, 0))
        ninja_frog = pygame.image.load("images/idle02.png")
        #variable for ninja frog
        ninja_frog = pygame.transform.scale(ninja_frog, (96, 96))
        #makes the ninja frog the required size
        screen.blit(ninja_frog, (600, 450))
        saw = pygame.image.load("images/saw01.png")
        saw = pygame.transform.scale(saw, (45, 45))
        screen.blit(saw, (250, 250))
        sound=pygame.mixer.Sound("sounds/jump.wav")
        #loads the sound file into the variables
        pygame.display.update()




    clock.tick(60)

    pygame.display.flip()




