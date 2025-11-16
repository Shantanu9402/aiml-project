import math

POSITIONAL_WEIGHTS = [
    [120, -20,  20,   5,   5,  20, -20, 120],
    [-20, -40,  -5,  -5,  -5,  -5, -40, -20],
    [ 20,  -5,  15,   3,   3,  15,  -5,  20],
    [  5,  -5,   3,   3,   3,   3,  -5,   5],
    [  5,  -5,   3,   3,   3,   3,  -5,   5],
    [ 20,  -5,  15,   3,   3,  15,  -5,  20],
    [-20, -40,  -5,  -5,  -5,  -5, -40, -20],
    [120, -20,  20,   5,   5,  20, -20, 120]
]

def get_heuristic_score(board_obj, ai_tile):

    opp_tile = 'O' if ai_tile == 'X' else 'X'
    ai_score = 0
    opp_score = 0

    for x in range(8):
        for y in range(8):
            tile = board_obj.board[x][y]
            if tile == ai_tile:
                ai_score += POSITIONAL_WEIGHTS[x][y]
            elif tile == opp_tile:
                opp_score += POSITIONAL_WEIGHTS[x][y]
    
    return ai_score - opp_score

def minimax(board_obj, depth, alpha, beta, is_maximizing_player, ai_tile):

    opp_tile = 'O' if ai_tile == 'X' else 'X'
    
    current_player_tile = ai_tile if is_maximizing_player else opp_tile
    
    valid_moves = board_obj.get_valid_moves(current_player_tile)

    if depth == 0 or not valid_moves:
        return get_heuristic_score(board_obj, ai_tile)

    if is_maximizing_player:
        best_value = -math.inf
        for move_x, move_y in valid_moves:
            temp_board = board_obj.get_copy()
            temp_board.make_move(current_player_tile, move_x, move_y)
            
            value = minimax(temp_board, depth - 1, alpha, beta, False, ai_tile)
            
            best_value = max(best_value, value)
            alpha = max(alpha, best_value)
            
            if beta <= alpha:
                break
        return best_value
    
    else: 
        best_value = math.inf
        for move_x, move_y in valid_moves:
            temp_board = board_obj.get_copy()
            temp_board.make_move(current_player_tile, move_x, move_y)
            
            value = minimax(temp_board, depth - 1, alpha, beta, True, ai_tile)
            
            best_value = min(best_value, value)
            beta = min(beta, best_value)
            
            if beta <= alpha:
                break
        return best_value

def find_best_move(board_obj, ai_tile, depth):

    best_move = None
    best_score = -math.inf
    
    for move_x, move_y in board_obj.get_valid_moves(ai_tile):
        temp_board = board_obj.get_copy()
        temp_board.make_move(ai_tile, move_x, move_y)
        
        move_score = minimax(temp_board, depth - 1, -math.inf, math.inf, False, ai_tile)
        
        if move_score > best_score:
            best_score = move_score
            best_move = (move_x, move_y)
            
    return best_move