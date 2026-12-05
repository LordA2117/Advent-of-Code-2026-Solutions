from itertools import permutations

main_input = "input.txt"
sample_input = "sample.txt"


def process_input(filename):
    with open(filename) as file:
        contents = [i.strip() for i in file.readlines()]
    return contents


def check_sequence_length(barcode, length):
    """
    https://stuart.mchattie.net/posts/2026/12/04/aoc-2026-python-day-04/ -> I implemented this solution
    I didn't figure this out so I might as well explain it. Basically, instead of checking for a VALID SEQUENCE, we just check for a VALID LENGTH OF THE SEQUENCE. If the sequence length is valid, at every position on the string, we should only have one character.
    What I mean is, take the example o??v???y

    For a sequence length of 1, we'll check what we have at index i, and then modulo it with 1. So take index 4 (where v is), 4%1 is zero, which contains o. This means when we repeat the sequence, we'll overwrite o with v.

    Similarly take the sequence length, 4. If we do 4%4, its zero again, which already has o in it.

    Now take 5 as the sequence length. If we do 5%4, its 1, where a question mark is. We aren't gonna overwrite any characters on the next iteration. So this makes it a valid string. Now I did this just for index 4, but we'll run this check for every single index. If we don't detect any overwriting, we'll consider that valid.

    The solution for the first part of this problem is simply to run this over all lengths from 1 to the length of the barcode and add the first valid thing we find.
    The second part is literally the same thing but now its from 1 to the length of the GIANT BARCODE. That's all.
    """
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
