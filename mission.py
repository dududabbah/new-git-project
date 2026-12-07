def print_board(board):
    print()
    for row in range(3):
        print(f" {board[row][0]} | {board[row][1]} | {board[row][2]} ")
        if row < 2:
            print("---+---+---")
    print()


def check_winner(board, player):
    # בדיקת שורות ועמודות
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    # בדיקת אלכסונים
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    return all(board[row][col] != " " for row in range(3) for col in range(3))


def get_move(board, player):
    while True:
        try:
            choice = int(input(f"שחקן {player}, בחר תא (1-9): "))
            if choice < 1 or choice > 9:
                print("יש לבחור מספר בין 1 ל-9.")
                continue

            row = (choice - 1) // 3
            col = (choice - 1) % 3

            if board[row][col] != " ":
                print("התא כבר תפוס, בחר תא אחר.")
                continue

            return row, col
        except ValueError:
            print("קלט לא תקין. יש להזין מספר בין 1 ל-9.")


def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    print("ברוכים הבאים למשחק איקס עיגול!")
    print("מספרי התאים בלוח (1 עד 9):")
    print_board([["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]])

    while True:
        print_board(board)
        row, col = get_move(board, current_player)
        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"מזל טוב! שחקן {current_player} ניצח!")
            break

        if is_board_full(board):
            print_board(board)
            print("המשחק הסתיים בתיקו!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()