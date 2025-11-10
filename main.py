import pygame, sys
import view
from button import Button
from blackjack import Card, Deck, Player, Game

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Blackjack")

try:
    HIT_IMG = pygame.image.load("assets/Hit button.png")
    STAND_IMG = pygame.image.load("assets/Stand button.png")
    PLAY_IMG = pygame.image.load("assets/Play Rect.png")
    QUIT_IMG = pygame.image.load("assets/Quit Rect.png")
except pygame.error as e:
    print(f"Error loading asset: {e}")
    HIT_IMG = pygame.Surface((200, 100)); HIT_IMG.fill((100,200,100))
    STAND_IMG = pygame.Surface((200, 100)); STAND_IMG.fill((200,100,100))
    PLAY_IMG = pygame.Surface((300, 150)); PLAY_IMG.fill((100,100,200))
    QUIT_IMG = pygame.Surface((300, 150)); QUIT_IMG.fill((200,100,100))

game = Game()

def play():
    
    PLAY_BACK = Button(image=None, pos=(148, 40),
                       text_input="BACK TO MENU", font=view.get_font(55), base_color="#FFE9BC", hovering_color="#1A555A")
    HIT_BUTTON = Button(image=HIT_IMG, pos=(1150, 300),
                        text_input="Hit", font=view.get_font(55), base_color="#1A555A", hovering_color="white")
    STAND_BUTTON = Button(image=STAND_IMG, pos=(1150, 400),
                          text_input="Stand", font=view.get_font(55), base_color="#FFE9BC", hovering_color="white")
    PLAY_AGAIN_BUTTON = Button(image=PLAY_IMG, pos=(640, 360),
                               text_input="PLAY AGAIN", font=view.get_font(75), base_color="#FFE9BC", hovering_color="white")
    
    game.start_game()

    while True:
        PLAY_MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BACK.checkForInput(PLAY_MOUSE_POS):
                    main_menu()
                    return
                if not game.is_game_over:
                    if HIT_BUTTON.checkForInput(PLAY_MOUSE_POS):
                        game.player_turn()
                    if STAND_BUTTON.checkForInput(PLAY_MOUSE_POS):
                        game.player_stand()
                else:
                    if PLAY_AGAIN_BUTTON.checkForInput(PLAY_MOUSE_POS):
                        game.start_game()
        
        view.draw_play_screen(SCREEN, PLAY_MOUSE_POS, PLAY_BACK, HIT_BUTTON, STAND_BUTTON, PLAY_AGAIN_BUTTON, game=game)
        pygame.display.update()

def main_menu():
    
    PLAY_BUTTON = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(640, 350),
                        text_input="PLAY", font=view.get_font(75), base_color="#FFE9BC", hovering_color="white")
        
    QUIT_BUTTON = Button(image=pygame.image.load("assets/Quit Rect.png"), pos=(640, 500),
                        text_input="QUIT", font=view.get_font(75), base_color="#FFE9BC", hovering_color="white")
    
    while True:     
        MENU_MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()

        view.draw_main_menu(SCREEN, MENU_MOUSE_POS, PLAY_BUTTON, QUIT_BUTTON)
        pygame.display.update()

main_menu()

 
