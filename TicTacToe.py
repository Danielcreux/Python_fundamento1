from random import randrange

def display_board(board):
    #Mostrar el tablero
    for row in range(3):
        print("+-------+-------+-------+")
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")

    print("+-------+-------+-------+")

def enter_move(board):
    #Solicitar el movimiento del usuario
    while True:
        try:
            move = int(input("Ingresa tu movimiento:"))
        except ValueError:
            print("Debes introducir un número entero.")
            continue

        if move < 1 or move > 9:
            print("Introduce un número entre 1 y 9.")
            continue

        row = (move - 1) // 3
        column = (move - 1) % 3

        if board[row][column] == "X" or board[row][column] == "O":
            print("Esta casilla está ocupada.")
            continue

        board[row][column]= "O"
        break

def make_list_of_free_fields(board):
    free_fields = []

    for row in range(3):
        for column in range(3):
            if board[row][column] not in ["X", "O"]:
                free_fields.append((row, column))

    return free_fields

def victory_for(board, sign):
    # Comprobar filas y columnas.
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == sign:
            return True

        if board[0][i] == board[1][i] == board[2][i] == sign:
            return True

    # Comprobar diagonal principal.
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True

    # Comprobar diagonal secundaria.
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True

    return False

def draw_move(board):
    # Obtener las casillas disponibles.
    free_fields = make_list_of_free_fields(board)

    if len(free_fields) > 0:
        index = randrange(len(free_fields))
        row, column = free_fields[index]
        board[row][column] = "X"


# Inicializar el tablero.
board = [
    [1, 2, 3],
    [4, "X", 6],
    [7, 8, 9]
]

display_board(board)

# Bucle principal del juego.
while True:

    # Turno del usuario.
    enter_move(board)
    display_board(board)

    if victory_for(board, "O"):
        print("¡Has Ganado!")
        break

    if not make_list_of_free_fields(board):
        print("¡Empate!")
        break

    # Turno de la máquina.
    draw_move(board)
    display_board(board)

    if victory_for(board, "X"):
        print("¡La máquina ha ganado!")
        break

    if not make_list_of_free_fields(board):
        print("¡Empate!")
        break
            

                
