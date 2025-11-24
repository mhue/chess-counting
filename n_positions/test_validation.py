#!/usr/bin/env python3
"""
Test script to validate chess game counting results.
"""

from chess_counter import ChessBoard, count_games_after_plies

def test_known_values():
    """Test against known chess combinatorics values."""
    print("Testing against known chess combinatorics values...")
    
    board = ChessBoard()
    board.set_initial_position()
    
    # Known values from chess combinatorics
    expected_values = {
        1: 20,    # 20 possible first moves for white
        2: 400,   # 20 * 20 = 400 possible positions after 2 plies
        3: 8902   # Known value for 3 plies
    }
    
    for plies, expected in expected_values.items():
        actual = count_games_after_plies(board, plies)
        status = "✓" if actual == expected else "✗"
        print(f"{status} {plies} ply{'s' if plies > 1 else ''}: {actual} (expected {expected})")
        
        if actual != expected:
            print("  Warning: Result doesn't match expected value!")

def test_move_generation():
    """Test basic move generation."""
    print("\nTesting move generation...")
    
    board = ChessBoard()
    board.set_initial_position()
    
    # Test that we get 20 moves for white's first move
    moves = board.get_all_moves()
    print(f"White's first move options: {len(moves)}")
    
    # Test a few specific moves
    pawn_moves = 0
    knight_moves = 0
    
    for from_row, from_col, to_row, to_col in moves:
        piece = board.board[from_row][from_col]
        if piece in [1, 7]:  # Pawns
            pawn_moves += 1
        elif piece in [3, 9]:  # Knights
            knight_moves += 1
    
    print(f"Pawn moves: {pawn_moves}")
    print(f"Knight moves: {knight_moves}")
    
    # White should have 8 pawn moves (2 squares each) + 4 knight moves = 20 total
    expected_pawn_moves = 16  # 8 pawns * 2 moves each
    expected_knight_moves = 4  # 2 knights * 2 moves each
    
    print(f"Expected pawn moves: {expected_pawn_moves}")
    print(f"Expected knight moves: {expected_knight_moves}")

if __name__ == "__main__":
    test_known_values()
    test_move_generation()
