#Import pygame and constants
import pygame
from config import *

#Define the class of renderer
class Renderer:

    #initiate the items to render
    def __init__(self, screen):
        self.screen = screen
        self.font_small = pygame.font.Font("assets/fonts/Kahlil.ttf", 20)
        self.font = pygame.font.Font("assets/fonts/Kahlil.ttf", 40)
        self.font_big = pygame.font.Font("assets/fonts/Kahlil.ttf", 60)
        self.images = self.load_images()
        self.screen.fill(UI_BG)
        self.piece_names={
            "baidaq":"Baidaq",
            "rukh":"Rukh",
            "faras":"Faras",
            "fil":"Fil",
            "firzan":"Firzan",
            "shah":"Shah"
            }
        
        self.decor_left = None
        self.decor_right = None
        try:
            self.decor_left = pygame.image.load(DECOR_LEFT_IMG)
            
            self.decor_right = pygame.image.load(DECOR_RIGHT_IMG)
            
        except:
            pass   

    #Draw the decorations next to the two sides of board
    def draw_decorations(self):
        if self.decor_left:
            
            self.screen.blit(self.decor_left, (BOARD_OFFSET_X - 267, 0))
        if self.decor_right:
            
            self.screen.blit(self.decor_right, (BOARD_OFFSET_X + BOARD_SIZE, 0))

    #Draw the board
    def draw_board(self):

        #Draw a solid rectangle for the undertone
        pygame.draw.rect(
        self.screen,
        BOARD_BG,
        (BOARD_OFFSET_X, BOARD_OFFSET_Y, BOARD_SIZE, BOARD_SIZE)
    )

        #draw the lines to split the board to chequer
        for i in range(9):

            
            pygame.draw.line(
            self.screen,
            GRID_COLOR,
            (BOARD_OFFSET_X, BOARD_OFFSET_Y + i * SQ_SIZE),
            (BOARD_OFFSET_X + BOARD_SIZE, BOARD_OFFSET_Y + i * SQ_SIZE),
            2
            )

        
            pygame.draw.line(
            self.screen,
            GRID_COLOR,
            (BOARD_OFFSET_X + i * SQ_SIZE, BOARD_OFFSET_Y),
            (BOARD_OFFSET_X + i * SQ_SIZE, BOARD_OFFSET_Y + BOARD_SIZE),
            2
            )

    #Load the images of pieces
    def load_images(self):
        images = {}

        pieces = [
            "w_baidaq","w_rukh","w_faras","w_fil","w_firzan","w_shah",
            "b_baidaq","b_rukh","b_faras","b_fil","b_firzan","b_shah"
        ]

        for p in pieces:
            img = pygame.image.load(f"assets/images/{p}.png")
            img = pygame.transform.smoothscale(img, (SQ_SIZE, SQ_SIZE))
            images[p] = img

        return images

    #Draw pieces
    def draw_pieces(self, board):
        for r in range(8):
            for c in range(8):
                p = board[r][c]
                if p != ".":
                    self.screen.blit(
                        self.images[p],
                        (
                            BOARD_OFFSET_X + c * SQ_SIZE,
                            BOARD_OFFSET_Y + r * SQ_SIZE
                        )
                    )    

    #Draw the highlight, which shows the possible movements of a selected piece
    def draw_highlight(self, moves):
        for r, c in moves:
            pygame.draw.circle(
                self.screen,
                HIGHLIGHT,
                (
                    BOARD_OFFSET_X + c * SQ_SIZE + SQ_SIZE // 2,
                    BOARD_OFFSET_Y + r * SQ_SIZE + SQ_SIZE // 2
                ),
                10
            )

    #Show the present turn
    def draw_turn(self, turn):
        text = self.font.render(
            f"Turn: {'White' if turn=='w' else 'Black'}",
            True,
            (255,255,255)
        )
        x = BOARD_OFFSET_X
        y = BOARD_OFFSET_Y - 40
        self.screen.blit(text, (x, y))

    #Show the warning of kish
    def draw_message(self, msg):
        if msg:
            text = self.font.render(msg, True, (255,255,255))
            x = BOARD_OFFSET_X
            y = BOARD_OFFSET_Y - 80
            self.screen.blit(text, (x, y))

    #Show the functions
    def draw_controls(self):
        text = self.font_small.render(
            "Z: Undo   R: Restart   Q: Quit",
            True,
            (255,255,255)
        )
        x = BOARD_OFFSET_X
        y = BOARD_OFFSET_Y + BOARD_SIZE + 10
        self.screen.blit(text, (x, y))

    
    #Show the name of the pieces
    def draw_tooltip(self, piece, mouse_pos):
        if not piece:
            return

        _, p_type = piece.split("_")
        name = self.piece_names[p_type]
        text = self.font.render(name, True, (81, 66, 57))

        padding = 5
        rect = text.get_rect()
        rect.topleft = (mouse_pos[0] + 15, mouse_pos[1] + 15)

        #Check that if the tooltip beyond the edges and flip it
        if rect.right > WIDTH:
            rect.x = mouse_pos[0] - rect.width - 15
        if rect.bottom > HEIGHT:
            rect.y = mouse_pos[1] - rect.height - 15

        bg_rect = rect.inflate(padding * 2, padding * 2)

        #Draw the background
        surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
        surface.fill((255, 255, 255, 200))
        self.screen.blit(surface, (bg_rect.x, bg_rect.y))
        pygame.draw.rect(self.screen, (81, 66, 57), bg_rect, 1)
        self.screen.blit(text, rect)

    #Show the interface of game over
    def draw_game_over(self, winner, reason):
         if winner is not None or reason:   
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(180)
            overlay.fill((255, 255, 255))
            self.screen.blit(overlay, (0, 0))

            if winner is None:
                t1 = self.font_big.render("DRAW", True, (81, 66, 57))
                self.screen.blit(t1, t1.get_rect(center=(WIDTH//2, HEIGHT//2 - 60)))
            else:
                winner_name = "WHITE" if winner == "w" else "BLACK"
                t1 = self.font_big.render(f"{winner_name} WINS", True, (81, 66, 57))
                self.screen.blit(t1, t1.get_rect(center=(WIDTH//2, HEIGHT//2 - 60)))

            t2 = self.font.render(f"Reason: {reason}", True, (81, 66, 57))
            self.screen.blit(t2, t2.get_rect(center=(WIDTH//2, HEIGHT//2)))

            t3 = self.font_small.render("R: Restart   Q: Quit", True, (81, 66, 57))
            self.screen.blit(t3, t3.get_rect(center=(WIDTH//2, HEIGHT//2 + 50)))