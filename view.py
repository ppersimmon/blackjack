import pygame
import os
from button import Button

def get_font(size):
    try:
        return pygame.font.Font("font/Tokyo.ttf", size)
    except FileNotFoundError:
        print("Font 'font/Tokyo.ttf' not found. Using default font.")
        return pygame.font.Font(None, size)

_CARD_CASH = {}

def _load_card_img(path, size=(100,150)):
    key = (path, size)
    if key in _CARD_CASH:
        return _CARD_CASH[key]
    try:
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.smoothscale(img, size)
        _CARD_CASH[key] = img
        return img
    except Exception as e:
        print(f"Error loading image {path}: {e}")
        return None
    
def get_card_img(card, back=False):
    if back:
        back_path = os.path.join("assets", "cards", "back.png")
        return _load_card_img(back_path)
    
    if card is None:
        return None
    
    value = str(card.value).lower().replace(" ", "_")
    suit = str(card.suit).lower().replace(" ", "_")
    file_name = f"{value}_of_{suit}.png"
    path = os.path.join("assets", "cards", file_name)
    return _load_card_img(path)

def draw_card_surface(card):
    SURFACE = pygame.Surface((100, 150), pygame.SRCALPHA)
    SURFACE.fill("white")
    pygame.draw.rect(SURFACE, "black", SURFACE.get_rect(), 2)
    LABEL_VALUE = get_font(18).render(f"{card.value} of", True, "black")
    LABEL_SUIT = get_font(18).render(f"{card.suit} of", True, "black")
    SURFACE.blit(LABEL_VALUE, (6, 10))
    SURFACE.blit(LABEL_SUIT, (6, 36))
    return SURFACE

def draw_main_menu(SCREEN, mouse_pos, play_button, quit_button):
    SCREEN.fill("cadetblue4")
    
    MENU_TEXT = get_font(170).render("BLACKJACK", True, "#1A555A")
    MENU_RECT = MENU_TEXT.get_rect(center=(640, 150))
    SCREEN.blit(MENU_TEXT, MENU_RECT)

    for button in [play_button, quit_button]:
        button.changeColor(mouse_pos)
        button.update(SCREEN)

def draw_hand(SCREEN, hand, start_pos=(200, 500), hide_first=False):
    x, y = start_pos
    SPACING = 120
    for i, card in enumerate(hand):
        back = hide_first and i == 0
        card_surface = get_card_img(card, back=back)
        if card_surface:
            SCREEN.blit(card_surface, (x + i * SPACING, y))
        else:
            PLACEHOLDER = pygame.Surface((100, 150))
            PLACEHOLDER.fill((200, 200, 200))
            SCREEN.blit(PLACEHOLDER, (x + i * SPACING, y))

def draw_play_screen(SCREEN, mouse_pos, play_back_button, hit_button, stand_button, play_again_button, game=None):
    SCREEN.fill("cadetblue4")

    DEALER_LABEL = get_font(55).render("Dealer:", True, "White")
    DEALER_RECT = DEALER_LABEL.get_rect(center=(100, 100))
    PLAYER_LABEL = get_font(55).render("PLAYER:", True, "White")
    PLAYER_RECT = PLAYER_LABEL.get_rect(center=(100, 650))
    SCREEN.blit(DEALER_LABEL, DEALER_RECT)
    SCREEN.blit(PLAYER_LABEL, PLAYER_RECT)
    
    play_back_button.changeColor(mouse_pos)
    play_back_button.update(SCREEN)


    if game is not None:
        if game.is_game_over:
            play_again_button.changeColor(mouse_pos)
            play_again_button.update(SCREEN)
        else:
            hit_button.changeColor(mouse_pos)
            hit_button.update(SCREEN)
            stand_button.changeColor(mouse_pos)
            stand_button.update(SCREEN)

        dealer_hide = game.is_player_turn and not game.is_game_over

        draw_hand(SCREEN, game.dealer._hand, start_pos=(200, 140), hide_first=dealer_hide)
        draw_hand(SCREEN, game.player._hand, start_pos=(200, 460), hide_first=False)
    
        PLAYER_SCORE_TEXT = get_font(55).render(f"{game.player.score}", True, "white")
        SCREEN.blit(PLAYER_SCORE_TEXT, (170, 625))

        if dealer_hide:
            dealer_score_val = game.dealer._hand[1].score if len(game.dealer._hand) > 1 else 0
        else:
            dealer_score_val = game.dealer.score

        DEALER_SCORE_TEXT = get_font(55).render(f"{dealer_score_val}", True, "white")
        SCREEN.blit(DEALER_SCORE_TEXT, (170, 75))
        
        if game.is_game_over:
            GAME_RESULT = get_font(100).render(f"{game.game_result}", True, "white")
            GAME_RESULT_RECT = GAME_RESULT.get_rect(topright=(SCREEN.get_width() - 10, 50))
            SCREEN.blit(GAME_RESULT, GAME_RESULT_RECT)
