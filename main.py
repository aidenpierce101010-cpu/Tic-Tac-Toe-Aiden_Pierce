from game import TicTacToeGame
from player import Player, Playertwo, AIRandomPlayer, PeekAheadAIPlayer

#print("Checking Board for X!")
#print(check_win("O"))


def main():
  game = TicTacToeGame()
 
  print("""  
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓█▓▒░      ░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓██████████████▓▒░░▒▓████████▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░     ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░     ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓██████▓▒░ ░▒▓█▓▒░     ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓██████▓▒░   
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░     ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░     ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
 ░▒▓█████████████▓▒░░▒▓████████▓▒░▒▓████████▓▒░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░ 
                                                                                                          

░▒▓████████▓▒░▒▓██████▓▒░                       
   ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░                      
   ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░                      
   ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░                      
   ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░                      
   ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓██▓▒░▒▓██▓▒░▒▓██▓▒░ 
   ░▒▓█▓▒░   ░▒▓██████▓▒░░▒▓██▓▒░▒▓██▓▒░▒▓██▓▒░ 
                                                
                                                                                                        
                                                                                                                                                               
░▒▓████████▓▒░▒▓█▓▒░░▒▓██████▓▒░▒▓████████▓▒░▒▓██████▓▒░ ░▒▓██████▓▒░▒▓████████▓▒░▒▓██████▓▒░░▒▓████████▓▒░ 
   ░▒▓█▓▒░   ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
   ░▒▓█▓▒░   ░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
   ░▒▓█▓▒░   ░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓██████▓▒░   
   ░▒▓█▓▒░   ░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
   ░▒▓█▓▒░   ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
   ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓██████▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░  ░▒▓█▓▒░   ░▒▓██████▓▒░░▒▓████████▓▒░                                                                                                                 
        """)
  
  mark = "X"
  #allows two player or AI game (my original code)
  while True:
    OneorTwoplayergame = input("""Do you want to play with a friend or AI (type verbatim 'friend' or 'AI')
    """)
    if OneorTwoplayergame == "friend":
      players = [
        Player("X"),
        Playertwo("O")
      ]
      break
    elif OneorTwoplayergame == "AI":
      players = [
        Player("X"),
        PeekAheadAIPlayer("O")
      ]
      break
    print("Invalid input, try again")

  print("The top left corner is 0,0 and the bottom left is 2,2. The first number is your row and the second is your column!")
  print("The board is printed below!")
  game.print_board()
  while True:
   for player in players:
    print("input next move in row, col (Ex: 1,0)")
    row, col = player.get_move(game)

    game.mark_board(player.mark, row, col)
    game.print_board()
    if game.check_win(player.mark):
       print(f"Player {player.mark} WINS!")   
       #code to allow the player to choose whether or not to play (my original code)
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
    if game.check_tie():
       print(f"Cats Game! No one wins :'(")   
       #code to allow the player to choose whether or not to play (my original code)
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