from game import TicTacToeGame
from player import Player, AIRandomPlayer, PeekAheadAIPlayer

#print("Checking Board for X!")
#print(check_win("O"))


def main():
  game = TicTacToeGame()
  players = [
    Player("X"),
    PeekAheadAIPlayer("O")
  ]
  
  
  print("TIC-TAC-TOE!")
  mark = "X"
  game.print_board()
  while True:
   for player in players:
    print("input next move in row, col (Ex: 1,0)")
    row, col = player.get_move(game)

    game.mark_board(player.mark, row, col)
    game.print_board()
    if game.check_win(player.mark):
       print(f"Player {player.mark} WINS!")   
       play_again = input("Shall we play again? (yes or no; don't capitalize!)")
       if play_again == "yes":
          game.reset_board()
          game.print_board()
          break
       elif play_again == "no":
          game.reset_board()
          return
       else:
          game.reset_board()
          return


# Run the game. . .
main()