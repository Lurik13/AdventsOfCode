from sys import argv

RED = '\033[38;2;170;0;0;1m'
GREEN = '\033[38;2;0;220;0m'
BLUE = '\033[38;2;0;150;250m'
YELLOW = '\033[38;2;200;250;0m'
HIGHLIGHT = '\033[48;2;200;200;200m\033[38;2;0;0;0m'
RESET = '\033[0m'

def parsing(argv):
    if len(argv) != 2:
        print("Veuillez renseigner le chemin du fichier.")
        exit(1)
    file = open(argv[1], 'r')
    rotations = file.read().split('\n')
    return rotations

def countNumberOfOnes(currentDial, numberOfOnes, letter, number):
    while number:
        if letter == 'L':
            currentDial = (currentDial - 1) % 100
        else:
            currentDial = (currentDial + 1) % 100
        if currentDial == 0:
            numberOfOnes += 1
        number -= 1
    if currentDial == 0:
        numberOfOnes -= 1
    return currentDial, numberOfOnes

if __name__ == '__main__':
    rotations = parsing(argv)
    numberOfZeros = 0
    numberOfOnes = 0
    currentDial = 50
    print(f'The dial starts by pointing at {currentDial}.')
    for rotation in rotations:
        currentDial, numberOfOnes = countNumberOfOnes(currentDial, numberOfOnes, rotation[0], int(rotation[1:]))

        if currentDial == 0:
            print(f'{GREEN}The dial is rotated {BLUE if rotation[0] == "L" else YELLOW}{rotation}{RESET}{GREEN} to point at {HIGHLIGHT}{currentDial}{RESET}{GREEN}.{RESET}')
            numberOfZeros += 1
        else:
            print(f'The dial is rotated {BLUE if rotation[0] == "L" else YELLOW}{rotation}{RESET} to point at {HIGHLIGHT}{currentDial}{RESET}.')

    print(f'\033[1;4mNumberOfZeros: {numberOfZeros}')
    print(f'\033[1;4mNumberOfOnes: {numberOfOnes}')
    print(f'\033[1;4mAnswer: {numberOfZeros + numberOfOnes}')
