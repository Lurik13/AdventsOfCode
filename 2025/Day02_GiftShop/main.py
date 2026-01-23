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

def add_twices(_range, answer):
    start, end = int(_range[0]), int(_range[1])
    while start <= end:
        start_string = str(start)
        if len(start_string) % 2 == 0:
            begin_number = start_string[:len(start_string) // 2]
            end_number = start_string[len(start_string) // 2:]
            if begin_number == end_number:
                print(RED + str(answer + int(start_string)) + RESET + " ← " + start_string)
                answer += start
        start += 1
    return answer

def compare_with_the_rest_of_the_string(pattern, rest):
    pattern_length = len(pattern)
    rest_length = len(rest)
    if not pattern_length or rest_length < pattern_length:
        return False
    counter = 0
    i = 0
    while i < rest_length:
        if pattern == rest[i : i+pattern_length]:
            counter += 1
        else:
            return False
        i += pattern_length
        if i == rest_length:
            return True
    return False

def add_repetitions(_range, answer):
    start, end = int(_range[0]), int(_range[1])
    while start <= end:
        start_string = str(start)
        for i in range(len(start_string) + 1):
            comparison_is_valid = compare_with_the_rest_of_the_string(start_string[:i], start_string[i:])
            if comparison_is_valid:
                print(GREEN + str(answer + start) + " ← " + str(start) + RESET)
                answer += start
                break
        start += 1
    return answer

if __name__ == '__main__':
    ranges = parsing(argv)
    answer = 0
    for _range in ranges:
        answer = add_repetitions(_range.split('-'), answer)
        print(BLUE + str(_range) + " ← " + str(answer) + RESET)
    print(BLUE + "Answer: " + str(answer) + RESET)