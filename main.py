import random

def add_three(a, b, c):
    return a + b + c

def printboard(xstate, ostate):
    spots = []
    for i in range(9):
        if xstate[i]:
            spots.append("X")
        elif ostate[i]:
            spots.append("O")
        else:
            spots.append(i)

    print(f"\n {spots[0]} | {spots[1]} | {spots[2]} ")
    print(f"---|---|---")
    print(f" {spots[3]} | {spots[4]} | {spots[5]} ")
    print(f"---|---|---")
    print(f" {spots[6]} | {spots[7]} | {spots[8]} \n")

def checkwin(xstate, ostate):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns (Fixed 2,5,6 to 2,5,8)
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]

    for win in wins:
        if (add_three(xstate[win[0]], xstate[win[1]], xstate[win[2]]) == 3):
            print("\n★ X Wins the match! ★")
            return 1
        if (add_three(ostate[win[0]], ostate[win[1]], ostate[win[2]]) == 3):
            print("\n★ O Wins the match! ★")
            return 0
            
    if (sum(xstate) + sum(ostate)) == 9:
        print("\nIt's a Draw!")  
        return 2
    
    return -1

if __name__ == "__main__":
    xstate = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ostate = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    turn = 1 # 1 for X and 0 for O
    
    print("Welcome to Tic Tac Toe")
    print("1. Play with Friend")
    print("2. Play with Computer")
    mode = input("Select mode (1 or 2): ")

    while True:
        printboard(xstate, ostate)
        
        try:
            if turn == 1:
                print("X's turn")
                value = int(input("Choose a spot (0-8): "))
            else:
                if mode == "2":
                    print("O's Turn (Computer thinking...)")
                    available_choices = [i for i in range(9) if xstate[i] == 0 and ostate[i] == 0] 
                    value = random.choice(available_choices)
                    print(f"O (Computer) chose {value}")
                else:
                    print("O's turn")
                    value = int(input("Choose a spot (0-8): "))

            # Check if spot is valid and update
            if xstate[value] == 0 and ostate[value] == 0:
                if turn == 1:
                    xstate[value] = 1
                    turn = 0
                else:
                    ostate[value] = 1
                    turn = 1
            else:
                print("Spot is taken already")
                continue

        except (ValueError, IndexError):
            print("Please enter a valid number (0-8):")
            continue

        cw = checkwin(xstate, ostate)
        if cw != -1:
            printboard(xstate, ostate) # Show final board
            print("Match over") 
            break