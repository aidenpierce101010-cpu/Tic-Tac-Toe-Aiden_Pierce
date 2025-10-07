from game import TicTacToeGame
from player import Player

#print("Checking Board for X!")
#print(check_win("O"))


def main():
  game = TicTacToeGame()
  players = [
    Player("X"),
    Player("O")
  ]
  
  
  print("TIC-TAC-TOE!")
  mark = "X"
  game.print_board()
  while True:
   for player in players:
    print("input next move in col, row (Ex: 1,0)")
    row, col = player.get_move(game)

    game.mark_board(player.mark, row, col)
    game.print_board()
    if game.check_win(player.mark):
       print(f"Player {player.mark} WINS!")   
       break


# Run the game. . .
main()