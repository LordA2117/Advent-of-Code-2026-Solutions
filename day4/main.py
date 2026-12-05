from itertools import permutations

main_input = "input.txt"
sample_input = "sample.txt"


def process_input(filename):
    with open(filename) as file:
        contents = [i.strip() for i in file.readlines()]
    return contents


def check_sequence_length(barcode, length):
    char_map = [""] * len(barcode)
    for i in range(len(barcode)):
        char = barcode[i]
        if char == "?":
            continue

        repeated_position = i % length
        if char_map[repeated_position] != "" and char_map[repeated_position] != char:
            return False

        char_map[repeated_position] = char

    return True


def get_legible_chars(barcode):
    legible_chars = 0
    for i in barcode:
        if i != "?":
            legible_chars += 1
    return legible_chars


def part1(barcode_list):
    total_instructions = 0
    for barcode in barcode_list:
        legible_chars = get_legible_chars(barcode)

        if legible_chars == 1 or legible_chars == 0:
            total_instructions += 1
            continue

        for length in range(1, len(barcode) + 1):
            if check_sequence_length(barcode, length):
                total_instructions += length
                break

    return total_instructions


def part2(barcode_list):
    giant_barcode = "".join(barcode_list)
    for i in range(1, len(giant_barcode) + 1):
        if check_sequence_length(giant_barcode, i):
            return i


if __name__ == "__main__":
    barcodes = process_input(main_input)
    print(part2(barcodes))
