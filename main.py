class Game:

    def __init__(self):
        self.board = [" "] * 9
        self.current_player = "X"

    def display_board(self):
        print()
        for i in range(0, 9, 3):
            print(" " + " | ".join(self.board[i:i+3]))
            if i < 6:
                print("---+---+---")
        print()

    def make_move(self, position, symbol):

        if position < 0 or position > 8:
            print("Invalid position!")
            return False

        if self.board[position] != " ":
            print("Position already occupied!")
            return False

        self.board[position] = symbol
        return True

    def check_winner(self):

        winning_positions = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        for pos in winning_positions:
            if (self.board[pos[0]] == self.board[pos[1]]
                    == self.board[pos[2]] != " "):
                return self.board[pos[0]]

        return None

    def check_draw(self):
        return " " not in self.board
def play_game():

    print("WELCOME TO TIC TAC TOE GAME")

    player1 = input("Enter Player 1 Name: ")
    player2 = input("Enter Player 2 Name: ")

    players = {
        "X": player1,
        "O": player2
    }

    scores = {
        "X": 0,
        "O": 0
    }

    while True:

        game = Game()

        while True:

            game.display_board()

            symbol = game.current_player
            name = players[symbol]

            print(name, "Turn (", symbol, ")")

            try:
                position = int(input("Enter position (1-9): ")) - 1
            except ValueError:
                print("Enter a valid number!")
                continue

            if not game.make_move(position, symbol):
                continue

            winner = game.check_winner()

            if winner:
                game.display_board()
                print("Congratulations!", players[winner], "WINS!")
                scores[winner] += 1
                break

            if game.check_draw():
                game.display_board()
                print("Match Draw!")
                break

            if game.current_player == "X":
                game.current_player = "O"
            else:
                game.current_player = "X"

        print("\n----- SCOREBOARD -----")
        print(player1, ":", scores["X"])
        print(player2, ":", scores["O"])

        replay = input("Do you want to play again? (yes/no): ")

        if replay.lower() != "yes":
            print("Thank you for playing!")
            print("Final Score:", scores)
            break


play_game()