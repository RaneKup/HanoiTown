all_towns = [1, 2, 3]
menu = int(input('На какой башне стоят диски: '))
if menu == 1:
    start = 'башня 1'
    all_towns.remove(1)
elif menu == 2:
    start = 'башня 2'
    all_towns.remove(2)
elif menu == 3:
    start = 'башня 3'
    all_towns.remove(3)
try:
    menu = int(input('На какую башню переместить все диски: '))
    if menu == 1:
        end = 'башня 1'
        all_towns.remove(1)
    elif menu == 2:
        end = 'башня 2'
        all_towns.remove(2)
    elif menu == 3:
        end = 'башня 3'
        all_towns.remove(3)
except ValueError:
    print('Башня готова')
    exit()
def move_disks(n, start, goal, additional):
    if n > 1:
        move_disks(n - 1, start, additional, goal)
        print(f'Диск {n} перемещён на {goal}')
        move_disks(n - 1, additional, goal, start)
additional_town = str(all_towns).replace('[', '').replace(']','')
move_disks(5, start, end, f'башня {additional_town}')