#!/usr/bin/env python3
"""
Chess Game Counter
Counts the number of possible chess games after 1, 2, or 3 plies.
"""

import copy
from typing import List, Tuple

# Piece constants
EMPTY = 0
WHITE_PAWN = 1
WHITE_ROOK = 2
WHITE_KNIGHT = 3
WHITE_BISHOP = 4
WHITE_QUEEN = 5
WHITE_KING = 6
BLACK_PAWN = 7
BLACK_ROOK = 8
BLACK_KNIGHT = 9
BLACK_BISHOP = 10
BLACK_QUEEN = 11
BLACK_KING = 12

# Piece symbols for display
PIECE_SYMBOLS = {
    EMPTY: '.',
    WHITE_PAWN: 'P', WHITE_ROOK: 'R', WHITE_KNIGHT: 'N',
    WHITE_BISHOP: 'B', WHITE_QUEEN: 'Q', WHITE_KING: 'K',
    BLACK_PAWN: 'p', BLACK_ROOK: 'r', BLACK_KNIGHT: 'n',
    BLACK_BISHOP: 'b', BLACK_QUEEN: 'q', BLACK_KING: 'k'
}

class ChessBoard:
    """Represents a chess board and handles move generation."""
    
    def __init__(self):
        # Initialize empty board
        self.board = [[EMPTY for _ in range(8)] for _ in range(8)]
        self.white_to_move = True
        self.move_count = 0
        
    def set_initial_position(self):
        """Set up the initial chess position."""
        # Black pieces (top of board)
        self.board[0] = [BLACK_ROOK, BLACK_KNIGHT, BLACK_BISHOP, BLACK_QUEEN, 
                        BLACK_KING, BLACK_BISHOP, BLACK_KNIGHT, BLACK_ROOK]
        self.board[1] = [BLACK_PAWN] * 8
        
        # White pieces (bottom of board)
        self.board[6] = [WHITE_PAWN] * 8
        self.board[7] = [WHITE_ROOK, WHITE_KNIGHT, WHITE_BISHOP, WHITE_QUEEN,
                        WHITE_KING, WHITE_BISHOP, WHITE_KNIGHT, WHITE_ROOK]
        
    def is_valid_square(self, row: int, col: int) -> bool:
        """Check if coordinates are within board bounds."""
        return 0 <= row < 8 and 0 <= col < 8
    
    def is_empty(self, row: int, col: int) -> bool:
        """Check if a square is empty."""
        return self.board[row][col] == EMPTY
    
    def is_white_piece(self, piece: int) -> bool:
        """Check if a piece is white."""
        return 1 <= piece <= 6
    
    def is_black_piece(self, piece: int) -> bool:
        """Check if a piece is black."""
        return 7 <= piece <= 12
    
    def is_opponent_piece(self, piece: int) -> bool:
        """Check if a piece belongs to the opponent."""
        if self.white_to_move:
            return self.is_black_piece(piece)
        else:
            return self.is_white_piece(piece)
    
    def is_own_piece(self, piece: int) -> bool:
        """Check if a piece belongs to the current player."""
        if self.white_to_move:
            return self.is_white_piece(piece)
        else:
            return self.is_black_piece(piece)
    
    def get_pawn_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate pawn moves."""
        moves = []
        direction = -1 if self.white_to_move else 1
        start_row = 6 if self.white_to_move else 1
        
        # Forward move
        new_row = row + direction
        if self.is_valid_square(new_row, col) and self.is_empty(new_row, col):
            moves.append((new_row, col))
            
            # Double move from starting position
            if row == start_row:
                new_row = row + 2 * direction
                if self.is_valid_square(new_row, col) and self.is_empty(new_row, col):
                    moves.append((new_row, col))
        
        # Diagonal captures
        for dc in [-1, 1]:
            new_row = row + direction
            new_col = col + dc
            if (self.is_valid_square(new_row, new_col) and 
                not self.is_empty(new_row, new_col) and 
                self.is_opponent_piece(self.board[new_row][new_col])):
                moves.append((new_row, new_col))
        
        return moves
    
    def get_rook_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate rook moves."""
        moves = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                new_row = row + i * dr
                new_col = col + i * dc
                
                if not self.is_valid_square(new_row, new_col):
                    break
                    
                if self.is_empty(new_row, new_col):
                    moves.append((new_row, new_col))
                elif self.is_opponent_piece(self.board[new_row][new_col]):
                    moves.append((new_row, new_col))
                    break
                else:
                    break
        
        return moves
    
    def get_bishop_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate bishop moves."""
        moves = []
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                new_row = row + i * dr
                new_col = col + i * dc
                
                if not self.is_valid_square(new_row, new_col):
                    break
                    
                if self.is_empty(new_row, new_col):
                    moves.append((new_row, new_col))
                elif self.is_opponent_piece(self.board[new_row][new_col]):
                    moves.append((new_row, new_col))
                    break
                else:
                    break
        
        return moves
    
    def get_queen_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate queen moves (combination of rook and bishop)."""
        return self.get_rook_moves(row, col) + self.get_bishop_moves(row, col)
    
    def get_king_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate king moves."""
        moves = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            
            if (self.is_valid_square(new_row, new_col) and 
                (self.is_empty(new_row, new_col) or 
                 self.is_opponent_piece(self.board[new_row][new_col]))):
                moves.append((new_row, new_col))
        
        return moves
    
    def get_knight_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Generate knight moves."""
        moves = []
        knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
        
        for dr, dc in knight_moves:
            new_row = row + dr
            new_col = col + dc
            
            if (self.is_valid_square(new_row, new_col) and 
                (self.is_empty(new_row, new_col) or 
                 self.is_opponent_piece(self.board[new_row][new_col]))):
                moves.append((new_row, new_col))
        
        return moves
    
    def get_piece_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Get all possible moves for a piece at the given position."""
        piece = self.board[row][col]
        
        if piece == EMPTY:
            return []
        
        # Check if it's the current player's piece
        if not self.is_own_piece(piece):
            return []
        
        if piece in [WHITE_PAWN, BLACK_PAWN]:
            return self.get_pawn_moves(row, col)
        elif piece in [WHITE_ROOK, BLACK_ROOK]:
            return self.get_rook_moves(row, col)
        elif piece in [WHITE_BISHOP, BLACK_BISHOP]:
            return self.get_bishop_moves(row, col)
        elif piece in [WHITE_QUEEN, BLACK_QUEEN]:
            return self.get_queen_moves(row, col)
        elif piece in [WHITE_KING, BLACK_KING]:
            return self.get_king_moves(row, col)
        elif piece in [WHITE_KNIGHT, BLACK_KNIGHT]:
            return self.get_knight_moves(row, col)
        
        return []
    
    def get_all_moves(self) -> List[Tuple[int, int, int, int]]:
        """Get all possible moves for the current player."""
        moves = []
        
        for row in range(8):
            for col in range(8):
                piece_moves = self.get_piece_moves(row, col)
                for new_row, new_col in piece_moves:
                    moves.append((row, col, new_row, new_col))
        
        return moves
    
    def make_move(self, from_row: int, from_col: int, to_row: int, to_col: int) -> 'ChessBoard':
        """Make a move and return a new board state."""
        new_board = copy.deepcopy(self)
        piece = new_board.board[from_row][from_col]
        
        # Move the piece
        new_board.board[to_row][to_col] = piece
        new_board.board[from_row][from_col] = EMPTY
        
        # Switch turns
        new_board.white_to_move = not new_board.white_to_move
        new_board.move_count += 1
        
        return new_board
    
    def print_board(self):
        """Print the current board state."""
        print("  a b c d e f g h")
        for i, row in enumerate(self.board):
            print(f"{8-i} ", end="")
            for piece in row:
                print(f"{PIECE_SYMBOLS[piece]} ", end="")
            print(f"{8-i}")
        print("  a b c d e f g h")
        print(f"Move: {self.move_count}, {'White' if self.white_to_move else 'Black'} to move")


def count_games_after_plies(board: ChessBoard, plies: int) -> int:
    """
    Count the number of possible games after a given number of plies.
    A ply is one move by one player.
    """
    if plies == 0:
        return 1
    
    moves = board.get_all_moves()
    if not moves:
        return 0
    
    total_games = 0
    for from_row, from_col, to_row, to_col in moves:
        new_board = board.make_move(from_row, from_col, to_row, to_col)
        total_games += count_games_after_plies(new_board, plies - 1)
    
    return total_games


def main():
    """Main function to count games after 1, 2, and 3 plies."""
    print("Chess Game Counter")
    print("==================")
    
    # Create initial board
    board = ChessBoard()
    board.set_initial_position()
    
    print("\nInitial position:")
    board.print_board()
    
    # Count games after different numbers of plies
    for plies in [1, 2, 3]:
        print(f"\nCounting games after {plies} ply{'s' if plies > 1 else ''}...")
        count = count_games_after_plies(board, plies)
        print(f"Number of possible games after {plies} ply{'s' if plies > 1 else ''}: {count}")
    
    print("\nNote: These are the theoretical maximum numbers.")
    print("In practice, some moves might be illegal due to check/checkmate rules.")


if __name__ == "__main__":
    main()
