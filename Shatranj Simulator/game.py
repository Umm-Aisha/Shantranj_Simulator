#Import this library in order to deep copy the board for saving movement history and simulating movement(for checking that if the next move is valid)
import copy

#Define the main logic class of this game
class Game:

    #Set up a method to initiate the game
    def __init__(self):
        self.board = self.init_board()
        self.selected = None
        self.valid_moves = []
        self.turn = "w"
        self.history = []
        self.message=""
        self.game_over=False
        self.winner=None
        self.end_reason=""

    #Set up and return the initial layout of the board
    def init_board(self):
        return[
            ["b_rukh","b_faras","b_fil","b_firzan","b_shah","b_fil","b_faras","b_rukh"],
            ["b_baidaq"]*8,
            ["."]*8,
            ["."]*8,
            ["."]*8,
            ["."]*8,
            ["w_baidaq"]*8,
            ["w_rukh","w_faras","w_fil","w_firzan","w_shah","w_fil","w_faras","w_rukh"]]

    
    #Manage the mouse click, select and move
    def select(self, row, col):
        piece = self.board[row][col]
        if self.selected:
            if (row, col) in self.valid_moves:
                self.move(row, col)
            elif piece != "." and piece[0] == self.turn:
                self.selected = (row, col)
                self.valid_moves = self.get_safe_moves(row, col)
            else:
                
                self.selected = None
                self.valid_moves = []
        else:
            if piece != "." and piece[0] == self.turn:
                self.selected = (row, col)
                self.valid_moves = self.get_safe_moves(row, col)

    #Set up a method to control the movement of pieces
    def move(self, r, c):
        sr, sc = self.selected
        piece = self.board[sr][sc]
        target = self.board[r][c]

        #Defensively check that if there is a piece of same colour
        if target != "." and target[0] == piece[0]:
            self.selected = None
            self.valid_moves = []
            return

        #Deep copy the present board in order to undo movement
        self.history.append(copy.deepcopy(self.board))

        #Move the piece
        self.board[r][c] = piece
        self.board[sr][sc] = "."

        #Promote the baidaq
        if piece == "w_baidaq" and r == 0:
            self.board[r][c] = "w_firzan"
        if piece == "b_baidaq" and r == 7:
            self.board[r][c] = "b_firzan"

        #Record the colour of the piece just moved and the colour of the opponent
        colour_just_moved = piece[0]
        opponent = 'b' if colour_just_moved == 'w' else 'w'

        #Check that if there is a draw caused by baring the opponent's shah in the next turn as well as your shah is bared this turn
        if self.can_bare_opponent_next_move(opponent):   
            self.game_over = True
            self.winner = None          
            self.end_reason = "COUNTER BARE SHAH"
            self.selected = None
            self.valid_moves = []
            self.message = ""
            return   

        #Change the turn
        self.turn = "b" if self.turn == "w" else "w"
        opponent = self.turn

        #Remove the selected status
        self.selected = None
        self.valid_moves = []

        #Check that if the shah is in kish
        if self.is_in_kish(opponent):
            self.message = "KISH!"
        else:
            self.message = ""

        #Check that if there is a shah mat, stalemate or bare shah
        if self.is_shah_mat(opponent):
            self.game_over = True
            self.winner = "w" if opponent == "b" else "b"
            self.end_reason = "SHAH MAT"
        elif self.is_stalemate(opponent):
            self.game_over = True
            self.winner = "w" if opponent == "b" else "b"
            self.end_reason = "STALEMATE"
        elif self.only_shah_left(opponent):
            self.game_over = True
            self.winner = "w" if opponent == "b" else "b"
            self.end_reason = "BARE SHAH"

    #To undo a single movement
    def undo(self):
        if self.history and not self.game_over:   
            self.board = self.history.pop()
            self.turn = "b" if self.turn == "w" else "w"
            self.selected = None
            self.valid_moves = []
            self.message = ""

    #Remove invalid and kish causing movement
    def get_safe_moves(self, r, c):
        moves = self.get_valid_moves(r, c)
        safe = []
        colour = self.board[r][c][0]

        for move in moves:
            new_board = copy.deepcopy(self.board)
            sr, sc = r, c
            er, ec = move

            new_board[er][ec] = new_board[sr][sc]
            new_board[sr][sc] = "."

            old = self.board
            self.board = new_board

            if not self.is_in_kish(colour):
                safe.append(move)

            self.board = old

        return safe

    #Locate the shah
    def find_shah(self, colour):
        for r in range(8):
            for c in range(8):
                if self.board[r][c] == f"{colour}_shah":
                    return (r, c)

    #Check that if the shah is in kish
    def is_in_kish(self, colour):
        shah = self.find_shah(colour)
        if shah is None:
            return False
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p != "." and p[0] != colour:
                    if shah in self.get_valid_moves(r, c):
                        return True
        return False

    #Count the pieces of one colour, if there is only one piece means that only shah left
    def only_shah_left(self, colour):
        count = 0
        for row in self.board:
            for p in row:
                if p != "." and p[0] == colour:
                    count += 1
        return count == 1

    def has_moves(self, colour):
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p != "." and p[0] == colour:
                    if self.get_safe_moves(r, c):
                        return True
        return False

    def is_shah_mat(self, colour):
        return self.is_in_kish(colour) and not self.has_moves(colour)

    def is_stalemate(self, colour):
        return not self.is_in_kish(colour) and not self.has_moves(colour)

    def would_bare_opponent(self, r, c, colour):
    
    
        original_board = copy.deepcopy(self.board)
    
        piece = self.board[r][c]
    
        pass

    def can_bare_opponent_next_move(self, colour):
    
        opponent = 'b' if colour == 'w' else 'w'
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p != "." and p[0] == colour:
                    moves = self.get_safe_moves(r, c)  
                    for (er, ec) in moves:
                        
                        new_board = copy.deepcopy(self.board)
                        new_board[er][ec] = new_board[r][c]
                        new_board[r][c] = "."
                        
                        count = 0
                        for row in new_board:
                            for piece in row:
                                if piece != "." and piece[0] == opponent:
                                    count += 1
                        if count == 1:   
                            return True
        return False

    #Define the movement of baidaq
    def baidaq_moves(self, r, c, colour):
        moves = []
        direction = -1 if colour == "w" else 1
        start_row = 6 if colour == "w" else 1

        
        nr = r + direction
        if 0 <= nr < 8 and self.board[nr][c] == ".":
            moves.append((nr, c))
           
        for dc in [-1, 1]:
            nc = c + dc
            nr = r + direction
            if 0 <= nr < 8 and 0 <= nc < 8:
                target = self.board[nr][nc]
                if target != "." and target[0] != colour:
                    moves.append((nr, nc))
        return moves

    
    #Define the movement of rukh
    def rukh_moves(self, r, c):
        moves = []
        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr,nc = r+dr,c+dc
            while 0<=nr<8 and 0<=nc<8:
                if self.board[nr][nc]==".":
                    moves.append((nr, nc))
                else:
                    if self.board[nr][nc][0]!=self.board[r][c][0]:
                        moves.append((nr,nc))
                    break
                nr+=dr
                nc+=dc

        return moves

    #Define the movement of faras
    def faras_moves(self, r, c):
        moves = []
        steps = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]

        for dr, dc in steps:
            nr, nc = r+dr, c+dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                if self.board[nr][nc] == "." or self.board[nr][nc][0] != self.board[r][c][0]:
                    moves.append((nr, nc))

        return moves

    #Define the movement of fil
    def fil_moves(self, r, c):
        moves = []
        steps = [(2, 2), (2, -2), (-2, 2), (-2, -2)]

        for dr, dc in steps:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                target = self.board[nr][nc]
            
                if target == "." or target[0] != self.board[r][c][0]:
                    moves.append((nr, nc))
        return moves

    #Define the movement of firzan
    def firzan_moves(self,r,c):
        moves = []
        steps = [(1,1),(1,-1),(-1,1),(-1,-1)]

        for dr, dc in steps:
            nr, nc = r+dr, c+dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                if self.board[nr][nc] == "." or self.board[nr][nc][0] != self.board[r][c][0]:
                    moves.append((nr, nc))

        return moves

    #Define the movement of shah
    def shah_moves(self, r, c):
        moves = []

        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r+dr, c+dc
                if 0 <= nr < 8 and 0 <= nc < 8:
                    if self.board[nr][nc] == "." or self.board[nr][nc][0] != self.board[r][c][0]:
                        moves.append((nr, nc))

        return moves

    
    def get_valid_moves(self, r, c):
        piece = self.board[r][c]
        color, p = piece.split("_")

        if p == "baidaq":
            return self.baidaq_moves(r, c, color)
        if p == "rukh":
            return self.rukh_moves(r, c)
        if p == "faras":
            return self.faras_moves(r, c)
        if p == "fil":
            return self.fil_moves(r, c)
        if p == "firzan":
            return self.firzan_moves(r, c)
        if p == "shah":
            return self.shah_moves(r, c)

        return []