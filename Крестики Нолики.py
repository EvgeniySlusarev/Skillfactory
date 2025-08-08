line = [1,2,3,4,5,6,7,8,9]
move = 0 # Счётчик ходов
def field(line):# функция печати поля
    print('   0  1  2')
    for i in range (3):
        print( i,'', line[0 + i * 3], '', line[1 + i * 3], '',line[2 + i * 3],'')
field(line)
def game(field):
    global move
    win = False
    while not win:
        if move % 2 == 0:
            player = 'X'
        else:
            player = 'O'
        move += 1
        choice = input(f'Ваш ход {player}: ')
        try: # Проверка корректности ввода
            choice = int(choice)
        except:
            print('Введён неправильный символ. Выберите свободную ячейку на поле. ')
            move -= 1
            continue
        global line
        if choice == 0 or choice < 1 or choice > 9: # Проверка корректности ввода
            print('Введён неправильный символ. Выберите свободную ячейку на поле. ')
            move -= 1
            continue
        if line[choice - 1] == 'X' or line[choice - 1] == 'O': # Проверка занятости ячейки
            print('Ячейка занята. Выберите свободную ячейку в поле.')
            move -= 1
            continue
        line[choice - 1] = player
        field(line)
        if move == 8:
            print('Ничья')
            break
        if move > 4:
            and_game = examination_win(line)
            if and_game:
                print(and_game, 'Победа')
                break

def examination_win (line): # Функция проверки завершенности игры
    combinations = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
    for x in combinations:
        if line[x[0]] == line[x[1]] == line[x[2]]:
            return line[x[0]]
    return False

game(field)












