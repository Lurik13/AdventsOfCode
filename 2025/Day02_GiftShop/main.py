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
    return file.read().split(',')

def add_twices(range, answer):
    start, end = int(range[0]), int(range[1])
    while start <= end:
        start_string = str(start)
        if len(start_string) % 2 == 0:
            begin_number = start_string[:len(start_string) // 2]
            end_number = start_string[len(start_string) // 2:]
            if begin_number == end_number:
                print(RED + str(answer + int(start_string)) + RESET + " ← " + start_string)
                answer += int(start_string)
        start += 1
    return answer

if __name__ == '__main__':
    ranges = parsing(argv)
    answer = 0
    for range in ranges:
        answer = add_twices(range.split('-'), answer)
