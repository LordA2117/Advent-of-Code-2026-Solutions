from collections import Counter

sample_input = "sample.txt"
main_input = "input.txt"


def process_input(filename):
    with open(filename, mode="r") as file:
        contents = [i.strip() for i in file.readlines()]

    return contents[0]


def part1(filename):
    program = process_input(filename=filename)
    circular_track = "roygbv"
    distance_travelled = 0
    program_index = 0
    track_index = 0
    prev_index = 0

    n = len(circular_track)

    while program_index != len(program):
        if circular_track[track_index] == program[program_index]:
            program_index += 1

        distance_travelled += 1
        track_index = (track_index + 1) % n

    return distance_travelled - 1


def part2(filename):
    program = process_input(filename)
    circular_track = "roygbv"
    n = len(circular_track)
    program_tokens = dict(Counter(program))
    distance_travelled = 0

    print(program_tokens)
    start_pos = 0

    while program_tokens:
        print(circular_track[start_pos])
        if circular_track[start_pos] in program_tokens:
            distance_travelled += program_tokens[circular_track[start_pos]] * 6
            del program_tokens[circular_track[start_pos]]

        next_positions = [
            (start_pos + 1) % n,
            (start_pos + 2) % n,
            (start_pos + 3) % n,
            (start_pos + 4) % n,
            (start_pos + 5) % n,
        ][::-1]

        if circular_track[next_positions[0]] in program_tokens:
            start_pos = next_positions[0]
            program_tokens[circular_track[next_positions[0]]] -= 1
            distance_travelled += 5
        elif circular_track[next_positions[1]] in program_tokens:
            start_pos = next_positions[1]
            program_tokens[circular_track[next_positions[1]]] -= 1
            distance_travelled += 4
        elif circular_track[next_positions[2]] in program_tokens:
            start_pos = next_positions[2]
            program_tokens[circular_track[next_positions[2]]] -= 1
            distance_travelled += 3
        elif circular_track[next_positions[3]] in program_tokens:
            start_pos = next_positions[3]
            program_tokens[circular_track[next_positions[3]]] -= 1
            distance_travelled += 2
        elif circular_track[next_positions[4]] in program_tokens:
            start_pos = next_positions[4]
            program_tokens[circular_track[next_positions[4]]] -= 1
            distance_travelled += 1
        else:
            continue

    return distance_travelled


print(part2(main_input))
