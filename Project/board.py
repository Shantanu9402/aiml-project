
class Board:
    def __init__(self):

        self.board = [[' ' for _ in range(8)] for _ in range(8)]
        self.board[3][3] = 'X'
        self.board[3][4] = 'O'
        self.board[4][3] = 'O'
        self.board[4][4] = 'X'

    def print_board(self):
        print("   A B C D E F G H")
        print("  -----------------")
        for i in range(8):
            row_str = f"{i+1} |"
            for j in range(8):
                row_str += self.board[i][j] + "|"
            print(row_str)
        print("  -----------------")

    def is_on_board(self, x, y):
        return 0 <= x <= 7 and 0 <= y <= 7

    def is_valid_move(self, tile, x, y):
        if not self.is_on_board(x, y) or self.board[x][y] != ' ':
            return []  
        other_tile = 'O' if tile == 'X' else 'X'
        tiles_to_flip = []

        for dx, dy in [[0, 1], [1, 1], [1, 0], [1, -1], [0, -1], [-1, -1], [-1, 0], [-1, 1]]:
            cx, cy = x + dx, y + dy
            potential_flips = []

            while self.is_on_board(cx, cy):
                if self.board[cx][cy] == other_tile:
                    potential_flips.append((cx, cy))
                elif self.board[cx][cy] == tile:
                    tiles_to_flip.extend(potential_flips)
                    break
                else:
                    break
                cx += dx
                cy += dy
        
        return tiles_to_flip

    def get_valid_moves(self, tile):
        valid_moves = []
        for x in range(8):
            for y in range(8):
                if self.is_valid_move(tile, x, y):
                    valid_moves.append((x, y))
        return valid_moves

    def make_move(self, tile, x, y):
        
        tiles_to_flip = self.is_valid_move(tile, x, y)
        if not tiles_to_flip:
            return False  

        self.board[x][y] = tile
        for flip_x, flip_y in tiles_to_flip:
            self.board[flip_x][flip_y] = tile
        return True

    def get_score(self):
        score = {'X': 0, 'O': 0}
        for row in self.board:
            for tile in row:
                if tile == 'X':
                    score['X'] += 1
                elif tile == 'O':
                    score['O'] += 1
        return score

    def get_copy(self):
        new_board = Board()
        new_board.board = [row[:] for row in self.board]
        return new_board