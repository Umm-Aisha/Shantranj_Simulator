#Import nessesary library and classes
import pygame
from game import Game
from render import Renderer
from config import *

#Initiate pygame, create the window
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shatranj Simulator")

clock = pygame.time.Clock()

#Instantiate the game logic and renderer, start the main loop
game = Game()
renderer = Renderer(screen)

running = True



while running:
    clock.tick(60)

    #Locate the mouse
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    hover_c = (mouse_x - BOARD_OFFSET_X) // SQ_SIZE
    hover_r = (mouse_y - BOARD_OFFSET_Y) // SQ_SIZE

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            c = (x - BOARD_OFFSET_X) // SQ_SIZE
            r = (y - BOARD_OFFSET_Y) // SQ_SIZE
            if 0 <= r < 8 and 0 <= c < 8:
                game.select(r, c)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                game.undo()
            elif event.key == pygame.K_r:
                game.__init__()  
            elif event.key == pygame.K_q:
                running = False

    
    hover_piece = None
    if not game.game_over:
        if 0 <= hover_r < 8 and 0 <= hover_c < 8:
            piece = game.board[hover_r][hover_c]
            if piece != ".":
                if game.selected and (hover_r, hover_c) == game.selected:
                    hover_piece = None
                else:
                    hover_piece = piece

    #Draw the items in order
    screen.fill(UI_BG)  
    renderer.draw_decorations()
    renderer.draw_board()       
    
    renderer.draw_pieces(game.board)
    renderer.draw_highlight(game.valid_moves)
    renderer.draw_turn(game.turn)
    renderer.draw_message(game.message)
    renderer.draw_controls()
    renderer.draw_game_over(game.winner, game.end_reason)
    renderer.draw_tooltip(hover_piece, (mouse_x, mouse_y))

    pygame.display.update()

#Quit the game
pygame.quit()