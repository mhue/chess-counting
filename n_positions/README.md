# Chess Game Counter

A Python program that counts the number of possible chess games after 1, 2, or 3 plies.

## What is a Ply?

A "ply" is one move by one player. So:
- 1 ply = 1 move (White's first move)
- 2 plies = 2 moves (White's first move + Black's first move)
- 3 plies = 3 moves (White's first move + Black's first move + White's second move)

## Results

The program calculates the following well-known chess combinatorics values:

- **After 1 ply**: 20 possible games
  - White has 20 legal first moves (16 pawn moves + 4 knight moves)

- **After 2 plies**: 400 possible games
  - 20 × 20 = 400 (each of White's 20 moves can be followed by any of Black's 20 moves)

- **After 3 plies**: 8,902 possible games
  - This is the actual count considering all legal move combinations

## Files

- `chess_counter.py` - Main program with chess board implementation and game counting
- `test_validation.py` - Test script to validate results against known values
- `README.md` - This documentation file

## Usage

Run the main program:
```bash
python3 chess_counter.py
```

Run the validation tests:
```bash
python3 test_validation.py
```

## Implementation Details

The program implements:

1. **Chess Board Representation**: 8×8 board with piece constants
2. **Move Generation**: Complete move generation for all chess pieces
3. **Game Tree Traversal**: Recursive counting of all possible game continuations
4. **Turn Management**: Proper handling of White/Black turns

## Note

These are theoretical maximum numbers. In practice, some moves might be illegal due to:
- Check/checkmate rules
- Castling restrictions
- En passant captures
- Promotion rules

The program focuses on basic move generation without these advanced rules for simplicity and to match the classic combinatorics problem.
