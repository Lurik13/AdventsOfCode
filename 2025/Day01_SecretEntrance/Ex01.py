from sys import argv

RED = '\033[38;2;170;0;0;1m'
GREEN = '\033[38;2;0;220;0m'
BLUE = '\033[38;2;0;150;250m'
YELLOW = '\033[38;2;200;250;0m'
HIGHLIGHT = '\033[48;2;200;200;200m\033[38;2;0;0;0m'
RESET = '\033[0m'

if __name__ == '__main__':
    if len(argv) != 2:
        print("Veuillez renseigner le chemin du fichier.")
        exit(1)
    f = open(argv[1], 'r')
    rotations = f.read().split('\n')

    numberOfZeros = 0
    currentDial = 50
    print(f'The dial starts by pointing at {currentDial}.')
    for rotation in rotations:
        number = int(rotation[1:])
        if rotation[0] == 'L':
            currentDial -= number
        else:
            currentDial += number
        if currentDial < 0 or currentDial > 99:
            currentDial = currentDial % 100

        if currentDial < 0 or currentDial > 99:
            print(f'{RED}The dial is rotated {BLUE if rotation[0] == "L" else YELLOW}{rotation}{RESET}{RED} to point at {HIGHLIGHT}{currentDial}{RESET}{RED} ({"-" if rotation[0] == "L" else "+"}{number}).{RESET}')
            exit(1)
        elif currentDial == 0:
            print(f'{GREEN}The dial is rotated {BLUE if rotation[0] == "L" else YELLOW}{rotation}{RESET}{GREEN} to point at {HIGHLIGHT}{currentDial}{RESET}{GREEN}.{RESET}')
            numberOfZeros += 1
        else:
            print(f'The dial is rotated {BLUE if rotation[0] == "L" else YELLOW}{rotation}{RESET} to point at {HIGHLIGHT}{currentDial}{RESET}.')

    print(f'\033[1;4mAnswer: {numberOfZeros}')