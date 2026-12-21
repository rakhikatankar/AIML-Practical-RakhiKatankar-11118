board = [' '] * 9

def display():
    for i in range(0, 9, 3):
        print(board[i:i+3])

def win(p):
    lines = [(0,1,2),(3,4,5),(6,7,8),
             (0,3,6),(1,4,7),(2,5,8),
             (0,4,8),(2,4,6)]
    return any(all(board[i] == p for i in line) for line in lines)

for turn in range(9):
    display()
    p = 'X' if turn % 2 == 0 else 'O'
    pos = int(input(p + " enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != ' ':
        print("Invalid position!")
        continue

    board[pos] = p

    if win(p):
        display()
        print(p, "wins!")
        break
else:
    display()
    print("Draw!")
