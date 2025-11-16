import pygame
import sys
import math
from board import Board  
from ai import find_best_move  

pygame.init()

SQUARE_SIZE = 90
NUM_ROWS = 8
NUM_COLS = 8
WIDTH = NUM_COLS * SQUARE_SIZE
HEIGHT = NUM_ROWS * SQUARE_SIZE
SCREEN_SIZE = (WIDTH, HEIGHT + 40) 

COLOR_BOARD = (0, 150, 0)
COLOR_GRID = (0, 0, 0)
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_HIGHLIGHT = (200, 200, 0, 150) 
COLOR_STATUS_BAR = (50, 50, 50)
COLOR_TEXT = (255, 255, 255)

HUMAN_PLAYER = 'X'
AI_PLAYER = 'O'
AI_DEPTH = 4  

STATUS_FONT = pygame.font.Font(None, 30)


def draw_board(screen):
    screen.fill(COLOR_BOARD, (0, 0, WIDTH, HEIGHT))
    
    for x in range(0, WIDTH + 1, SQUARE_SIZE):
        pygame.draw.line(screen, COLOR_GRID, (x, 0), (x, HEIGHT), 2)
    for y in range(0, HEIGHT + 1, SQUARE_SIZE):
        pygame.draw.line(screen, COLOR_GRID, (0, y), (WIDTH, y), 2)

def draw_pieces(screen, board_obj):
    radius = SQUARE_SIZE // 2 - 5
    for r in range(NUM_ROWS):
        for c in range(NUM_COLS):
            tile = board_obj.board[r][c]
            center = (c * SQUARE_SIZE + SQUARE_SIZE // 2, r * SQUARE_SIZE + SQUARE_SIZE // 2)
            
            if tile == 'X':
                pygame.draw.circle(screen, COLOR_BLACK, center, radius)
            elif tile == 'O':
                pygame.draw.circle(screen, COLOR_WHITE, center, radius)

def draw_valid_moves(screen, moves):
    highlight_surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
    highlight_surface.fill(COLOR_HIGHLIGHT)
    
    for r, c in moves:
        screen.blit(highlight_surface, (c * SQUARE_SIZE, r * SQUARE_SIZE))

def draw_status_bar(screen, text):
    pygame.draw.rect(screen, COLOR_STATUS_BAR, (0, HEIGHT, WIDTH, 40))
    text_surface = STATUS_FONT.render(text, True, COLOR_TEXT)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT + 20))
    screen.blit(text_surface, text_rect)

def get_row_col_from_mouse(pos):
    x, y = pos
    if y < HEIGHT: 
        row = y // SQUARE_SIZE
        col = x // SQUARE_SIZE
        return row, col
    return None, None 

def main():
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Reversi (Othello) - AI Project")
    
    game_board = Board()
    current_player = HUMAN_PLAYER
    game_over = False
    
    clock = pygame.time.Clock()

    while True:
        human_valid_moves = game_board.get_valid_moves(HUMAN_PLAYER)
        ai_valid_moves = game_board.get_valid_moves(AI_PLAYER)
        
        if not human_valid_moves and not ai_valid_moves and not game_over:
            game_over = True
            score = game_board.get_score()
            if score['X'] > score['O']:
                status_message = f"Game Over! You win! {score['X']} vs {score['O']}"
            elif score['O'] > score['X']:
                status_message = f"Game Over! AI wins! {score['O']} vs {score['X']}"
            else:
                status_message = f"Game Over! It's a draw! {score['X']} vs {score['O']}"

        elif not game_over:
            if current_player == HUMAN_PLAYER:
                status_message = f"Your turn ({HUMAN_PLAYER})." if human_valid_moves else "You have no moves. AI's turn."
            else:
                status_message = f"AI is thinking..."

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and current_player == HUMAN_PLAYER and not game_over:
                pos = pygame.mouse.get_pos()
                row, col = get_row_col_from_mouse(pos)
                
                if (row, col) in human_valid_moves:
                    game_board.make_move(HUMAN_PLAYER, row, col)
                    current_player = AI_PLAYER 
                    status_message = "AI is thinking..."


        if current_player == AI_PLAYER and not game_over:
            draw_board(screen)
            draw_pieces(screen, game_board)
            draw_status_bar(screen, status_message)
            pygame.display.flip() 
            
            if ai_valid_moves:
                move = find_best_move(game_board, AI_PLAYER, AI_DEPTH)
                game_board.make_move(AI_PLAYER, move[0], move[1])
            
            current_player = HUMAN_PLAYER 
            human_valid_moves = game_board.get_valid_moves(HUMAN_PLAYER)
            
            if not human_valid_moves and ai_valid_moves:
                current_player = AI_PLAYER


        draw_board(screen)
        draw_pieces(screen, game_board)
        
        if game_over:
            draw_status_bar(screen, status_message)
        else:
            draw_status_bar(screen, status_message)
            if current_player == HUMAN_PLAYER:
                draw_valid_moves(screen, human_valid_moves)

        pygame.display.flip()
        
        clock.tick(30)

if __name__ == "__main__":
    main()